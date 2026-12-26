#!/usr/bin/env python3
# SPDX-FileCopyrightText: The Open Annihilation Authors; see COPYRIGHT
# SPDX-License-Identifier: GPL-3.0-only
"""Check a language pack and report its coverage.

    check.py PACK [--game-dir DIR --oa-tool EXE] [--kingdoms FILE]
                  [--catalogue FILE ...] [--strict] [--source]
                  [--fonts DIR] [--deps DIR] [--engine-fonts DIR]
    check.py --all [--game-dir DIR --oa-tool EXE] [--kingdoms FILE]
                    [--catalogue FILE ...] [--strict] [--source]
                    [--fonts DIR] [--deps DIR] [--engine-fonts DIR]

The pack's manifest must read as the game reads it, and each of its tables
must parse, carry its licence header and name each section once. Every file
under files/ must be UTF-8. A pack that fails one of these exits with status
1. An empty value is told, as the game lets it fall through to the next source.

--all checks every pack in this repository: each folder that holds a
language.yaml, outside tests, local and dist.

A font that fonts/fonts.json builds may be in the pack's fonts/ folder or
among the built faces, --fonts (default local/fonts, where fonts.py writes
them). --source allows it to be missing from both, which is how a source
tree is checked before the font is built.

Every character of the pack's text (its tables, its files/ and its warm-up
text) that only a CJK face draws must be in the pack's fonts, so that none
draws as a missing-glyph box: each listed face's character map is read. A
source tree whose face is not built yet is checked against the cut's
recipe in fonts.py: the Chinese face's with the Table of General Standard
Chinese Characters when --deps (default local/deps) holds the pinned
Unihan archive, and without it otherwise, which refuses the table's rarer
characters; the Japanese face's with the Jōyō and Jinmeiyō kanji from the
same archive, and without it otherwise, which keeps the text to JIS X
0208; the Korean face's, Hangul, with no download; the Traditional Chinese
face's, Big5, with no download; the Bengali face's, the Bengali block with
the danda and the joiners, with no download.

Every other character is drawn where the manifest's text says. A language
whose text needs the modern fonts (text: {needs: modern-fonts}) or shaping
(text: {needs: shaping}) draws it from the engine's own faces (DejaVu Sans
and the others beside the game) or the pack's fonts, and each visible
character must be in one of them, in the faces every weight looks in. The
engine's faces are read from the
record fonts/engine-faces.json, or from an engine build's fonts folder
with --engine-fonts. A language drawn in the game's fonts keeps to their
code page, Windows-1252, and a pack of one whose text goes beyond ASCII
must set unicode: true, as the game reads its UTF-8 so only then.

In interface.tdf, each translation must keep the places of its English
({name}, %s and the like) and each of its numbers.

text.tdf and speech.tdf hold the texts of Total Annihilation: Kingdoms. Each
section of theirs must give the manifest's word or tag a value and nothing
else, and a translation of an id that is itself the English keeps its places.
With --kingdoms, a listing of tools/kingdoms.py, each translation is held
against its English (places, numbers and line marks) and the room of its line,
a text of several lines must be given whole, and the texts, the briefings and
the map descriptions the pack misses are told, which --strict makes a failure.

With --game-dir and --oa-tool, the player's game data is read through the
tool's archive listing: the pack's translate.tdf is compared with the game
data's gamedata/translate.tdf (the English keys it covers and misses), and
its units.tdf with the units' own files (units it misses, units the game
data lacks, and the name-from and description-from fields that no longer
match the English, which the game skips as stale).

With --catalogue, each file is an interface catalogue whose sections name
the engine's English words; the pack's interface.tdf is compared with them.

--strict also fails on stale fields. A pack folder that is not there is
skipped with status 77. Status 0 is a clean pack.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fonts as font_cut  # noqa: E402
import kingdoms  # noqa: E402
import oamod_yaml  # noqa: E402

SKIPPED = 77
"""The status of a run with no pack to check."""

ROOT = Path(__file__).resolve().parents[1]
"""This repository."""

SKIPPED_DIRS = {".git", "tests", "local", "dist", "__pycache__"}
"""Folders that are not language packs."""

KINGDOMS_TABLES = ("text.tdf", "speech.tdf")
"""The tables of Total Annihilation: Kingdoms, which other games do not read."""

TABLES = ("translate.tdf", "units.tdf", "missions.tdf", "interface.tdf", "pictures.tdf",
          *KINGDOMS_TABLES)
"""The tables a pack may hold."""

LICENCE = "SPDX-License-Identifier: GPL-3.0-only"
"""The licence line each table carries in its header."""

MANIFEST_KEYS = {
    "oalang", "tag", "name", "english-name", "word", "version", "locales",
    "fallbacks", "text", "unicode", "homepage", "tags", "requires",
    "fonts", "warmup", "packaging",
}
"""The keys a manifest may hold."""

ARCHIVE_ORDER = (".hpi", ".ufo", ".ccx", ".gp3")
"""Archive kinds from lowest to highest precedence."""

UNIT_FIELD_BYTES = {"name": 32, "description": 64}
"""The bytes the game data's English is kept in, NUL included."""


