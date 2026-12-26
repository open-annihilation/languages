#!/usr/bin/env python3
# SPDX-FileCopyrightText: The Open Annihilation Authors; see COPYRIGHT
# SPDX-License-Identifier: GPL-3.0-only

"""Read the texts of Total Annihilation: Kingdoms a language pack translates.

    python3 tools/kingdoms.py --game-dir DIR --oa-tool EXE --out local/kingdoms.json

The listing it writes is what translate.py, check.py and coverage.py take as
--kingdoms FILE. It holds the game's own text, so it belongs in local/ and
never in Git. Read it once, where the game folder is, and every translator
works from the copy.

A pack replaces one of these texts by its string id in text.tdf, or a whole
file by its path under files/. The ids come from:

  translate/*.tdf   the game's tables, one file per name, the archive that
                    wins, read in name order: a later wording replaces an
                    earlier one
  units, features,  names and descriptions no table holds, whose English is
  weapons, maps,    then the id itself, as the game looks them up; a map's
  sides, guis       name is its file's, in small letters
  Boneyards/        the titles of the lists of ladders and of a profile
  KINGDOMS.icd      the tips of the strip over the War Room

and the files are the campaigns' briefings (missions/*.txt) and the maps'
descriptions (maps/*.txt, and kmap/*.txt in the map packages).

To the listing every reader adds the texts no installation holds:
kingdoms-words.txt, beside this file.

Left out are the texts that Total Annihilation's packs leave out too: the list
and the pages of the Boneyards' help, the pages about a territory, and the
Atlas. The territories keep their names. The names of the keys and of the
commands they give (customkeys.tdf) are left out as well, and a text that is
only a number, a letter or a sign and that no shipped language words
differently.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

LANGUAGES = {"french": "FR", "german": "DE", "italian": "IT", "spanish": "ES"}
"""The languages the game's tables translate into, by their field."""

WORDS = Path(__file__).resolve().with_name("kingdoms-words.txt")
"""The texts that no table of the game holds, in the form its head describes."""

TIPS = 21
"""How many tips the installed program holds."""

TEXT_FOLDERS = {
    "translate": ".tdf", "units": ".fbi", "features": ".tdf", "guis": ".gui",
    "weapons": ".tdf", "camps": ".tdf", "gamedata": "sidedata.tdf", "missions": ".txt", "maps": "", "kmap": "",
}
"""The folders that hold text, each with the ending of the files read."""

GROUPS = (
    ("menu", ("gui_text.tdf", "guiexpansion.tdf", "shortcutkeys.tdf", "networking.tdf",
              "load_screen.tdf", "leaderboard.tdf", "startup.tdf", "death.tdf")),
    ("messages", ("messages.tdf", "old_translate.tdf")),
    ("orders", ("unitmissions.tdf", "unitchatter.tdf")),
    ("chapters", ("missions.tdf", "ipmissions.tdf")),
    ("units", ("unitnames.tdf", "npcs.tdf")),
    ("features", ("features.tdf",)),
    ("boneyards", ("boneyards.tdf",)),
    ("maps", ("maps.tdf", "ipmaps.tdf", "crusades.tdf", "abnar's terrace.tdf")),
)
"""The tables by what they name, in the order a pack's text.tdf holds them.
A table not listed names units."""

LEFT_OUT = ("customkeys.tdf",)
"""Tables no language gives wordings of its own."""

HEADINGS = {
    "menu": "Menus, buttons and hints",
    "messages": "Messages",
    "orders": "Orders and what a unit reports",
    "chapters": "Campaign chapters",
    "units": "Units, weapons and what they leave",
    "features": "Things on a map",
    "boneyards": "The Boneyards",
    "maps": "Maps and their sizes",
    "lists": "The War Room's lists and tips",
    "speech": "The Speech row",
}
"""What each group holds, as the chunks and text.tdf head it."""

PLACEHOLDER = re.compile(
    r"(?i)^(?:desc \d+|static\w*|help ?text|action ?text|unit ?text|tooltip|xxx|load(?:map|text)|map ?name"
    r"|file name template|percent|map info|chat:.*|player name can be.*|message from .*"
    r"|house name goes here|function|attribute|key|version|null)$", re.S)
"""Captions the screens fill in before they are seen, and names of units no player meets."""

PROGRAM = "kingdoms.icd"
"""The installed program, which holds the War Room's tips."""

LISTS = re.compile(r"boneyards/(?:ladders|profile)/[^/]*\.def$")
"""The installed files that name the War Room's ladders and a profile's pages."""

