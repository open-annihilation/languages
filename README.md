# Open Annihilation language packs

The sources of Open Annihilation's downloadable language packs (`.oalang`): Simplified Chinese, Traditional Chinese, Ukrainian, Korean, Japanese, Russian, Brazilian Portuguese, European Portuguese, Turkish, Polish and Bengali. Each pack is built and checked here, and published with the content library's publish script. That script also makes a GitHub release for each pack and revision, so a translation can ship without an engine release.

The five languages Total Annihilation 3.1c ships with (English, German, Spanish, French and Italian) need no pack: Open Annihilation reads them from the game's own data.

## Layout

- `zh-Hans/` holds the Simplified Chinese sources: `language.yaml`, the tables, `warmup.txt`, and the briefings under `files/`.
- `zh-Hant/` holds the Traditional Chinese sources, laid out the same way. Its text is drawn in the modern fonts, its hanzi from the pack's own face, cut from the same collection in Taiwan's forms. Taiwan, Hong Kong and Macau choose it; a bare `zh` chooses the Simplified pack.
- `uk/` holds the Ukrainian sources, laid out the same way. Its text is drawn in the modern fonts, and the sans faces that travel with the game hold Cyrillic, so the pack brings no font of its own.
- `ko/` holds the Korean sources, laid out the same way. Its text is drawn in the modern fonts, its Hangul from the pack's own face, cut from the same collection as the Chinese one.
- `ja/` holds the Japanese sources, laid out the same way. Its text is drawn in the modern fonts, its kana and kanji from the pack's own face, cut from the same collection in its Japanese forms.
- `ru/` holds the Russian sources, laid out the same way. Like Ukrainian, it is drawn in the modern fonts and brings no font of its own.
- `pt-BR/` holds the Brazilian Portuguese sources, laid out the same way. Its letters are all in the game's code page, but 3.1c's menu fonts lack ã, õ, Ç, Â, Ê, Ô and À, so it is drawn in the modern fonts and brings no font of its own.
- `pt-PT/` holds the European Portuguese sources, laid out the same way and drawn the same way as the Brazilian pack's. Portugal's system locale chooses it, as do those of the other countries that write European Portuguese; a bare `pt` chooses the Brazilian pack.
- `tr/` holds the Turkish sources, laid out the same way. Windows-1252 has ç, ö and ü but not ğ, ı, İ or ş, and 3.1c's menu fonts lack those letters, so it is drawn in the modern fonts and brings no font of its own.
- `pl/` holds the Polish sources, laid out the same way. Polish letters are outside 3.1c's menu fonts, so the pack is drawn in the modern fonts and brings no font of its own.
- `bn/` holds the Bengali sources, laid out the same way. Bengali's letters join, so the pack needs shaping and is offered only on a build that shapes. Its letters come from the pack's own face.
- `fonts/` holds the CJK fonts' recipes, the Bengali face's recipe, their licences and the pinned fontTools requirements, and `engine-faces.json`, the record of the characters the engine's own faces draw. The built fonts are not stored here.
- `tools/check.py` checks a pack. `tools/coverage.py` lists the engine's interface words a pack does not translate. `tools/build.py` builds a `.oalang`. `tools/fonts.py` builds the fonts. `tools/translate.py` prepares, checks and merges a new pack's translation from an existing pack. `tools/screens.py` takes pictures of a built pack's screens with an engine build. `tools/pictures.py` does so for both games and lists the captions that do not fit and what is left in English.
- `text.tdf`, `speech.tdf`, and `missions/`, `maps/` and `kmap/` under a pack's `files/` hold Total Annihilation: Kingdoms' texts, which Total Annihilation does not read. The Russian pack has them. `tools/kingdoms.py` lists the game's own texts for the other tools ([Kingdoms' texts](docs/new-language.md#kingdoms-texts)).
- `docs/` holds the guides: [adding a language](docs/new-language.md), [updating the packs for an engine release](docs/updating-a-pack.md), and each pack's glossary under `docs/glossaries/`, with the names and terms of Kingdoms in [kingdoms.md](docs/glossaries/kingdoms.md).
- `dist/` receives the built pack and its build info. `local/` holds downloads, the fontTools environment and the build stage. Neither directory is committed.

## Add a language, or update the packs

[docs/new-language.md](docs/new-language.md) is the whole way from nothing to a published pack: how the text is drawn, the manifest, the translation work and its rules, a font of its own, the checks, the pictures and publishing. [docs/updating-a-pack.md](docs/updating-a-pack.md) brings the packs up to a new engine release.

## Make the fonts

Simplified Chinese, Traditional Chinese, Korean and Japanese each ship a font, cut from the same Noto Sans CJK collection. Bengali ships its own face, Noto Sans Bengali Bold, cut from that family's zip with its shaping tables kept.

```sh
python3 tools/fonts.py
```

Downloads that are not already in `local/deps` are fetched and checked against the SHA-256 pins in `fonts/fonts.json`. Point `--deps` at a folder that already holds them:

```sh
python3 tools/fonts.py --deps /path/to/deps
```

The cut faces are written to `local/fonts/NotoSansCJKsc-Bold.otf`, `local/fonts/NotoSansCJKtc-Bold.otf`, `local/fonts/NotoSansCJKkr-Bold.otf`, `local/fonts/NotoSansCJKjp-Bold.otf` and `local/fonts/NotoSansBengali-Bold.ttf`. `python3 tools/fonts.py --self-test` checks the pins and the character sets and downloads nothing. See `fonts/README.md` for the cut and the licence.

## Check a pack

```sh
python3 tools/check.py zh-Hans --source
python3 tools/check.py --all --source
```

`--source` allows the font named in `fonts/fonts.json` to be absent from the source tree. To compare a pack with a player's game data, pass the game folder and an `oa-tool` built from the engine:

```sh
python3 tools/check.py zh-Hans --game-dir /path/to/game --oa-tool /path/to/oa-tool
```

The check exits 0 when the pack is clean, 1 when it found failures, and 77 when there is no pack.

The check reads the built face from `local/fonts` (or `--fonts`) when the pack's own `fonts/` folder does not hold it, and fails on any character of the pack's text that only a CJK face draws and the face does not hold. Before the face is built, `--source` checks the characters against the cut's recipe: the Simplified Chinese face's with the general standard table when `--deps` holds the Unihan archive, the Japanese face's with the Jōyō and Jinmeiyō kanji from the same archive (and JIS X 0208 alone without it), the Korean face's, Hangul, with no download, the Traditional Chinese face's, Big5, with no download, and the Bengali face's, the Bengali block with the danda and the joiners, with no download. It also fails on an `interface.tdf` translation that drops a place (`{name}`, `%s`) or a number of its English.

Every other character must have a glyph where the game draws it. In a pack whose text needs the modern fonts (`text: {needs: modern-fonts}`) or shaping (`text: {needs: shaping}`), each visible character must be in the engine's own faces or the pack's fonts, in a face every weight looks in. The engine's faces are read from `fonts/engine-faces.json`, or from an engine build's fonts folder with `--engine-fonts`:

```sh
python3 tools/check.py uk --engine-fonts /path/to/open-annihilation.app/Contents/Resources/fonts
```

A pack drawn in the game's own fonts keeps to their code page, Windows-1252. When the engine's faces change, record them again from a build's fonts folder (the bundle's `Contents/Resources/fonts` on macOS, the `fonts` folder beside the game elsewhere):