class TdfError(ValueError):
    """A table that does not parse."""


def parse_tdf(text: str) -> list:
    """Parse TDF text into nested [name, {key: value}, children] lists."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"//[^\n]*", "", text)
    root: list = ["", {}, []]
    stack = [root]
    pending = None
    position = 0
    while position < len(text):
        character = text[position]
        if character.isspace():
            position += 1
        elif character == "[":
            end = text.find("]", position)
            if end < 0:
                raise TdfError("a section name is not closed")
            pending = text[position + 1:end]
            position = end + 1
        elif character == "{":
            if pending is None:
                raise TdfError("a block has no section name")
            section = [pending, {}, []]
            stack[-1][2].append(section)
            stack.append(section)
            pending = None
            position += 1
        elif character == "}":
            if len(stack) == 1:
                raise TdfError("a block closes that was not opened")
            stack.pop()
            position += 1
        else:
            end = text.find(";", position)
            if end < 0:
                raise TdfError("a value does not end in ';'")
            entry = text[position:end]
            if "=" not in entry or len(stack) == 1:
                raise TdfError(f"not a key=value entry: {entry.strip()[:40]!r}")
            key, value = entry.split("=", 1)
            stack[-1][1][key.strip().lower()] = value.strip()
            position = end + 1
    if len(stack) != 1:
        raise TdfError("a block is not closed")
    return root[2]


class Report:
    """What a check found: failures fail the run, notes are told."""

    def __init__(self) -> None:
        self.failures: list[str] = []
        self.stale: list[str] = []

    def fail(self, text: str) -> None:
        self.failures.append(text)
        print(f"FAIL {text}")

    @staticmethod
    def note(text: str) -> None:
        print(text)


def file_name(name: object, suffixes: tuple[str, ...]) -> bool:
    """A pack file name: 1 to 128 bytes of letters, digits, '-', '_' and '.'."""
    if not isinstance(name, str) or not 1 <= len(name.encode("utf-8")) <= 128:
        return False
    if not re.fullmatch(r"[A-Za-z0-9._-]+", name):
        return False
    folded = name.lower()
    return any(folded.endswith(suffix) for suffix in suffixes)


def calendar_date(text: object) -> bool:
    """An ISO 8601 calendar date, YYYY-MM-DD, that exists."""
    if not isinstance(text, str) or len(text) != 10 or text[4] != "-" or text[7] != "-":
        return False
    if not (text[:4].isdigit() and text[5:7].isdigit() and text[8:].isdigit()):
        return False
    year = int(text[:4])
    month = int(text[5:7])
    day = int(text[8:])
    if month < 1 or month > 12 or day < 1:
        return False
    month_days = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    limit = 29 if month == 2 and leap else month_days[month - 1]
    return day <= limit


def pack_folders(root: Path | None = None) -> list[Path]:
    """Every folder under root that holds a language.yaml, outside skipped folders."""
    root = (root or ROOT).resolve()
    found = []
    for path in root.rglob("language.yaml"):
        relative = path.relative_to(root)
        if any(part in SKIPPED_DIRS or part.startswith(".") for part in relative.parts):
            continue
        found.append(path.parent)
    return sorted(found, key=lambda item: item.as_posix())


def built_font_recipes() -> dict[str, str]:
    """The font file names fonts/fonts.json builds, each with the recipe it is cut to."""
    path = ROOT / "fonts" / "fonts.json"
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return {}
    fonts = data.get("fonts") if isinstance(data, dict) else None
    if not isinstance(fonts, dict):
        return {}
    return {
        name: spec.get("characters") if isinstance(spec, dict) else None
        for name, spec in fonts.items() if isinstance(name, str)
    }


def built_font_names() -> set[str]:
    """The font file names fonts/fonts.json builds."""
    return set(built_font_recipes())


def pack_recipes(values: dict) -> set[str]:
    """The recipes of the fonts a manifest lists that fonts/fonts.json builds."""
    recipes = built_font_recipes()
    fonts = values.get("fonts")
    found = set()
    for item in fonts if isinstance(fonts, list) else []:
        name = item.get("file") if isinstance(item, dict) else None
        if recipes.get(name) in font_cut.RECIPES:
            found.add(recipes[name])
    return found


def check_fonts(
    pack: Path,
    values: dict,
    report: Report,
    source: bool = False,
    built: set[str] | None = None,
    faces: Path | None = None,
) -> list[Path] | None:
    """Each listed font is a file under fonts/ with an otf or ttf name.

    A font fonts/fonts.json builds may be in faces, the built faces, instead.
    With source, it may be absent from both: the build makes it and copies
    it in later. Returns the faces found, or None when a listed font is
    missing.
    """
    if "fonts" not in values:
        return []
    fonts = values["fonts"]
    if not isinstance(fonts, list):
        report.fail("language.yaml's fonts is not a sequence")
        return []
    if len(fonts) > 4:
        report.fail("language.yaml's fonts holds more than 4")
    seen: set[str] = set()
    allowed = built or set()
    found: list[Path] | None = []
    for item in fonts:
        if not isinstance(item, dict):
            report.fail("language.yaml's fonts is not of its kind")
            continue
        for key in item:
            if key not in ("file", "role"):
                report.fail(f"language.yaml's fonts has no key {key}")
        name = item.get("file")
        if not file_name(name, (".otf", ".ttf")):
            report.fail("language.yaml's fonts file is not a font file")
        elif name in seen:
            report.fail(f"language.yaml's fonts names {name} twice")
        else:
            seen.add(name)
            face = pack / "fonts" / name
            if not face.is_file() and name in allowed and faces is not None:
                face = faces / name
            if face.is_file():
                if found is not None:
                    found.append(face)
            else:
                found = None
                if not (source and name in allowed):
                    report.fail(f"fonts/{name} is not a file")
        if item.get("role") not in ("ideographs", "letters"):
            report.fail("language.yaml's fonts role must be ideographs or letters")
    return found


def check_warmup(pack: Path, values: dict, report: Report) -> None:
    """The warm-up file exists, is UTF-8 and is at most 4,096 bytes."""
    if "warmup" not in values:
        return
    name = values["warmup"]
    if not file_name(name, (".txt",)):
        report.fail("language.yaml's warmup is not a text file")
        return
    path = pack / name
    if not path.is_file():
        report.fail(f"{name} is missing")
        return
    raw = path.read_bytes()
    if len(raw) > 4096:
        report.fail(f"{name} is larger than 4096 bytes")
        return
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError:
        report.fail(f"{name} is not UTF-8")


def check_packaging(values: dict, report: Report) -> None:
    """revision, date and packager, by the packaging rules."""
    if "packaging" not in values:
        return
    block = values["packaging"]
    if not isinstance(block, dict):
        report.fail("language.yaml's packaging is not a mapping")
        return
    for key in block:
        if key not in ("revision", "date", "packager"):
            report.fail(f"language.yaml's packaging has no key {key}")
    for key in ("revision", "date", "packager"):
        if key not in block:
            report.fail(f"language.yaml's packaging names no {key}")
    revision = block.get("revision")
    if (
        isinstance(revision, bool)
        or not isinstance(revision, int)
        or revision < 1
        or revision > 65535
    ):
        report.fail("language.yaml's packaging revision must be an integer from 1 to 65535")
    if not calendar_date(block.get("date")):
        report.fail("language.yaml's packaging date must be an ISO 8601 date, YYYY-MM-DD")
    packager = block.get("packager")
    if not isinstance(packager, str) or not 1 <= len(packager.encode("utf-8")) <= 128:
        report.fail("language.yaml's packaging packager must be a string of 1 to 128 bytes")


def check_text_files(pack: Path, report: Report) -> None:
    """Every file under files/ is UTF-8."""
    root = pack / "files"
    if not root.is_dir():
        return
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        try:
            path.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            report.fail(f"{path.relative_to(pack).as_posix()} is not UTF-8")


PLACE = re.compile(
    r"\{[A-Za-z_][A-Za-z0-9_]*\}"
    r"|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?(?:hh|h|ll|l|z)?[diuxXfFeEgGcsp%]"
)
"""A place a text is filled in at: {name}, or a printf conversion such as %s."""

NUMBER = re.compile(r"\d+")
"""A number written in digits."""

MOST_TOLD = 20
"""The most characters one failure names."""


def pattern_problems(english: str, text: str) -> list[str]:
    """What a translation drops or adds of its English's places and numbers."""
    problems = []
    places = Counter(PLACE.findall(english))
    kept = Counter(PLACE.findall(text))
    for place in sorted(places - kept):
        problems.append(f"drops {place}")
    for place in sorted(kept - places):
        problems.append(f"adds {place}")
    numbers = Counter(NUMBER.findall(PLACE.sub(" ", english)))
    written = Counter(NUMBER.findall(PLACE.sub(" ", text)))
    for number in sorted(numbers - written, key=int):
        problems.append(f"drops the number {number}")
    return problems