TITLE = re.compile(r"<S:(?:name|headline)=([^<>]+)>")
"""A title in one of those files."""


class KingdomsError(RuntimeError):
    """Game data that cannot be read."""


# --- The game's tables -------------------------------------------------------

def parse_tables(text: str) -> list:
    """Parse TDF as the game does, into [name, {key: value}, children] lists.

    Kingdoms' own tables hold stray marks check.parse_tdf refuses. Only
    spaces, tabs and line ends separate entries, so a stray ';' begins the
    next key, and a stray '}' ends the file.
    """
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    text = re.sub(r"//[^\n]*", "", text)
    root: list = ["", {}, []]
    stack = [root]
    position = 0
    while True:
        while position < len(text) and text[position] in " \t\r\n":
            position += 1
        if position >= len(text):
            return root[2]
        if text[position] == "[":
            end = text.find("]", position)
            opened = text.find("{", end)
            if end < 0 or opened < 0:
                return root[2]
            section = [text[position + 1:end].strip(), {}, []]
            stack[-1][2].append(section)
            stack.append(section)
            position = opened + 1
        elif text[position] == "}":
            if len(stack) == 1:
                return root[2]
            stack.pop()
            position += 1
        else:
            equals = text.find("=", position)
            end = text.find(";", equals)
            if equals < 0 or end < 0:
                return root[2]
            stack[-1][1][text[position:equals].strip().lower()] = text[equals + 1:end].strip()
            position = end + 1


def every_section(sections: list):
    """Each section of a parsed file, at any depth."""
    for section in sections:
        yield section
        yield from every_section(section[2])


# --- The game's screens ------------------------------------------------------

class PanelReader:
    """Reads a .gui file: numbers, and texts written as their length, a space and the bytes."""

    def __init__(self, data: bytes) -> None:
        self.data = data
        self.position = 0
        self.found: list[tuple[str, int, int]] = []

    def number(self) -> int:
        match = re.compile(rb"[ \t\r\n]*([+-]?\d+)").match(self.data, self.position)
        if match is None:
            raise KingdomsError(f"no number at byte {self.position}")
        self.position = match.end()
        return int(match.group(1))

    def numbers(self, count: int) -> list[int]:
        return [self.number() for _ in range(count)]

    def text(self, bare: bool = False) -> str:
        length = self.number()
        if length == 0 and bare:
            return ""
        start = self.position + 1
        self.position = start + length
        return self.data[start:self.position].decode("cp1252", errors="replace")

    def named(self) -> None:
        self.number()
        self.text()

    def frame(self) -> None:
        self.number()
        self.text()
        self.text()
        self.numbers(2)

    def caption(self) -> str:
        if self.number() >= 2:
            self.number()
        return self.text()

    def own_fields(self, kind: int) -> None:
        """The fields a control of this kind holds ahead of the common ones."""
        plain = {0: 0, 1: 1, 2: 1, 3: 1, 4: 2, 5: 3, 6: 17, 9: 2, 10: 10, 11: 14, 12: 7, 13: 3,
                 14: 4, 17: 2, 18: 4, 19: 2}
        if kind in plain:
            self.numbers(plain[kind])
        elif kind == 7:
            self.number()
            self.text()
            self.numbers(5)
        elif kind == 8:
            self.numbers(3)
            for _ in range(self.number()):
                self.text(bare=True)
                self.number()
                for _state in range(3):
                    self.frame()
            self.numbers(3)
            self.frame()
            for _sound in range(3):
                self.named()
            self.number()
        elif kind == 15:
            if self.number() >= 2:
                self.numbers(5)
            self.numbers(5)
        elif kind == 16:
            version = self.number()
            self.numbers(3 + (version >= 2) + 1)
        elif kind == 20:
            self.numbers(2)
            self.numbers(2 * self.number() + 1)
        elif kind == 21:
            version = self.number()
            self.numbers((version >= 3) + (version >= 2))
            self.text()
            self.numbers(21)
        else:
            raise KingdomsError(f"no control of kind {kind}")

    def control(self) -> None:
        """One control and those inside it; keeps each caption with its box."""
        self.own_fields(self.number())
        version = self.number()
        _x, _y, width, height = self.numbers(4)
        self.numbers(4 + 5 + 1)
        self.text()
        self.text()
        self.named()
        self.text(bare=True)
        self.numbers(2)
        for _ in range(self.number()):
            self.frame()
        for _ in range(self.number()):
            self.found.append((self.caption(), width, height))
        for _ in range(self.number()):
            self.named()
        if version >= 2:
            hint = self.caption()
            if "#" not in hint:
                self.found.append((hint, 0, 0))
        for _ in range(self.number()):
            self.control()