```sh
python3 tools/fonts.py --record-engine-faces /path/to/fonts
```

## Coverage

```sh
python3 tools/coverage.py zh-Hans --oa-tool /path/to/oa-tool
```

This asks the engine build for its interface words (`oa-tool interface-words --json`) and prints each one the pack does not translate (`missing:`) and each section of the pack's `interface.tdf` the engine no longer has (`not in the engine:`). `--words FILE` reads a listing saved from that command instead. It exits 0 when the pack covers the build exactly.

## Build a pack

```sh
python3 tools/build.py zh-Hans --oa-tool /path/to/oa-tool
```

This checks the source, stages it with the font and the font licence, if it names one, checks the staged folder, and runs `oa-tool pack`. The pack is `dist/zh-Hans.oalang`. Beside it, `dist/zh-Hans.oalang.json` records the tag, revision, commit, whether the worktree was dirty, and the file's size and SHA-256. A second build of the same commit produces the same bytes. `OA_TOOL` names the tool when `--oa-tool` is omitted. Pass no tag to build every pack. A pack that names a font, Simplified Chinese, Traditional Chinese, Korean, Japanese or Bengali, needs it built first (`python3 tools/fonts.py`); Ukrainian needs none:

```sh
python3 tools/build.py uk --oa-tool /path/to/oa-tool
```

## A new revision

Fix the translation, then bump `packaging.revision` and `packaging.date` in the pack's `language.yaml`. Commit and push to `main`. From that clean commit, build the pack. The maintainer publishes it with the content library's publish script, which reads the build info and makes the GitHub release for that pack and revision (for example `zh-Hans-r1`, `zh-Hant-r1`, `uk-r1`, `ko-r1`, `ja-r1`, `ru-r1`, `pt-BR-r1`, `pt-PT-r1`, `tr-r1`, `pl-r1` or `bn-r1`).

## Licences

The tables, briefings and tools are GPL-3.0-only, the same terms as the engine (`LICENSE`, `COPYRIGHT`). The CJK fonts are under the SIL Open Font License 1.1 (`fonts/NotoSansCJK-OFL.txt`). The Bengali face is under the same licence with its own copyright (`fonts/NotoSansBengali-OFL.txt`). The Ukrainian, Russian, Portuguese, Turkish and Polish packs carry no font.

## Tests

```sh
python3 -I -m unittest discover -s tests -t .
```

The tests use the standard library only. They do not need a network connection, game data or a real `oa-tool`.