def conversions(text: str) -> list[str]:
    """The printf conversions of a text, which are filled in their order."""
    return [place for place in PLACE.findall(text) if place.startswith("%")]


def escapes(text: str) -> list[str]:
    """The marks a text writes with a backslash, such as the \\n of a line break."""
    return sorted(re.findall(r"\\.", text))


def kingdoms_values(tables: dict, values: dict, report: Report) -> dict[str, dict[str, str]]:
    """The pack's Kingdoms texts by table and id, each under the manifest's word or tag."""
    keys = [str(values.get(key, "")).lower() for key in ("word", "tag")]
    lines = {item["id"] for item in kingdoms.words(kingdoms.WORDS.read_text(encoding="utf-8")) if "line" in item}
    found: dict[str, dict[str, str]] = {}
    for name in KINGDOMS_TABLES:
        texts = found.setdefault(name, {})
        for section, fields, _children in tables.get(name, []):
            for key in fields:
                if key not in keys:
                    report.fail(f"{name} [{section}] gives {key}, not the pack's word")
            # A line of a text of several lines may be a space, which is a value too.
            texts[section] = next((fields[key] or " " for key in keys if key in fields), "")
            if not texts[section] or not texts[section].strip() and section not in lines:
                report.fail(f"{name} [{section}] gives the pack's word no value")
        if name == "speech.tdf" and set(texts) - {"line"}:
            report.fail("speech.tdf holds a section that is not [line]")
    for name, text in found["text.tdf"].items():
        # An id of capitals only names a text whose English is not here.
        if text and re.search(r"[a-z]{2}", PLACE.sub("", name)):
            if (Counter(PLACE.findall(name)) != Counter(PLACE.findall(text)) or conversions(name) != conversions(text)
                    or escapes(name) != escapes(text)):
                report.fail(f"text.tdf [{name}] does not keep its places")
    return found