def panel_captions(data: bytes) -> list[tuple[str, int, int]]:
    """Each caption of a screen with its box's width and height, 0 and 0 for a hint."""
    reader = PanelReader(data)
    reader.control()
    return reader.found


# --- The installation --------------------------------------------------------

def archive_rank(path: Path) -> tuple[int, str]:
    """An archive's place, lowest first: the expansion's win, then the updates' by number."""
    name = path.name.lower()
    if name.endswith(".kmp"):
        return 0, name
    if name.startswith("ip"):
        return 9, name
    update = re.match(r"v(\d)rocket", name)
    return (1 + int(update.group(1)) if update else 1), name


def archives(game_dir: Path) -> list[Path]:
    """The game folder's archives and map packages, from lowest to highest precedence."""
    found = [p for p in game_dir.iterdir() if p.suffix.lower() == ".hpi"]
    for folder in game_dir.iterdir():
        if folder.is_dir() and folder.name.lower() == "maps":
            found.extend(p for p in folder.iterdir() if p.suffix.lower() == ".kmp")
    if not found:
        raise KingdomsError(f"{game_dir} holds no .hpi archive")
    return sorted(found, key=archive_rank)


def wanted(entry: str) -> bool:
    """Whether an archive's entry holds text a pack can replace."""
    folder, _, name = entry.lower().partition("/")
    if folder not in TEXT_FOLDERS or not name:
        return False
    if folder in ("maps", "kmap"):
        return name.endswith((".ota", ".txt"))
    return name.endswith(TEXT_FOLDERS[folder])


def read_files(game_dir: Path, tool: Path) -> dict[str, tuple[str, bytes]]:
    """Every file that holds text, by its folded path: the path as written and its bytes."""
    files: dict[str, tuple[str, bytes]] = {}
    with tempfile.TemporaryDirectory() as scratch:
        output = Path(scratch) / "entry"
        for archive in archives(game_dir):
            listing = subprocess.run([str(tool), "list", str(archive)], capture_output=True,
                                     text=True, errors="replace")
            if listing.returncode != 0:
                raise KingdomsError(f"{tool} does not list {archive.name}")
            for line in listing.stdout.splitlines():
                entry = line.split("\t", 1)[0]
                path = entry.replace("\\", "/")
                if not wanted(path):
                    continue
                if subprocess.run([str(tool), "extract", str(archive), entry, str(output)],
                                  capture_output=True).returncode != 0:
                    raise KingdomsError(f"{archive.name} does not give up {entry}")
                files[path.lower()] = (path, output.read_bytes())
    return files


def loose_files(game_dir: Path) -> dict[str, tuple[str, bytes]]:
    """The files outside the archives that hold text, as read_files gives an archive's."""
    files = {}
    folders = [p for p in game_dir.iterdir() if p.is_dir() and p.name.lower() == "boneyards"]
    for path in [*game_dir.iterdir(), *(p for folder in folders for p in folder.rglob("*"))]:
        written = path.relative_to(game_dir).as_posix()
        if path.is_file() and (written.lower() == PROGRAM or LISTS.match(written.lower())):
            files[written.lower()] = (written, path.read_bytes())
    return files


def program_tips(data: bytes) -> list[str]:
    """The tips the installed program holds: after its MarquiCorners, each to a multiple of four bytes."""
    data = data.partition(b"MarquiCorners\0")[2]
    tips: list[str] = []
    position = 2
    while len(tips) < TIPS:
        end = data.find(b"\0", position)
        if end < 0:
            break
        tips.append(decoded(data[position:end]))
        position += (end + 1 - position + 3) // 4 * 4
    return [tip for tip in tips if worded(tip)]


def decoded(data: bytes) -> str:
    return data.decode("cp1252", errors="replace")


# --- The listing -------------------------------------------------------------

def worded(text: str) -> bool:
    """Whether a text holds a word, and not only a number, a letter or a sign."""
    return re.search(r"[^\W\d_]{2}", text) is not None


def group_of(table: str) -> str:
    return next((group for group, tables in GROUPS if table in tables), "units")


def titled(name: str) -> str:
    """A map's name with a capital at the start of each word but "and", as the game names it."""
    words = name.split(" ")
    return " ".join(w if i and w == "and" else w[:1].upper() + w[1:] for i, w in enumerate(words))


