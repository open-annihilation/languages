# SPDX-FileCopyrightText: The Open Annihilation Authors; see COPYRIGHT
# SPDX-License-Identifier: GPL-3.0-only

"""Kingdoms' texts: read from game data, prepared, checked, merged and measured.

Every text and file here is made up."""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import check, coverage, kingdoms, translate

MANIFEST = """# SPDX-FileCopyrightText: The Open Annihilation Authors; see COPYRIGHT
# SPDX-License-Identifier: GPL-3.0-only
oalang: 1
tag: ru
name: Русский
english-name: Russian
word: Russian
version: 1.0.0
text:
  needs: modern-fonts
packaging:
  revision: 1
  date: 2026-01-01
  packager: Fixture
"""

LISTING = {
    "texts": [
        {"id": "GREETING", "en": "%s greets %d friends.", "group": "messages",
         "refs": {"FR": "%s salue %d amis."}},
        {"id": "Save the Pie", "en": "Save the Pie", "group": "menu", "refs": {}, "box": [60, 20]},
        {"id": "Pie Keeper", "en": "Pie Keeper", "group": "units", "refs": {}},
        {"id": "TWO_LINES", "en": "One\\nTwo", "group": "messages", "refs": {}},
    ],
    "files": [
        {"path": "missions/pie01.txt", "en": "Find 3 pies.\r\n\r\nEat them.\r\n"},
        {"path": "maps/Pie Hill.txt", "en": "4 x 4  2 Player\r\n"},
    ],
}

WORDS = """# Made-up texts without an id.

## Entering the bakery

@ lines
@ columns 12
Welcome to
the bakery.

{baker} sells {count} pies
<Pies for {baker}>

# Its first letter is the key.
@ english N
MESG_BOX_NO

@ table interface.tdf
More pies…
"""

RUSSIAN = {
    "Welcome to": "Добро",
    "the bakery.": "пожаловать.",
    "{baker} sells {count} pies": "Пирогов: {count}, продаёт {baker}",
    "<Pies for {baker}>": "<Пироги для {baker}>",
    "MESG_BOX_NO": "N",
    "More pies…": "Ещё пироги…",
    "GREETING": "%s приветствует друзей: %d.",
    "Save the Pie": "Спасти пирог",
    "Pie Keeper": "Хранитель пирога",
    "TWO_LINES": "Раз\\nДва",
    "": "Английский",
}


def run(tool, args: list[str]) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = tool.main(args)
    return code, out.getvalue()


def table(*entries: tuple[str, str], word: str = "Russian") -> str:
    head = "// SPDX-License-Identifier: GPL-3.0-only\n"
    return head + "".join(f"[{name}]\n\t{{\n\t{word}={text};\n\t}}\n" for name, text in entries)


def panel(caption: str, hint: str, width: int, height: int, inside: str = "") -> str:
    """A made-up screen: a plain control with one caption and one hint."""
    def text(value: str) -> str:
        return f"{len(value)} {value}"

    return " ".join([
        "0", "2", f"5 5 {width} {height}", "0 " * 10 + text("name"), text("group"), "0", text("sound"),
        "0", "0 0", "0", "1", "1", text(caption), "0", "1", text(hint),
        f"1 {inside}" if inside else "0",
    ])