def check_kingdoms(pack: Path, texts: dict[str, str], own_words: dict[str, str], listing: dict,
                   report: Report) -> None:
    """Compare text.tdf, Kingdoms' part of interface.tdf and its files with a listing.

    texts and own_words are the pack's translations of the two tables by id.
    """
    known = {}
    missing = []
    given: dict[str, list[bool]] = {}
    for item in listing["texts"]:
        name, table = item["id"], item.get("table", "text.tdf")
        text = (own_words if "table" in item else texts).get(name, "")
        if "table" not in item:
            known[name] = item
        if "line" in item:
            given.setdefault(item["line"][2], []).append(bool(text))
        if not text or not text.strip() and "line" not in item:
            missing.append((table, name))
            continue
        for problem in [*pattern_problems(item["en"], text), *kingdoms.problems(item, text)]:
            report.fail(f"{table} [{name}] {problem}")
        if conversions(item["en"]) != conversions(text):
            report.fail(f"{table} [{name}] does not keep the order of its places")
        if escapes(item["en"]) != escapes(text):
            report.fail(f"{table} [{name}] does not keep the English's line marks")
    count = len(listing["texts"])
    report.note(f"{count - len(missing)} of Kingdoms' {count} texts are translated")
    for table, name in missing:
        report.stale.append(f"missing Kingdoms text: {name}")
        report.note(f"  missing text: {name}" + ("" if table == "text.tdf" else f" ({table})"))
    for name, lines in given.items():
        if any(lines) and not all(lines):
            report.fail(f"text.tdf gives {sum(lines)} of the {len(lines)} lines of the text that begins: {name}")
    for name in texts:
        if name not in known:
            report.note(f"  not in the game data: {name}")
    files = [item["path"] for item in listing["files"]]
    absent = [path for path in files if not (pack / "files" / path).is_file()]
    report.note(f"files/ covers {len(files) - len(absent)} of Kingdoms' {len(files)} "
                "briefings and map descriptions")
    for path in absent:
        report.stale.append(f"missing Kingdoms file: {path}")
        report.note(f"  missing file: {path}")


def check_patterns(tables: dict, report: Report) -> None:
    """Each interface.tdf translation keeps its English's places and numbers."""
    for section in tables.get("interface.tdf", []):
        for key, value in section[1].items():
            if not value:
                continue
            for problem in pattern_problems(section[0], value):
                report.fail(f"interface.tdf [{section[0]}] {key} {problem}")