class Listing:
    """The texts by id and the files by path, as they are gathered."""

    def __init__(self) -> None:
        self.texts: dict[str, dict] = {}
        self.files: list[dict] = []

    def add(self, name: str, group: str, english: str | None = None) -> dict:
        item = self.texts.setdefault(name, {"id": name, "en": english or name, "group": group, "refs": {}})
        if english:
            item["en"] = english
        return item

    def found(self, name: str, group: str) -> dict | None:
        """The item of a text the game looks up by its English, when it is one to translate."""
        name = name.strip()
        if name not in self.texts and (not worded(name) or PLACEHOLDER.match(name)):
            return None
        if any(mark in name for mark in ("]", "\n", "\r", "//", "/*", ";")):
            return None
        return self.add(name, group)


def gather(files: dict[str, tuple[str, bytes]]) -> dict:
    """The listing of an installation's files, as read_files gives them."""
    listing = Listing()

    def folder(name: str):
        prefix = name + "/"
        return [(path, files[path]) for path in sorted(files) if path.startswith(prefix)]

    for path, (_written, data) in folder("translate"):
        if path.split("/", 1)[1] in LEFT_OUT:
            continue
        group = group_of(path.split("/", 1)[1])
        for name, fields, _children in parse_tables(decoded(data)):
            item = listing.add(name, group, fields.get("english"))
            for field, short in LANGUAGES.items():
                if fields.get(field):
                    item["refs"][short] = fields[field]
    for name in [n for n, item in listing.texts.items() if not worded(item["en"])
                 and all(text == item["en"] for text in item["refs"].values())]:
        del listing.texts[name]

    for _path, (_written, data) in folder("units"):
        for name, fields, _children in every_section(parse_tables(decoded(data))):
            if not fields.get("name"):
                continue
            if name.lower() == "unitinfo":
                listing.found(fields["name"], "units")
            elif name.lower().startswith("weapon"):
                listing.found(fields["name"], "units")
    for _path, (_written, data) in folder("weapons"):
        for _name, fields, _children in every_section(parse_tables(decoded(data))):
            if fields.get("name"):
                listing.found(fields["name"], "units")
    for _path, (_written, data) in folder("features"):
        for _name, fields, _children in every_section(parse_tables(decoded(data))):
            if fields.get("description"):
                listing.found(fields["description"], "features")
    for _path, (_written, data) in folder("gamedata"):
        for _name, fields, _children in every_section(parse_tables(decoded(data))):
            if fields.get("commander") and fields.get("name"):
                listing.found(fields["name"].capitalize(), "units")
    for path, (_written, data) in folder("guis"):
        group = "boneyards" if path.startswith("guis/by") else "menu"
        try:
            captions = panel_captions(data)
        except (KingdomsError, IndexError):
            continue
        for text, width, height in captions:
            item = listing.found(text, group)
            if item is not None and width and height:
                item["box"] = min(item.get("box") or [width, height], [width, height])

    named = {}
    for _path, (_written, data) in folder("camps"):
        for _name, fields, _children in every_section(parse_tables(decoded(data))):
            mission = fields.get("missionfile", "")
            if mission:
                stem = mission.rsplit(".", 1)[0]
                named[f"missions/{stem.lower()}.txt"] = f"missions/{stem}.txt"
    for path, (_written, data) in folder("missions"):
        if path in named:
            listing.files.append({"path": named[path], "en": decoded(data)})
    for place in ("maps", "kmap"):
        for path, (written, data) in folder(place):
            if path.endswith(".ota"):
                # The game asks for a map's name by its file's, in small letters.
                listing.found(path[len(place) + 1:-len(".ota")], "maps")
                for _name, fields, _children in every_section(parse_tables(decoded(data))):
                    if fields.get("missiondescription"):
                        listing.found(fields["missiondescription"], "maps")
            elif decoded(data).strip():
                if place == "maps":
                    # The game asks for a map of its archives by its title.
                    written = "maps/" + titled(path[len("maps/"):-len(".txt")]) + ".txt"
                listing.files.append({"path": written, "en": decoded(data)})
    for _path, (_written, data) in folder("boneyards"):
        for title in TITLE.findall(decoded(data)):
            listing.found(title, "lists")
    if PROGRAM in files:
        for tip in program_tips(files[PROGRAM][1]):
            listing.add(tip, "lists")
    order = [group for group, _tables in GROUPS] + ["lists"]
    texts = sorted(listing.texts.values(), key=lambda item: order.index(item["group"]))
    return {"texts": texts, "files": listing.files}