class ReadingTests(unittest.TestCase):
    def test_tables_are_read_past_stray_marks(self) -> None:
        sections = kingdoms.parse_tables(
            "// a remark\n[One] { English=First; /* no */ French=Premier; }\n"
            "[Two] {\n\tEnglish=Second;;\n\tGerman=Zweiter;\n}\n}\n[Lost] { English=Never; }\n")
        self.assertEqual([s[0] for s in sections], ["One", "Two"])
        self.assertEqual(sections[0][1], {"english": "First", "french": "Premier"})
        self.assertEqual(sections[1][1]["english"], "Second")

    def test_a_screens_captions_come_with_their_box(self) -> None:
        inner = panel("Eat", "Eats the pie", 40, 20)
        self.assertEqual(
            kingdoms.panel_captions(panel("Pies", "Your pies", 200, 100, inner).encode()),
            [("Pies", 200, 100), ("Your pies", 0, 0), ("Eat", 40, 20), ("Eats the pie", 0, 0)])
        with self.assertRaises(kingdoms.KingdomsError):
            kingdoms.panel_captions(b"99 nothing")

    def test_the_expansions_archive_wins_over_the_updates(self) -> None:
        names = ["IPEnglish.hpi", "V3Rocket.hpi", "Pie.kmp", "english.hpi", "V2Rocket.hpi"]
        self.assertEqual([p.name for p in sorted(map(Path, names), key=kingdoms.archive_rank)],
                         ["Pie.kmp", "english.hpi", "V2Rocket.hpi", "V3Rocket.hpi", "IPEnglish.hpi"])

    def test_a_maps_name_is_written_as_the_game_asks_for_it(self) -> None:
        self.assertEqual(kingdoms.titled("cakes and pies of old"), "Cakes and Pies Of Old")

    def test_texts_are_gathered_from_tables_and_from_data_no_table_holds(self) -> None:
        def entry(path: str, text: str) -> tuple[str, tuple[str, bytes]]:
            return path.lower(), (path, text.encode("cp1252"))

        listing = kingdoms.gather(dict([
            entry("translate/messages.tdf",
                  "[GREETING] { English=Hello, %s; French=Salut, %s; } [KEY] { English=Y; German=J; }"
                  "[Plus] { English=+; German=+; }"),
            entry("translate/customkeys.tdf", "[Tab] { English=Tab; }"),
            entry("units/keeper.fbi", "[UNITINFO] { Name=Pie Keeper; [WEAPON1] { name=Rolling Pin; } }"),
            entry("features/oven.tdf", "[Oven] { description=Old Oven; }"),
            entry("guis/pies.gui", panel("Bake", "#hidden", 50, 20)),
            entry("weapons/pin.tdf", "[PIN] { name=Flying Pin; }"),
            entry("Boneyards/Ladders/Pies.def", "{[Ladder<S:command=headline><S:headline=Best Bakers>]}"),
            entry("KINGDOMS.icd", "code\0MarquiCorners\0\1\1Eat pie\0Bake more\0\0\0\0"),
            entry("kmap/Pie Isle.ota", "[GlobalHeader] { missiondescription=4 x 4; }"),
            entry("camps/pies.tdf", "[MISSION0] { missionfile=Pie01.ota; }"),
            entry("missions/pie01.txt", "Bake."),
            entry("missions/unused.txt", "Nothing."),
        ]))
        texts = {item["id"]: item for item in listing["texts"]}
        self.assertEqual(set(texts), {"GREETING", "KEY", "Pie Keeper", "Rolling Pin", "Old Oven", "Bake",
                                      "Flying Pin", "Best Bakers", "Eat pie", "Bake more", "pie isle"})
        self.assertEqual(texts["GREETING"]["en"], "Hello, %s")
        self.assertEqual(texts["GREETING"]["refs"], {"FR": "Salut, %s"})
        self.assertEqual(texts["Bake"]["box"], [50, 20])
        self.assertEqual([item["path"] for item in listing["files"]], ["missions/Pie01.txt"])

    def test_the_loose_files_with_texts_are_read(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            game = Path(folder)
            for name in ("Boneyards/Ladders/Ladders.def", "Boneyards/Help/Help.def",
                         "Boneyards/Metagame/Darien.def", "KINGDOMS.icd", "Other.icd"):
                (game / name).parent.mkdir(parents=True, exist_ok=True)
                (game / name).write_bytes(b"pie")
            self.assertEqual(set(kingdoms.loose_files(game)), {"boneyards/ladders/ladders.def", "kingdoms.icd"})

    def test_the_words_file_says_what_a_text_needs(self) -> None:
        items = {item["id"]: item for item in kingdoms.words(WORDS)}
        self.assertEqual(items["the bakery."]["line"], [2, 2, "Welcome to"])
        self.assertEqual(items["the bakery."]["columns"], 12)
        self.assertNotIn("line", items["<Pies for {baker}>"])
        self.assertEqual(items["MESG_BOX_NO"]["en"], "N")
        self.assertEqual(items["More pies…"]["table"], "interface.tdf")
        with self.assertRaises(kingdoms.KingdomsError):
            kingdoms.words("@ rows 3\nPie")

    def test_the_words_file_of_this_repository_is_whole(self) -> None:
        items = kingdoms.words(kingdoms.WORDS.read_text(encoding="utf-8"))
        names = [item["id"] for item in items]
        self.assertGreater(len(names), 400)
        self.assertEqual(len(names), len(set(names)))
        for item in items:
            # The game itself breaks this one line, as it is longer than its row.
            if item["id"] != "registrations from the game yet.":
                self.assertEqual(kingdoms.problems(item, item["en"]), [], item["id"])
            self.assertTrue(item["heading"])
            self.assertFalse(any(mark in item["id"] for mark in ("[", "]", "//", ";")), item["id"])

    def test_a_wide_character_takes_two_columns(self) -> None:
        self.assertEqual(kingdoms.columns("パイ pie"), 8)

    def test_a_file_that_is_not_a_listing_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "listing.json"
            path.write_text('["Pie"]', encoding="utf-8")
            with self.assertRaises(kingdoms.KingdomsError):
                kingdoms.load(path)


class PackTests(unittest.TestCase):
    """A made-up pack, and the tools run on it as a translator runs them."""

    def setUp(self) -> None:
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.pack = self.root / "ru"
        self.pack.mkdir()
        (self.pack / "language.yaml").write_text(MANIFEST, encoding="utf-8")
        self.listing = self.root / "kingdoms.json"
        self.listing.write_text(json.dumps(LISTING), encoding="utf-8")
        self.work = self.root / "work"
        words = self.root / "words.txt"
        words.write_text(WORDS, encoding="utf-8")
        for patch in (mock.patch.object(translate, "ROOT", self.root),
                      mock.patch.object(translate.kingdoms, "WORDS", words)):
            patch.start()
            self.addCleanup(patch.stop)

    def prepare(self, *more: str) -> dict[str, str]:
        code, output = run(translate, ["prepare", "ru", "--work", str(self.work),
                                       "--kingdoms", str(self.listing), *more])
        self.assertEqual(code, 0, output)
        manifest = json.loads((self.work / "in" / "manifest.json").read_text(encoding="utf-8"))
        return {item["name"]: item["id"] for item in manifest["kingdoms"]}

    def chunks(self) -> str:
        return "\n".join(p.read_text(encoding="utf-8") for p in sorted((self.work / "in").glob("text-*.txt")))

    def translate_all(self, values: dict[str, str]) -> None:
        ids = {key: name for name, key in self.prepare().items()}
        for path in (self.work / "in").glob("text-*.txt"):
            keys = [line[1:] for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("@")]
            (self.work / "out" / f"{path.stem}.tsv").write_text(
                "".join(f"{key}\t{values[ids[key]]}\n" for key in keys), encoding="utf-8")
        briefs = self.work / "out" / "briefs"
        (briefs / "missions" / "pie01.txt").write_text("Найдите 3 пирога.\n\nСъешьте их.\n", encoding="utf-8")
        (briefs / "maps" / "Pie Hill.txt").write_text("4 x 4, игроков: 2\n", encoding="utf-8")

    def merged(self) -> None:
        self.translate_all(RUSSIAN)
        code, output = run(translate, ["merge", "--work", str(self.work)])
        self.assertEqual(code, 0, output)

    def check(self, *more: str) -> tuple[int, str]:
        return run(check, [str(self.pack), "--source", "--kingdoms", str(self.listing), *more])

    def test_a_chunk_tells_what_a_translator_needs(self) -> None:
        (self.pack / "interface.tdf").write_text(table(("Save the Pie", "Сберечь пирог"), word="ru"),
                                                 encoding="utf-8")
        self.prepare()
        text = self.chunks()
        for line in ("ID: GREETING", "EN: %s greets %d friends.", "FR: %s salue %d amis.",
                     "BOX: 60x20 pixels", "LINE: 2 of 2", "COLUMNS: 12", "TABLE: interface.tdf",
                     "OURS: Сберечь пирог"):
            self.assertIn(line, text.splitlines())

    def test_a_pack_goes_from_chunks_to_clean_and_whole(self) -> None:
        self.translate_all(RUSSIAN)
        code, output = run(translate, ["status", "--work", str(self.work)])
        self.assertEqual(code, 0, output)
        self.merged()
        words = (self.pack / "interface.tdf").read_text(encoding="utf-8")
        self.assertIn("[More pies…]\n\t{\n\tru=Ещё пироги…;", words)
        self.assertNotIn("More pies", (self.pack / "text.tdf").read_text(encoding="utf-8"))
        self.assertIn("[line]\n\t{\n\tRussian=Английский;", (self.pack / "speech.tdf").read_text(encoding="utf-8"))
        self.assertEqual((self.pack / "files" / "missions" / "pie01.txt").read_bytes(),
                         "Найдите 3 пирога.\r\n\r\nСъешьте их.\r\n".encode())
        code, output = self.check("--strict")
        self.assertEqual(code, 0, output)
        self.assertIn("10 of Kingdoms' 10 texts are translated", output)
        code, output = run(coverage, [str(self.pack), "--kingdoms", str(self.listing)])
        self.assertEqual(code, 0, output)
        self.assertIn("10 of Kingdoms' 10 texts and 2 of its 2", output)

    def test_only_what_is_missing_is_asked_for_again(self) -> None:
        self.merged()
        listing = json.loads(self.listing.read_text(encoding="utf-8"))
        listing["texts"].append({"id": "New Pie", "en": "New Pie", "group": "menu", "refs": {}})
        self.listing.write_text(json.dumps(listing), encoding="utf-8")
        for path in (self.work / "in").glob("*"):
            path.unlink()
        self.prepare("--missing")
        asked = [line for line in self.chunks().splitlines() if line.startswith("EN: ")]
        self.assertEqual(asked, ["EN: New Pie"])

    def test_a_missing_text_and_a_missing_file_are_told(self) -> None:
        self.merged()
        (self.pack / "text.tdf").write_text(table(("GREETING", RUSSIAN["GREETING"]), ("Old Pie", "Пирог")),
                                            encoding="utf-8")
        (self.pack / "files" / "maps" / "Pie Hill.txt").unlink()
        code, output = self.check()
        self.assertEqual(code, 0, output)
        self.assertIn("missing text: Save the Pie", output)
        self.assertIn("missing file: maps/Pie Hill.txt", output)
        self.assertIn("not in the game data: Old Pie", output)
        code, output = self.check("--strict")
        self.assertEqual(code, 1, output)
        code, output = run(coverage, [str(self.pack), "--kingdoms", str(self.listing)])
        self.assertEqual(code, 1, output)
        self.assertIn("missing: Save the Pie", output)
        self.assertIn("missing file: maps/Pie Hill.txt", output)
        self.assertIn("not in the game: Old Pie", output)

    def failing(self, name: str, text: str, expected: str) -> None:
        (self.pack / "text.tdf").write_text(table((name, text)), encoding="utf-8")
        code, output = self.check()
        self.assertEqual(code, 1, output)
        self.assertIn(expected, output)

    def test_changed_places_and_line_marks_fail(self) -> None:
        self.failing("GREETING", "%s приветствует друзей.", "text.tdf [GREETING]")
        self.failing("GREETING", "Друзей: %d, их приветствует %s.", "does not keep the order of its places")
        self.failing("TWO_LINES", "Раз, два", "does not keep the English's line marks")

    def test_a_character_no_face_draws_fails(self) -> None:
        self.failing("Save the Pie", "Спасти 𓀀", "U+13000")

    def test_another_languages_word_and_a_repeated_id_fail(self) -> None:
        (self.pack / "text.tdf").write_text(table(("Pie", "Пиріг"), word="Ukrainian"), encoding="utf-8")
        code, output = self.check()
        self.assertEqual(code, 1, output)
        self.assertIn("not the pack's word", output)
        (self.pack / "text.tdf").write_text(table(("Pie", "Пирог"), ("Pie", "Торт")), encoding="utf-8")
        self.assertEqual(self.check()[0], 1)
        (self.pack / "text.tdf").write_text(table(("Pie", "Пирог"), ("PIE", "ПИРОГ")), encoding="utf-8")
        self.assertEqual(self.check()[0], 0)

    def test_a_word_in_braces_may_move_and_not_go(self) -> None:
        self.failing("{baker} sells {count} pies", "Пироги продаёт {baker}", "drops {count}")

    def test_angle_brackets_stay(self) -> None:
        self.failing("<Pies for {baker}>", "Пироги для {baker}", "does not stand in < and >")

    def test_the_key_of_an_answer_is_a_latin_letter(self) -> None:
        self.failing("MESG_BOX_NO", "Нет", "its first letter is the key that answers")

    def test_a_text_of_several_lines_is_given_whole_and_fits(self) -> None:
        self.failing("Welcome to", "Добро", "gives 1 of the 2 lines of the text that begins: Welcome to")
        self.failing("Welcome to", "Добро пожаловать", "has 16 characters, and its line 12")
        texts = table(("Welcome to", "Привет!"), ("the bakery.", " "))
        (self.pack / "text.tdf").write_text(texts, encoding="utf-8")
        code, output = self.check()
        self.assertEqual(code, 0, output)
        self.assertNotIn("missing text: the bakery.", output)
        output = run(coverage, [str(self.pack), "--kingdoms", str(self.listing)])[1]
        self.assertNotIn("missing: the bakery.", output)

    def test_a_blank_value_is_only_for_a_line(self) -> None:
        self.failing("GREETING", " ", "gives the pack's word no value")

    def test_a_translators_mistakes_are_told_in_the_chunk(self) -> None:
        self.translate_all({**RUSSIAN, "Welcome to": "Добро пожаловать", "the bakery.": " ", "MESG_BOX_NO": "Нет"})
        output = "".join(run(translate, ["validate", "--work", str(self.work), path.stem])[1]
                         for path in sorted((self.work / "in").glob("text-*.txt")))
        self.assertIn("its line 12", output)
        self.assertIn("the key that answers", output)
        self.assertEqual(output.count("PROBLEM"), 2, output)

    def test_a_word_of_the_interface_keeps_its_place(self) -> None:
        path = self.pack / "interface.tdf"
        path.write_text(table(("More pies…", "Пироги"), ("Pie", "Пирог"), word="ru"), encoding="utf-8")
        self.merged()
        text = path.read_text(encoding="utf-8")
        self.assertEqual(text.count("[More pies…]"), 1)
        self.assertLess(text.index("ru=Ещё пироги…;"), text.index("[Pie]"))


if __name__ == "__main__":
    unittest.main()