def unihan_archive(deps: Path | None) -> Path | None:
    """The pinned Unihan archive in deps, when it is there with its SHA-256."""
    if deps is None:
        return None
    try:
        _collection, unihan, _licence = font_cut.download_roles(font_cut.load_pins())
    except (OSError, ValueError, KeyError, RuntimeError):
        return None
    path = deps / unihan["file"]
    if not path.is_file():
        return None
    if hashlib.sha256(path.read_bytes()).hexdigest() != unihan["sha256"]:
        return None
    return path


def cut_characters(
    found: list[Path] | None,
    deps: Path | None,
    report: Report,
    recipes: set[str] | None = None,
) -> set[int] | None:
    """The code points the pack's fonts hold.

    found are the pack's faces, each read through its character map. When a
    listed face is not built yet (found is None), the recipes of the pack's
    built fonts stand in for them (recipes, default the Chinese face's,
    common-cjk). None means a face could not be read, which has failed
    already.
    """
    if found is None:
        recipes = recipes or {"common-cjk"}
        held: set[int] = set()
        if "hangul" in recipes:
            report.note("the Korean face is not built: characters are checked against its recipe")
            held |= set(font_cut.hangul_characters())
        if "japanese" in recipes:
            unihan = unihan_archive(deps)
            if unihan is None:
                report.note(
                    "the Japanese face is not built and the Unihan archive is not in --deps: "
                    "characters are checked against JIS X 0208 only"
                )
                held |= set(font_cut.japanese_characters())
            else:
                report.note("the Japanese face is not built: characters are checked against its recipe")
                held |= set(font_cut.japanese_characters(font_cut.japanese_kanji(unihan)))
        if "traditional" in recipes:
            report.note(
                "the Traditional Chinese face is not built: characters are checked against its recipe"
            )
            held |= set(font_cut.traditional_characters())
        if "bengali" in recipes:
            report.note(
                "the Bengali face is not built: characters are checked against its recipe"
            )
            held |= set(font_cut.bengali_characters())
        if "common-cjk" not in recipes:
            return held
        unihan = unihan_archive(deps)
        if unihan is None:
            report.note(
                "the face is not built and the Unihan archive is not in --deps: characters are "
                "checked against the cut's code pages only"
            )
            return held | set(font_cut.cjk_characters())
        report.note("the face is not built: characters are checked against the cut's recipe")
        return held | set(font_cut.cjk_characters(font_cut.general_standard_characters(unihan)))
    held: set[int] = set()
    for face in found:
        try:
            held |= font_cut.face_characters(face)
        except (OSError, ValueError) as error:
            report.fail(f"fonts/{face.name} cannot be read: {error}")
            return None
    return held


def pack_texts(pack: Path, values: dict) -> list[Path]:
    """The pack's files that hold text it shows: its tables, warm-up and files/."""
    paths = [pack / name for name in TABLES if (pack / name).is_file()]
    warmup = values.get("warmup")
    if isinstance(warmup, str) and file_name(warmup, (".txt",)) and (pack / warmup).is_file():
        paths.append(pack / warmup)
    root = pack / "files"
    if root.is_dir():
        paths.extend(sorted(item for item in root.rglob("*") if item.is_file()))
    return paths


def invisible(code: int) -> bool:
    """Whether the engine draws a character as nothing (text_font's is_invisible).

    Control characters, zero-width spaces, marks and joiners, the word
    joiner, the byte-order mark and the variation selectors.
    """
    return (
        code < 0x20
        or 0x7F <= code < 0xA0
        or 0x200B <= code <= 0x200F
        or code == 0x2060
        or code == 0xFEFF
        or 0xFE00 <= code <= 0xFE0F
        or 0xE0100 <= code <= 0xE01EF
    )


def modern_fonts(values: dict) -> bool:
    """Whether the manifest's text is drawn on the modern font stack.

    modern-fonts and shaping both are. Shaping draws joined letters, and
    that happens on the modern stack, so those characters are checked the
    same way. Anything else is drawn in the game's fonts.
    """
    text = values.get("text")
    return isinstance(text, dict) and text.get("needs") in ("modern-fonts", "shaping")


def code_page_holds(character: str) -> bool:
    """Whether the game's 8-bit code page, Windows-1252, holds a character."""
    try:
        character.encode("cp1252")
    except UnicodeEncodeError:
        return False
    return True


