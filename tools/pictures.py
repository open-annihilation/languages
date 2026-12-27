#!/usr/bin/env python3
# SPDX-FileCopyrightText: The Open Annihilation Authors; see COPYRIGHT
# SPDX-License-Identifier: GPL-3.0-only

"""See a pack in both games: pictures, the texts that do not fit, and what is left in English.

    python3 tools/pictures.py TAG --oa-tool PATH --engine PATH --engine-source DIR
        [--kingdoms DIR] [--game-dir DIR] [--out DIR] [--sizes 640x480,1920x1080]
        [--jobs 8] [--only NAME[,NAME...]]

--engine is an engine build's executable and --engine-source the sources it
was built from. The pack is built first (tools/build.py). --kingdoms names a Total Annihilation:
Kingdoms installation and --game-dir one of Total Annihilation; a game that
is not named is left out. No run opens a window.

Kingdoms: the menus, a skirmish, a chapter and a room are played by the steps
below, and the War Room's screens by the steps of the engine's own checks with
their recorded service. Each scene is played in English too, and the two
pictures of its last frame are put side by side, English on the left. The
report covers every text that a scene draws on its way there.

Total Annihilation: tools/screens.py takes its pictures and the engine's
text-fit check opens every screen of Open Annihilation.

Everything goes to --out (local/pictures/TAG):

    kingdoms/<size>/<scene>.png     the two pictures of a scene
    kingdoms/<size>/<scene>.txt     what the run in the pack's language printed
    ta/<size>/<picture>.png         tools/screens.py's pictures
    report.txt                      each caption that was cut or drawn smaller,
                                    each text left in English, the text-fit
                                    check's answer, and the runs that failed

--only takes scenes by name, `war-room`, a War Room check's name, or `ta`.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import threading
import time
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import oamod_yaml  # noqa: E402
import screens  # noqa: E402

ENGLISH = "English"
HOSTS = threading.Lock()  # one host at a time holds the machine's port
FITTED = re.compile(r'Text fitted: (\d+) wide in (\d+)x(\d+), size (\d+) of (\d+), (\d+) rows, (cut|whole) (".*")$')


def checks(source: Path):
    """The engine's check that plays every screen of Kingdoms; its steps are used here."""
    for folder in ("src/kingdoms/app/tests", "tools"):
        sys.path.insert(0, str(source / folder))
    import check_native_pack_texts
    return check_native_pack_texts