def file_text(english: str) -> str:
    """A file's English as a translator's copy holds it: line feeds, no line ends or spaces after."""
    return english.replace("\r\n", "\n").replace("\r", "\n").rstrip()


def words(text: str) -> list[dict]:
    """The items of kingdoms-words.txt, or of a text of its form."""
    items: list[dict] = []
    heading = ""
    for paragraph in re.split(r"\n\s*\n", text):
        about: dict = {}
        lines = [line for line in paragraph.split("\n") if line and not re.match(r"#(?!#)", line)]
        names = [line for line in lines if not line.startswith(("##", "@"))]
        for line in lines:
            if line.startswith("##"):
                heading = line[2:].strip()
            elif line.startswith("@"):
                key, _, value = line[1:].strip().partition(" ")
                if key not in ("lines", "columns", "table", "english"):
                    raise KingdomsError(f"kingdoms-words.txt: no mark is named {key}")
                about[key] = value
        for number, name in enumerate(names, 1):
            item = {"id": name, "en": about.get("english", name), "heading": heading, "refs": {}}
            if "lines" in about:
                item["line"] = [number, len(names), names[0]]
            if "columns" in about:
                item["columns"] = int(about["columns"])
            if "table" in about:
                item["table"] = about["table"]
            items.append(item)
    return items


def with_words(texts: list[dict], added: list[dict]) -> list[dict]:
    """A listing's texts, and after them those of kingdoms-words.txt it does not have.

    A text of both keeps the listing's place and takes what the other says of
    its room. One of another table is a text of its own, whatever its id.
    """
    known = {(item.get("table"), item["id"]): dict(item) for item in texts}
    for item in added:
        have = known.setdefault((item.get("table"), item["id"]), item)
        have.update({key: item[key] for key in ("line", "columns") if key in item})
    return list(known.values())


def heading_of(item: dict) -> str:
    """What a text belongs to, as a chunk and text.tdf head it."""
    return item.get("heading") or HEADINGS[item["group"]]


def columns(text: str) -> int:
    """The characters of a text as the game counts them: a wide one is two."""
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def problems(item: dict, text: str) -> list[str]:
    """What a translation breaks of the rules of its own text."""
    found = []
    english = item["en"]
    if columns(text) > item.get("columns", columns(text)):
        found.append(f"has {columns(text)} characters, and its line {item['columns']}")
    if "line" not in item and not text.strip():
        found.append("is empty")
    if english.startswith("<") and english.find(">") > 0 and not (text.startswith("<") and ">" in text):
        found.append("does not stand in < and > as the English does")
    command = re.compile(r"(?<!\w)\+[a-z]+")
    if sorted(command.findall(english)) != sorted(command.findall(text)):
        found.append("does not keep the typed command")
    if item["id"].startswith("MESG_BOX_") and not re.match("[A-Z]", text):
        found.append("begins with no capital letter from A to Z, and its first letter is the key that answers")
    return found


def load(path: Path) -> dict:
    """A listing written by this tool, with the texts of kingdoms-words.txt."""
    try:
        listing = json.loads(path.read_text(encoding="utf-8"))
        ids = [item["id"] + item["en"] for item in listing["texts"]]
        ids += [item["path"] + item["en"] for item in listing["files"]]
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise KingdomsError(f"{path} is not a listing of tools/kingdoms.py: {error}") from error
    listing["texts"] = with_words(listing["texts"], words(WORDS.read_text(encoding="utf-8")))
    return listing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument("--game-dir", type=Path, required=True)
    parser.add_argument("--oa-tool", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    options = parser.parse_args(argv)
    tool = Path(shutil.which(options.oa_tool) or options.oa_tool).resolve()
    try:
        game_dir = options.game_dir.expanduser()
        listing = gather({**read_files(game_dir, tool), **loose_files(game_dir)})
    except (KingdomsError, OSError) as error:
        print(f"kingdoms: {error}", file=sys.stderr)
        return 2
    options.out.parent.mkdir(parents=True, exist_ok=True)
    options.out.write_text(json.dumps(listing, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    text_words = sum(len(item["en"].split()) for item in listing["texts"])
    file_words = sum(len(item["en"].split()) for item in listing["files"])
    print(f"{options.out}: {len(listing['texts'])} texts of {text_words} words, "
          f"{len(listing['files'])} files of {file_words} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