def lacking_line(pack: Path, path: Path, lacking: dict[str, int], what: str) -> str:
    """A failure naming the characters a text uses that what lacks."""
    named = ", ".join(
        f"{character} (U+{ord(character):04X}, line {line})"
        for character, line in list(lacking.items())[:MOST_TOLD]
    )
    more = f" and {len(lacking) - MOST_TOLD} more" if len(lacking) > MOST_TOLD else ""
    count = f"{len(lacking)} character" + ("" if len(lacking) == 1 else "s")
    return f"{path.relative_to(pack).as_posix()} uses {count} {what} lack: {named}{more}"


class EngineFaces:
    """The characters the engine's base faces draw in every weight, read once when needed.

    From the faces in an engine's fonts folder when one is given, and else
    from the record in fonts/engine-faces.json.
    """

    def __init__(self, folder: Path | None = None, record: Path | None = None) -> None:
        self.folder = folder
        self.record = record
        self.held: set[int] | None = None
        self.error: str | None = None

    def characters(self, report: Report) -> set[int] | None:
        """The code points, or None when they cannot be read, which fails once."""
        if self.held is None and self.error is None:
            try:
                self.held = font_cut.engine_characters(self.folder, self.record)
            except (OSError, ValueError) as error:
                where = self.folder if self.folder is not None else (
                    self.record or font_cut.ENGINE_FACES
                )
                self.error = f"the engine's faces cannot be read from {where}: {error}"
                report.fail(self.error)
        return self.held


def check_characters(
    pack: Path,
    values: dict,
    found: list[Path] | None,
    deps: Path | None,
    report: Report,
    engine: EngineFaces | None = None,
) -> None:
    """Every character of the pack's text has a glyph where the game draws it.

    One that only a CJK face draws must be in the pack's fonts. In a
    language whose text needs the modern fonts, every other visible
    character must be in the engine's base faces (engine) or the pack's
    fonts; in one drawn in the game's fonts, in their code page, and a
    character beyond ASCII needs unicode: true for the game to read it.
    """
    held = cut_characters(found, deps, report, pack_recipes(values))
    if held is None:
        return
    engine = engine or EngineFaces()
    modern = modern_fonts(values)
    read_as_utf8 = modern or values.get("unicode") is True
    misread: tuple[Path, str, int] | None = None
    for path in pack_texts(pack, values):
        try:
            text = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue  # told by the table and file checks
        lacking: dict[str, int] = {}
        undrawn: dict[str, int] = {}
        for number, line in enumerate(text.splitlines(), start=1):
            for character in line:
                code = ord(character)
                if code > 0x7F and not read_as_utf8 and misread is None:
                    misread = (path, character, number)
                if code > 0x7F and font_cut.cjk_block(code):
                    if code not in held:
                        lacking.setdefault(character, number)
                elif code > 0x7F and not invisible(code) and character not in undrawn:
                    if not modern:
                        if not code_page_holds(character):
                            undrawn[character] = number
                        continue
                    drawn = engine.characters(report)
                    if drawn is not None and code not in drawn and code not in held:
                        undrawn[character] = number
        if lacking:
            report.fail(lacking_line(pack, path, lacking, "the pack's fonts"))
        if undrawn:
            what = (
                "the engine's faces and the pack's fonts" if modern
                else "the game's fonts (Windows-1252)"
            )
            report.fail(lacking_line(pack, path, undrawn, what))
    if misread is not None:
        path, character, number = misread
        report.fail(
            "language.yaml does not set unicode: true, without which the game reads the "
            f"pack's UTF-8 in its code page: {path.relative_to(pack).as_posix()} holds "
            f"{character} (U+{ord(character):04X}, line {number}), which would show garbled"
        )


def check_manifest(pack: Path, report: Report) -> dict:
    """Read the manifest as the game does and return its values.

    Its fonts are checked apart, by check_fonts.
    """
    path = pack / "language.yaml"
    if not path.is_file():
        report.fail("language.yaml is missing")
        return {}
    try:
        values = oamod_yaml.loads(path.read_bytes())
    except Exception as error:  # the reader's own errors name the rule
        report.fail(f"language.yaml does not read: {error}")
        return {}
    if not isinstance(values, dict):
        report.fail("language.yaml is not a mapping")
        return {}
    for key in values:
        if key not in MANIFEST_KEYS:
            report.fail(f"language.yaml has no key {key}")
    if values.get("oalang") != 1:
        report.fail("language.yaml's oalang is not 1")
    for key in ("tag", "word"):
        if not isinstance(values.get(key), str) or not values.get(key):
            report.fail(f"language.yaml names no {key}")
    if pack.name != values.get("tag"):
        report.note(f"the folder {pack.name} is not named by the tag {values.get('tag')}")
    requires = values.get("requires")
    if "requires" in values and not isinstance(requires, dict):
        report.fail("language.yaml's requires is not a mapping")
        requires = None
    elif isinstance(requires, dict):
        for key in requires:
            if key != "engine":
                report.fail("language.yaml's requires takes engine only")
    for problem in oamod_yaml.package_key_problems(values, requires if isinstance(requires, dict) else None):
        report.fail(f"language.yaml {problem}")
    check_warmup(pack, values, report)
    check_packaging(values, report)
    return values