def kingdoms_scenes(engine, width: int, height: int, name: str) -> dict[str, tuple[list, str | None]]:
    """Every screen outside the War Room: its steps and the menu it starts at.

    The menus are laid out at 640x480 at every size; a battle's menu is in the
    middle of the battlefield. `name` is typed where a player types."""
    click, key, said, control = engine.click, engine.key, engine.said, engine.control
    f1, f2, f4, enter, escape, tab, away = (
        engine.F1, engine.F2, engine.F4, engine.ENTER, engine.ESCAPE, engine.TAB, engine.AWAY)
    across, down = (width - 128 - 486) // 2 - 31, (height - 48 - 199) // 2 - 50

    def over(x, y):
        return [[{"kind": "pointer_move", "x": x, "y": y}], None, None]

    def menu(x, y):
        return click(x + across, y + down)

    battle = [None, click(121, 298), click(564, 137), click(563, 432), *[None] * 6]
    chosen = [*battle, control("a"), None, *over(width // 3, height // 2)]
    options = [None, click(553, 434), None]
    games = [None, click(518, 300), None]
    room = [*games, click(495, 435), None, said(name), tab, tab, said(name), enter, *[None] * 9]
    chapter = [*engine.darien_steps(), enter, None, None]
    made = {
        "main-menu": [None, *away],
        "main-menu-help": [None, *over(121, 298)],
        "single-player": [None, click(320, 300), None, *away],
        "single-player-name": [None, click(320, 300), None, said(name), *away],
        "book": [None, click(320, 300), None, said("Walk"), None, click(501, 374), None, None, None, *away],
        "aims": [*engine.darien_steps()[:3], click(562, 431), escape, None, None, None],
        "chapter": chapter,
        "chapter-information": [*chapter, f2, None, None],
        "skirmish": [None, click(121, 298), None, *away],
        "maps": [None, click(121, 298), click(564, 137), None, *away],
        "map-information": [None, click(121, 298), None, click(434, 137), None, None],
        "settings": [None, click(604, 36), None, None, None],
        # The button of Kingdoms' keys stands higher where the text above it takes more lines.
        "keys": [None, click(604, 36), None, engine.scrolled(153, 229, -9) + click(153, 317),
                 engine.scrolled(400, 229, -30), *[step for y in range(251, 190, -14) for step in (click(510, y), None)],
                 None, key(109, 16), None, None],
        "options": [*options, *away],
        "options-help": [*options, *over(434, 138)],
        "battle": chosen,
        "battle-builder": [*battle, [engine.CONTROL[0], *key(109, 16), engine.CONTROL[1]], *[None] * 4],
        **{f"battle-keys{end}": [*battle, [engine.CONTROL[0], *key(47, 56), engine.CONTROL[1]], None, None,
                                 *[engine.scrolled(120, 250, -3)] * turns, None, None]
           for end, turns in (("", 0), ("-lower", 5), ("-lowest", 30))},
        "battle-orders": [*chosen, *over(width - 64, 330)],
        "battle-chat": [*chosen, enter, None, said(name), enter, None, None, None],
        "battle-menu": [*battle, f1, None, None],
        "battle-options": [*battle, f1, None, menu(106, 139), None, None],
        "battle-exit": [*battle, f1, None, menu(275, 139), None, None],
        "battle-save": [*battle, f1, None, menu(442, 139), None, said(name), None, None],
        "battle-load": [*battle, f1, None, menu(358, 139), None, None],
        "battle-information": [*battle, f2, None, None],
        "leader-board": [*battle, f4, None, None, None],
        "diplomacy": [*battle, key(100, 7), None, None, None],
        "paused": [*battle, engine.PAUSE, None, None],
        "defeat": [*chosen, control("d"), *[None] * 1500],
        "games": [*games, *away],
        "join": [None, click(518, 300), None, click(128, 420), None, *away],
        "host": [*games, click(495, 435), None, *away],
        "room": [*room, *away],
        "room-chat": [*room, None, said(name), None, enter, None, None],
    }
    for page, x in (("interface", 207), ("music", 284), ("sound", 361), ("visual", 434)):
        made[f"options-{page}"] = [*options, click(x, 138), None, *away]
    found = {scene: (steps, None) for scene, steps in made.items()}
    for scene, first in (("map-chooser", "choosemap"), ("battle-room-menu", "battlemenumulti"),
                         ("earlier-main-menu", "mainmenu")):
        found[scene] = ([None, *away, None], first)
    return found


def read_ppm(data: bytes) -> tuple[int, int, bytes]:
    """The size and the pixels of a binary PPM."""
    _, size, _, pixels = data.split(b"\n", 3)
    width, height = map(int, size.split())
    return width, height, pixels


def write_png(path: Path, *pictures: tuple[int, int, bytes]) -> None:
    """Write pictures of one height side by side."""
    height = min(picture[1] for picture in pictures)
    rows = b"".join(b"\0" + b"".join(pixels[row * width * 3:(row + 1) * width * 3]
                                     for width, _, pixels in pictures) for row in range(height))
    body = b"\x89PNG\r\n\x1a\n"
    head = struct.pack(">IIBBBBB", sum(picture[0] for picture in pictures), height, 8, 2, 0, 0, 0)
    for kind, data in ((b"IHDR", head), (b"IDAT", zlib.compress(rows, 3)), (b"IEND", b"")):
        body += struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    path.write_bytes(body)


class Kingdoms:
    """The runs of Kingdoms in one language at one size."""

    def __init__(self, engine, game: Path, data: Path, packs: Path, word: str, size: str, out: Path):
        self.engine, self.game, self.data, self.packs = engine, game, data, packs
        self.word, self.size, self.out = word, size, out
        out.mkdir(parents=True, exist_ok=True)

    def command(self) -> list:
        return [self.game, "--game", "kingdoms", "--headless-check", "--skip-intro", "--mute", "--seed", "7",
                "--game-dir", self.data]

    def play(self, command, scene: str, steps, *, options=(), script=None, preferences=None, kept_home=None,
             place=None):
        """One run. Its report and its picture stay in `out`; both are returned."""
        with tempfile.TemporaryDirectory() as home:
            home = Path(kept_home or home)
            self.engine.install_pack(home, self.packs)
            inputs = home / "events.json"
            inputs.write_text(json.dumps({"list_texts": True, **(script or {}), "steps": [
                {"frame": at, "events": step} for at, step in enumerate(steps, 1) if step]}), encoding="utf-8")
            profile = self.engine.native_offline.ensure(home / "preferences.conf")
            kept = profile.read_text(encoding="utf-8")  # a home may be played in again
            with profile.open("a", encoding="utf-8") as file:
                for option, value in (preferences or {}).items():
                    if json.dumps(option) not in kept:
                        print(json.dumps(option), json.dumps(str(value)), file=file)
            picture = home / "frame.ppm"
            picture.unlink(missing_ok=True)
            run = subprocess.run(
                [*map(str, command), *map(str, options), "--resolution", self.size, "--language", self.word,
                 "--preferences-file", str(profile), "--frames", str(len(steps)), "--input-events", str(inputs),
                 "--snapshot", str(picture)],
                env=dict(os.environ, HOME=str(home), SDL_VIDEO_DRIVER="dummy", SDL_AUDIO_DRIVER="dummy",
                         **(place or {})),
                stdin=subprocess.DEVNULL, capture_output=True, timeout=300, check=False)
            report = run.stdout.decode("utf-8", "replace")
            ended = f"exit {run.returncode}" + ("" if picture.exists() else ", no picture")
            (self.out / f"{scene}.txt").write_text(
                f"{report}\n--\n{run.stderr.decode('utf-8', 'replace')}\n{ended}\n", encoding="utf-8")
            shown = picture.read_bytes() if picture.exists() else b"P6\n640 480\n255\n" + bytes(640 * 480 * 3)
            if picture.exists():
                (self.out / f"{scene}.ppm").write_bytes(shown)
            return report, shown

    def menu(self, scene: str, steps, first: str | None) -> None:
        """One of `kingdoms_scenes`."""
        hosts = scene in ("host", "room", "room-chat")
        # On Linux a host has an address of its own, so another check on the machine may host too.
        place = {"OA_KINGDOMS_BIND_ADDRESS": self.engine.addresses(20)[0]} if hosts else {}
        with HOSTS if hosts else contextlib.nullcontext():
            self.play(self.command(), scene, steps, script={"menu": first} if first else None, place=place)

    def war_room(self, check: str) -> None:
        """The screens one of the engine's War Room checks plays."""
        engine = self.engine

        def play(command, name, steps, _pack, _out, options=(), script=None, preferences=None, kept_home=None,
                 environment=None):
            del environment
            return self.play(command, f"war-room-{name.replace(' ', '-')}", steps, options=options, script=script,
                             preferences=preferences, kept_home=kept_home)

        engine.play = play
        engine.play_check(check, str(self.game), self.packs, self.out)


def war_room_run(arguments: list[str]) -> int:
    """This script as one War Room check's own process: the checks change the module they share."""
    source, game, data, packs, word, size, out, check = arguments
    os.environ["OA_KINGDOMS_GAME_DIR"] = data
    Kingdoms(checks(Path(source)), Path(game), Path(data), Path(packs), word, size, Path(out)).war_room(check)
    return 0


def kingdoms(args, word: str, name: str, packs: Path, only: set[str]) -> list[str]:
    """Play Kingdoms in both languages at every size; returns the report's lines."""
    engine = checks(args.engine_source)
    os.environ["OA_KINGDOMS_GAME_DIR"] = str(args.kingdoms)
    raw = args.out / "local"
    names = {"ta", "war-room", *engine.WAR_ROOM, *kingdoms_scenes(engine, 640, 480, name)}
    if only - names:
        raise SystemExit(f"--only: no scene {', '.join(sorted(only - names))}; there are {', '.join(sorted(names))}")
    jobs = []
    for size in args.sizes:
        width, height = map(int, size.split("x"))
        for language in (ENGLISH, word):
            runs = Kingdoms(engine, args.engine, args.kingdoms, packs, language, size, raw / language / size)
            for scene, (steps, first) in kingdoms_scenes(engine, width, height, name).items():
                if not only or scene in only:
                    jobs.append((scene, runs.menu, (scene, steps, first)))
            for check in engine.WAR_ROOM:
                if not only or only & {"war-room", check}:
                    jobs.append((check, subprocess.run, (
                        [sys.executable, __file__, "--war-room", *map(str, (
                            args.engine_source, args.engine, args.kingdoms, packs, language, size, runs.out,
                            check))],)))
    # The longest first: a War Room check is some twenty runs.
    jobs.sort(key=lambda job: job[1] is not subprocess.run)
    failed = []
    with ThreadPoolExecutor(args.jobs) as pool:
        for scene, done in [(job[0], pool.submit(job[1], *job[2])) for job in jobs]:
            try:
                done.result()
            except (OSError, subprocess.SubprocessError) as error:
                failed.append(f"{scene}: {error}")
    return [*failed, *compare(engine, args, raw, word)]


def compare(engine, args, raw: Path, word: str) -> list[str]:
    """Put the pictures side by side and read the reports."""
    fitted: dict[tuple, set[str]] = {}
    drawn: dict[str, set[str]] = {}
    failed = []
    for size in args.sizes:
        out = args.out / "kingdoms" / size
        out.mkdir(parents=True, exist_ok=True)
        for language in (ENGLISH, word):
            for report in sorted((raw / language / size).glob("*.txt")):
                text = report.read_text(encoding="utf-8")
                place = f"{size} {report.stem}"
                if not text.rstrip().endswith("\nexit 0"):
                    failed.append(f"FAILED {language} {place}: {text.rstrip().splitlines()[-1]}")
                if language != word:
                    continue
                for line in engine.drawn(text):
                    drawn.setdefault(line, set()).add(place)
                for line in text.splitlines():
                    if found := FITTED.match(line):
                        *numbers, state, caption = found.groups()
                        fitted.setdefault((state, json.loads(caption), *map(int, numbers)), set()).add(place)
                shutil.copyfile(report, out / report.name)
        for picture in sorted((raw / word / size).glob("*.ppm")):
            beside = raw / ENGLISH / size / picture.name
            shown = [read_ppm(path.read_bytes()) for path in (beside, picture) if path.exists()]
            write_png(out / f"{picture.stem}.png", *shown)
    lines = [f"Kingdoms: {len(drawn)} different texts drawn", ""]
    lines.append("CUT OR DRAWN SMALLER: how, the size of its letters and what it should be, its width and box")
    for (state, caption, width, box, high, size, wanted, rows), places in sorted(
            fitted.items(), key=lambda item: (item[0][0], item[0][5] / item[0][6], item[0][1])):
        if state == "cut" or size < wanted:
            lines.append(f"  {state} {size}/{wanted} {width} in {box}x{high} rows {rows} {caption!r}: {shown_in(places)}")
    # Open Annihilation's own screens shorten a caption with three points; the packs write the one sign.
    pack = "".join(path.read_text(encoding="utf-8") for path in (ROOT / args.tag).rglob("*.tdf"))
    shortened = [text for text in sorted(drawn) if text.endswith("...") and text not in pack]
    lines += ["", "SHORTENED, with the end of the caption left out"]
    lines += [f"  {text!r}: {shown_in(drawn[text])}" for text in shortened]
    lines += ["", "WITH ENGLISH WORDS: neither a name, a key nor sent by the service"]
    lines += [f"  {text!r}: {shown_in(drawn[text])}" for text in left_in_english(engine, args, drawn)]
    return [*lines, "", *failed]


def left_in_english(engine, args, drawn: dict[str, set[str]]) -> list[str]:
    """The drawn texts with English words that have no reason to be there."""
    service = engine.service_words()
    # While a player types a name, each part of it is drawn.
    whole = {found.lower() for text in (service, *drawn) for found in re.findall("[A-Za-z]+", text)}
    lettered = sorted(text for text in drawn if re.search("[A-Za-z]{2}", text))
    if len(lettered) * 2 > len(drawn):
        # A language in Latin letters: only a text that Kingdoms or Open Annihilation has in English.
        import made_up_pack
        files = made_up_pack.text_files(args.oa_tool, args.kingdoms)
        ids = made_up_pack.ids_of(files, args.engine_source / "docs/kingdoms/pack-words.md", args.kingdoms)
        words = re.findall(r"^\[(.+)\]$", (ROOT / args.tag / "interface.tdf").read_text(encoding="utf-8"), re.M)
        english = "\n".join([*ids.values(), *words])
        lettered = [text for text in lettered
                    if re.search(rf"(?<![A-Za-z]){re.escape(text.strip())}(?![A-Za-z])", english)]
    # The check knows its own pack's letters. Its reasons are the same for any others.
    return [text for text in lettered
            if not (re.fullmatch("[a-z]{2,}", text) and any(name.startswith(text) for name in whole))
            and engine.reason(re.sub(r"[^\x00-\x7f]", "\u0430", text), service, []) is None]


def shown_in(places: set[str]) -> str:
    """The first scene of each size, and how many there are."""
    first = {place.split()[0]: place for place in sorted(places, reverse=True)}
    return ", ".join(sorted(first.values())) + (f" ({len(places)})" if len(places) > len(first) else "")


def total_annihilation(args, tag: str) -> list[str]:
    """tools/screens.py at every size, and the engine's text-fit check."""
    lines = ["Total Annihilation"]
    for size in args.sizes:
        run = subprocess.run([sys.executable, str(HERE / "screens.py"), tag, "--engine", str(args.engine),
                              "--game-dir", str(args.game_dir), "--out", str(args.out / "ta" / size),
                              "--resolution", size], capture_output=True, text=True, check=False)
        lines += [f"  {size}: {run.stdout.count('took ')} pictures"]
        lines += [f"  {line}" for line in (run.stdout + run.stderr).splitlines() if not line.startswith("took ")]
    folder = args.out / "fit"
    shutil.rmtree(folder, ignore_errors=True)
    unpacked = folder / "user" / "Languages" / tag
    unpack(tag, unpacked)
    (folder / "prefs.conf").write_text(
        f'{screens.PREFERENCES}"open-annihilation.language" "{tag}"\n', encoding="utf-8")
    command = [str(args.engine), "--game-dir", str(args.game_dir), "--preferences-file", str(folder / "prefs.conf"),
               "--user-folder", str(folder / "user"), "--skip-intro", "--mute", "--check-text-fit",
               "--check-language", tag]
    for _ in range(100):
        run = subprocess.run(command, env=dict(os.environ, SDL_VIDEO_DRIVER="dummy", SDL_AUDIO_DRIVER="dummy"),
                             stdin=subprocess.DEVNULL, capture_output=True, text=True, errors="replace", check=False)
        said = [line for line in (run.stdout + run.stderr).splitlines()
                if line.strip() and "timing:" not in line]
        # The battle room needs the game's port, which another run on the machine may hold for a while.
        if not any("Address already in use" in line for line in said):
            break
        time.sleep(3)
    (folder / "log.txt").write_text("\n".join(said) + "\n", encoding="utf-8")
    said = [line for line in said if "text-fit check" in line or " wide in a box of " in line] or said
    return [*lines, f"  text-fit check, exit {run.returncode}:", *(f"    {line}" for line in said[-45:])]


def unpack(tag: str, folder: Path) -> None:
    """The built pack as an installed one."""
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    with zipfile.ZipFile(ROOT / "dist" / f"{tag}.oalang") as archive:
        archive.extractall(folder)


def main(argv: list[str]) -> int:
    if argv[:1] == ["--war-room"]:
        with contextlib.redirect_stderr(io.StringIO()):
            return war_room_run(argv[1:])
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tag")
    parser.add_argument("--engine", type=Path, required=True)
    parser.add_argument("--engine-source", type=Path)
    parser.add_argument("--oa-tool", type=Path, required=True)
    parser.add_argument("--kingdoms", type=Path)
    parser.add_argument("--game-dir", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--sizes", default="640x480,1920x1080", type=lambda value: value.split(","))
    parser.add_argument("--jobs", type=int, default=8)
    parser.add_argument("--only", default="", type=lambda value: set(filter(None, value.split(","))))
    args = parser.parse_args(argv)
    if args.kingdoms and not args.engine_source:
        parser.error("--kingdoms needs --engine-source")
    args.out = (args.out or ROOT / "local" / "pictures" / args.tag).resolve()
    for option in ("engine", "engine_source", "oa_tool", "kingdoms", "game_dir"):
        if path := getattr(args, option):
            setattr(args, option, path.expanduser().resolve())
    subprocess.run([sys.executable, str(HERE / "build.py"), args.tag, "--oa-tool", str(args.oa_tool)], check=True)
    values = oamod_yaml.loads((ROOT / args.tag / "language.yaml").read_bytes())
    for old in ("kingdoms", "local", "ta"):
        shutil.rmtree(args.out / old, ignore_errors=True)
    packs = args.out / "local" / "Languages"
    unpack(args.tag, packs / args.tag)
    lines = [f"Pictures of {args.tag}", ""]
    # Total Annihilation first: the engine's checks, once imported, add options to a launch of the game.
    if args.game_dir and (not args.only or "ta" in args.only):
        lines += [*total_annihilation(args, args.tag), ""]
    if args.kingdoms and args.only != {"ta"}:
        lines += kingdoms(args, values["word"], values["name"], packs, args.only)
    text = "\n".join(lines).rstrip() + "\n"
    (args.out / "report.txt").write_text(text, encoding="utf-8")
    print(text, end="")
    print(f"The pictures are in {args.out}")
    return 1 if "\nFAILED" in text else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