def check_tables(pack: Path, report: Report) -> dict:
    """Parse each table the pack holds and return its sections by file."""
    tables = {}
    for name in TABLES:
        path = pack / name
        if not path.is_file():
            continue
        raw = path.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            report.fail(f"{name} is not UTF-8")
            continue
        if LICENCE not in text.split("[", 1)[0]:
            report.fail(f"{name} has no licence header")
        try:
            sections = parse_tdf(text)
        except TdfError as error:
            report.fail(f"{name} does not parse: {error}")
            continue
        seen = set()
        # The game looks translate.tdf's, interface.tdf's and text.tdf's
        # sections up by their exact text, and the other tables' by name in
        # any case.
        exact = name in ("translate.tdf", "interface.tdf", "text.tdf")
        for section in sections:
            folded = section[0] if exact else section[0].lower()
            if folded in seen:
                report.fail(f"{name} names [{section[0]}] twice")
            seen.add(folded)
            for key, value in section[1].items():
                if value == "" and name != "pictures.tdf":
                    report.note(f"{name} [{section[0]}] gives {key} no value, which falls through")
        tables[name] = sections
        report.note(f"{name}: {len(sections)} sections")
    return tables


def archives(game_dir: Path) -> list[Path]:
    """The game folder's archives, from lowest to highest precedence."""
    found = [p for p in game_dir.iterdir() if p.suffix.lower() in ARCHIVE_ORDER]
    return sorted(found, key=lambda p: (ARCHIVE_ORDER.index(p.suffix.lower()), p.name.lower()))


def read_game_data(game_dir: Path, tool: Path) -> tuple[str | None, dict]:
    """Read translate.tdf and every unit file, each from the archive that wins."""
    entries: dict[str, tuple[Path, str]] = {}
    for archive in archives(game_dir):
        listing = subprocess.run(
            [str(tool), "list", str(archive)], capture_output=True, text=True, errors="replace"
        )
        for line in listing.stdout.splitlines():
            entry = line.split("\t", 1)[0]
            folded = entry.lower()
            if folded == "gamedata/translate.tdf" or (
                folded.startswith("units/") and folded.endswith(".fbi")
            ):
                entries[folded] = (archive, entry)
    translate = None
    units = {}
    with tempfile.TemporaryDirectory() as scratch:
        output = Path(scratch) / "entry"
        for folded, (archive, entry) in sorted(entries.items()):
            if subprocess.run(
                [str(tool), "extract", str(archive), entry, str(output)], capture_output=True
            ).returncode != 0:
                continue
            text = output.read_bytes().decode("cp1252", errors="replace")
            if folded == "gamedata/translate.tdf":
                translate = text
                continue
            try:
                sections = parse_tdf(text)
            except TdfError:
                continue
            for section in sections:
                fields = section[1]
                if "unitname" in fields:
                    units[fields["unitname"].lower()] = fields
    return translate, units


def cut(english: str, field_bytes: int) -> str:
    """The English as the game data's field of the given size keeps it."""
    return english.encode("cp1252", errors="replace")[: field_bytes - 1].decode("cp1252")


def translates(source: str, english: str, field_bytes: int) -> bool:
    """Whether a -from field still names the English, as the game decides."""
    return source in ("", english) or (
        len(english.encode("cp1252", errors="replace")) + 1 >= field_bytes
        and source.startswith(english)
    )


def check_game_data(tables: dict, game_dir: Path, tool: Path, report: Report) -> None:
    """Compare translate.tdf and units.tdf with the player's game data."""
    translate, units = read_game_data(game_dir, tool)
    if translate is None:
        report.note("the game data has no gamedata/translate.tdf")
    else:
        keys = [section[0] for section in parse_tdf(translate)]
        covered = {section[0] for section in tables.get("translate.tdf", [])}
        missing = [key for key in keys if key not in covered]
        report.note(
            f"translate.tdf covers {len(keys) - len(missing)} of the game data's {len(keys)} texts"
        )
        for key in missing:
            report.note(f"  missing text: {key}")
        for key in sorted(covered - set(keys)):
            report.note(f"  not in the game data: {key}")
    pack_units = {section[0].lower(): section for section in tables.get("units.tdf", [])}
    report.note(f"units.tdf covers {len(set(pack_units) & set(units))} of {len(units)} units")
    for name in sorted(set(units) - set(pack_units)):
        report.note(f"  missing unit: {name.upper()}")
    for name, section in sorted(pack_units.items()):
        fields = units.get(name)
        if fields is None:
            report.note(f"  not in the game data: {section[0]}")
            continue
        for field, field_bytes in UNIT_FIELD_BYTES.items():
            source = section[1].get(f"{field}-from", "")
            english = cut(fields.get(field, ""), field_bytes)
            if field in section[1] and not translates(source, english, field_bytes):
                text = f"stale {field}-from in [{section[0]}]: {source!r} is now {english!r}"
                report.stale.append(text)
                report.note(f"  {text}")


def check_catalogues(tables: dict, catalogues: list[Path], report: Report) -> None:
    """Compare interface.tdf with the engine's catalogue files."""
    words = set()
    for path in catalogues:
        try:
            words |= {s[0] for s in parse_tdf(path.read_text(encoding="utf-8"))}
        except (OSError, UnicodeDecodeError, TdfError) as error:
            report.fail(f"the catalogue {path} does not read: {error}")
    covered = {section[0] for section in tables.get("interface.tdf", [])}
    report.note(f"interface.tdf covers {len(words & covered)} of {len(words)} engine words")
    for word in sorted(words - covered):
        report.note(f"  missing word: {word}")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument("pack", nargs="?", type=Path)
    parser.add_argument("--all", action="store_true", help="check every pack in this repository")
    parser.add_argument("--source", action="store_true",
                        help="allow a font that fonts/fonts.json builds to be missing")
    parser.add_argument("--game-dir", type=Path)
    parser.add_argument("--oa-tool", type=Path)
    parser.add_argument("--catalogue", type=Path, action="append", default=[])
    parser.add_argument("--kingdoms", type=Path,
                        help="a listing of tools/kingdoms.py to compare Kingdoms' texts with")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--fonts", type=Path, default=ROOT / "local" / "fonts",
                        help="the built faces (default: local/fonts)")
    parser.add_argument("--deps", type=Path, default=ROOT / "local" / "deps",
                        help="the pinned downloads, for the Unihan archive (default: local/deps)")
    parser.add_argument("--engine-fonts", type=Path,
                        help="an engine build's fonts folder, read in place of "
                             "fonts/engine-faces.json")
    options = parser.parse_args(argv)
    if options.all and options.pack is not None:
        parser.error("pass a pack or --all, not both")
    if options.all:
        packs = pack_folders()
        if not packs:
            print("SKIP no pack")
            return SKIPPED
    else:
        if options.pack is None:
            parser.error("pass a pack or --all")
        if not options.pack.is_dir():
            print(f"SKIP no pack at {options.pack}")
            return SKIPPED
        packs = [options.pack]
    listing = None
    if options.kingdoms is not None:
        try:
            listing = kingdoms.load(options.kingdoms)
        except kingdoms.KingdomsError as error:
            print(f"FAIL {error}")
            return 1
    built = built_font_names()
    engine = EngineFaces(options.engine_fonts)
    failed = False
    for pack in packs:
        report = Report()
        values = check_manifest(pack, report)
        found = check_fonts(pack, values, report, options.source, built, options.fonts)
        tables = check_tables(pack, report)
        check_text_files(pack, report)
        check_characters(pack, values, found, options.deps, report, engine)
        check_patterns(tables, report)
        texts = kingdoms_values(tables, values, report)
        if listing is not None:
            tag = str(values.get("tag", "")).lower()
            own_words = {name: fields.get(tag, "") for name, fields, _children in tables.get("interface.tdf", [])}
            check_kingdoms(pack, texts["text.tdf"], own_words, listing, report)
        if options.game_dir is not None and options.oa_tool is not None:
            if options.game_dir.is_dir() and os.access(options.oa_tool, os.X_OK):
                check_game_data(tables, options.game_dir, options.oa_tool, report)
            else:
                report.note("the game data or the tool is not there; coverage not checked")
        if options.catalogue:
            check_catalogues(tables, options.catalogue, report)
        if options.strict and report.stale:
            report.fail(f"{len(report.stale)} stale fields or missing texts")
        if report.failures:
            failed = True
    print("check: " + ("failed" if failed else "clean"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
