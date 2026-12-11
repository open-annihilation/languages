# To do

## Portuguese (`pt-BR` and `pt-PT`)

Both packs are complete and check clean: every interface word of 0.8.9,
3.1c's texts, the units, the missions and the 175 briefings, fitting every
screen the text-fit check measures. These are what is left, most important
first. `python3 tools/screens.py <tag> …` (see
[adding a language, step 9](docs/new-language.md#9-look-at-it-in-the-game))
shows each problem on screen.

### 1. 3.1c's menu buttons draw a box for some Portuguese letters (engine; fixed for the next release)

**What the player sees** with engine 0.8.9. On 3.1c's own buttons and
labels, a box in place of a letter: `Opç□es` on the single-player menu,
`OP□□ES` and `Definiç□es` on the in-game menu, `Posiç□o` and
`Linha de vis□o` in the skirmish setup, `Sem narraç□o` on the briefing's
narration button, `Miss□o/mapa` in the load dialog, and in the European
pack `Tamanho do ecr□` in the visual options. The letters hit are ã, õ, Ã,
Õ, Ç, Â, Ê, Ô and À. Briefings, help and Open Annihilation's own screens
draw every letter.

**The cause.** 3.1c's menu fonts, `anims/hattfont12.GAF` and
`anims/hattfont11.GAF` (every copy: `totala1.hpi`, `ccdata.ccx`,
`btdata.ccx`, `rev31.gp3`), hold a box in those letters' Windows-1252
slots, the same picture as the font's frame 0. The engine's 3.1c screens
draw these fonts as FNT fonts read from their GAF
(`formats::fnt::parse_gaf`), and `frontend_renderer::fnt_font_characters`
counted such a font as an FNT font: every glyph a letter, at the FNT
fonts' slots, with no comparison to frame 0. So the boxes counted as
letters, and Ç took its box at `0xC7` instead of the real Ç in the DOS
slot `0x80`. The sprite paths (`gui_font_characters`, and gadget-render's
`font_characters` over `dialog_art.cpp`'s frames) were already right.

**The fix** is engine commit `a37729da`, for the release after 0.8.9:
`parse_gaf` marks its font `gaf_backed`, and `fnt_font_characters` reads
such a font as a GUI font, at the GUI fonts' slots and without the
glyphs that are frame 0's picture. A caption with such a letter is then
drawn whole in the modern fonts. `frontend-gadget-draw` covers a GUI
font whose placeholder glyphs equal glyph 0, and
`frontend-artless-draw-data` the installed fonts. With that build,
`tools/screens.py pt-PT` shows `Opções`, `Definições`, `Posição`,
`Linha de visão`, `Tamanho do ecrã`, `Missão/mapa:` and `Sem narração`
whole. `OPÇÕES` is on none of the pictures.

**Left:** the engine release that carries the fix. The packs need no
change.

### 2. A native speaker's reading

Neither pack has been read by a Brazilian or a Portuguese player. The
Brazilian pack's first revision was translated in one pass, and the words
of 0.8.5 to 0.8.9 in a second; the European pack was translated from the
English beside the Brazilian. Both follow their glossaries
(`docs/glossaries/pt-BR.md`, `docs/glossaries/pt-PT.md`). The choices made
with least certainty are under "Words to look at with native speakers".

## Words to look at with native speakers

The packs' translator was unsure of these, and gave reasons. Each line is
the English, the translation the pack uses, and why.

### Brazilian Portuguese (pt-BR)

- `Briefing` kept as a loanword, `Destróier`, `ABERTURA` for INTRO,
  `Sim`/`Não` for 3.1c's On/Off (as its French and Italian do), and
  `RECICLAR` for reclaim rather than `RECUPERAR`.
- The Serpent and the Scorpion left in English in the briefings, and every
  unit's proper name left in English (Peewee, Big Bertha) while the generic
  names are translated.
- "brain": cérebro, as the engine's German and French say it. Rush, Turtle,
  Learned and Teaching are Rush, Defensivo, Treinado and Didático.
- "seat" (a player's place): lugar. `vaga` is the other choice.
- "Held:" before a modifier's description: Segurada:. "hold" and "double"
  gestures: pressão longa, pressão dupla.
- "Bounce keys" and "Sticky modifiers": Teclas de ricochete and
  Modificadores aderentes. The systems' own names may differ.
- "Hold keys that latch": Teclas de segurar que fixam, which reads clumsily.
- The battle room's mutators button is Mutadores · desl. and Mutadores ·
  {count} lig.; Mutadores alone does not leave room for the state.
- "Turn every helper off": Desativar auxiliares, shortened to fit
  Settings › Accessibility.
- "Select Map": Escolher, as the map chooser's own button is too narrow for
  Escolher mapa.

### European Portuguese (pt-PT)

- The same choices as the Brazilian pack for the briefings, the unit names,
  INTRO, On/Off, RECICLAR and the brains.
- "view" (the part of the map on screen): vista, where the Brazilian pack
  says visão.
- "Return Fire" and "Roam": Ripostar and Vaguear.
- "Decoy Commander": Comandante Chamariz.
- "the Gauntlet" (Core mission 10): O Corredor de Fogo, since Corredor da
  Morte means death row in Portugal.
- "You", the score screen's row beside "AI Player": Jogador.
- "Seeking to attack / defend / guard / land": A ir atacar, A ir defender,
  A ir proteger, A ir aterrar.
- "Next": Seguinte, one letter longer than the Brazilian Próximo.
- "Antialias": Anti-aliasing, the loanword Portugal's players use.
- "Include in device backups": Incluir nas cópias de segurança, shortened
  to fit the game-files screen.
- "Hold keys that latch": Teclas de manter que fixam, which reads clumsily.
- "software centre": centro de software. "Edge scrolling": Deslocação pela
  margem.

### Japanese (ja)

- "brain": ブレイン, a loanword. A Japanese word for a computer player's mind
  did not read as the thing the Library installs.
- "computer player": コンピューター, as 3.1c's Computer. Spelling out
  「コンピュータープレイヤー」 would say the same thing twice beside ブレイン.
- Rush ラッシュ, Turtle 籠城, Learned 学習型, Teaching 指導型. Turtle is 籠城
  (holding a position), not タートル, which is also an animal.
- "Full 3D Mode": フル3Dモード. The label is フル3Dモードを許可.
- "Clone" (the key editor's Duplicate…, now Clone as New Layout…): クローン.
  複製 is the pack's old word for Duplicate, and a clone here is a key layout
  of the player's own. A player may still expect 複製.
- "WORLD", the Library heading over world tags, and "World: {tag} ({count})":
  ワールド and ワールド：{tag}（{count}）, parallel to タグ. The pack had no
  word for a mod's world.
- "Option", the name a Mac gives the Alt key: Alt, the key the pack and the
  glossary already name. A Mac's key is printed Option.
- "Ready when you are", the sample line in Arrange overlays' chat: 準備できたらどうぞ.
- The battle room's mutators button is ミューテ · オフ and ミューテ · {count}オン.
  ミューテーター does not fit on the button. The rest of the pack still says ミューテーター.
- "Paste Someone's Layout…": 他の人のキー配置を貼り付け…. 相手 would read as
  an opponent in a game.
- "New unit shadows": ユニットの新しい影, so it does not read as the shadows
  of new units.
- "rev", the English's short form ("{version} · rev {revision}" and the two
  like it): Rev., where "revision" spelt out stays リビジョン. リビジョン left no
  room for a mod's name in the Library's narrower list.

### Korean (ko)

- "brain": 브레인, a loanword, for the same reason as the Japanese.
- "computer player": 컴퓨터, as 3.1c's Computer.
- Rush 러시, Turtle 수비형, Learned 학습형, Teaching 교육용. Turtle is 수비형
  (a defensive style), not 거북, the animal.
- "Full 3D Mode": 완전 3D 모드, not 전체 ("whole"). The label is 완전 3D 모드 허용.
- "Clone": 복제, the same word the pack used for Duplicate…. Korean does not
  split the two, so the old translation moved with the English.
- "WORLD" and "World: {tag} ({count})": 월드 and 월드: {tag} ({count}),
  parallel to 태그. The pack had no word for a mod's world.
- "Option": Alt, the key the pack already names.
- "Ready when you are": 준비되면 말씀해 주세요.
- "helper": 보조, everywhere now. "Turn every helper off" said 도우미, as two
  of the old key counts did.
- "New unit shadows": 유닛의 새 그림자, so it does not read as a new unit's
  shadows.

### Russian (ru)

- "brain": мозг (and мозги on the Library's tab). As the engine's German and
  French do. Мозги can read a little colloquially.
- "computer player": компьютерный игрок, spelt out, because «встроенный
  компьютер» alone reads as hardware.
- Rush Раш, Turtle Оборона, Learned Обученный, Teaching Обучающий. Turtle is
  Оборона, not Черепаха, which is also a unit's name.
- "Full 3D Mode": полный 3D-режим. The label is Разрешить полный 3D-режим.
- "Clone": Клонировать, where Duplicate… was Дублировать…. The meaning moved
  from a duplicate to a layout of the player's own.
- "WORLD" and "World: {tag} ({count})": МИР (beside ТЕГИ) and Мир: {tag}
  ({count}). The pack had no word for a mod's world.
- "Option": Alt.
- "Ready when you are": По готовности, so the sample chat does not take a
  gender.
- The battle room's mutators button is Мутат. · выкл. and Мутат. · {count}.
  Мутаторы does not fit on the button. The rest of the pack still says мутаторы.
- "From {layout} · {n} keys and {m} helpers changed": Из {layout} · изменено
  клавиш: {n}, помощников: {m}. The counts take a colon, so they need no
  plural forms, and the layout's name follows Из as it is, as in Копия
  {layout} and На основе {layout}.
- "Sharing": Передача, the hacks' word for the area, now also the heading over
  the key editor's Share and Paste.
- "KEYS": КЛАВИШИ, in capitals beside КАРТЫ and ДОПОЛНЕНИЯ, now that it is also
  the key editor's header.
- "In use", the Library's pill: Выбрано, a short participle as the glossary
  has it, as Ukrainian's Обрано. Используется left no room for the pack's own
  name in the Library's narrower list.

### Ukrainian (uk)

- "brain": мозок (and мозки on the Library's tab). Мозки can read a little
  colloquially.
- "computer player": компʼютерний гравець, spelt out, because «вбудований
  компʼютер» alone reads as hardware.
- Rush Раш, Turtle Оборона, Learned Навчений, Teaching Навчальний. Turtle is
  Оборона, not Черепаха, which is also a unit's name.
- "Full 3D Mode": повний 3D-режим. The label is Дозволити повний 3D-режим.
- "Clone": Клонувати, where Duplicate… was Дублювати….
- "WORLD" and "World: {tag} ({count})": СВІТ (beside ТЕГИ) and Світ: {tag}
  ({count}).
- "Option": Alt.
- "Ready when you are": По готовності, so the sample chat does not take a
  gender.
- The battle room's mutators button is Мутат. · вимк. and Мутат. · {count}.
  Мутатори does not fit on the button. The rest of the pack still says мутатори.
- "From {layout} · {n} keys and {m} helpers changed": З {layout} · змінено
  клавіш: {n}, помічників: {m}, for the same reason as the Russian.
- "KEYS": КЛАВІШІ, in capitals beside МАПИ and ДОПОВНЕННЯ, now that it is also
  the key editor's header.

### Simplified Chinese (zh-Hans)

- "brain": 大脑, the mind, not a loanword. The pack already said 大脑 for the
  Library's Brains tab.
- "computer player": 电脑玩家, spelt out.
- Rush 速攻, Turtle 龟缩, Learned 学习, Teaching 教学. Turtle is the RTS
  sense of holing up, not 龟, the animal.
- "Full 3D Mode": 完整3D模式. The label is 允许完整3D模式.
- "Clone": 克隆, where Duplicate… was 复制…. A player may still expect 复制.
- "WORLD" and "World: {tag} ({count})": 世界 and 世界：{tag}（{count}）,
  parallel to 标签.
- "Option": Alt.
- "Ready when you are": 准备好了就说一声.
- "helper": 辅助, everywhere now. "Helpers act in every game" said 辅助键, but
  a helper is a setting, not a key.
- "Layouts", the heading in the key editor's More menu: 按键布局, the
  glossary's word, not 布局 alone.

### 0.9.3 words

The packs had no word for Enhanced Mode, so each one below is a new coinage.
"Lighter far units" means simpler animated bodies far away, not a lighter
colour. "Unit size" is the Graphics threshold where a unit becomes a dot,
not a unit's footprint. "match rules" is the room's shared rules of the
match, said beside "mod", and it is not the pack's older "game rules".
"Performance graph" and the email line had no earlier term in the pack.

### Bengali (bn)

- "Enhanced Mode": উন্নত মোড. "Revision {n}" on the switch is রিভিশন {n},
  the full word, while the pack's short "rev {revision}" stays রিভ.
- "match rules": ম্যাচের নিয়ম.
- "Lighter far units": দূরের হালকা ইউনিট. "Unit size": ইউনিটের মাপ.
- "Performance graph": কর্মক্ষমতার লেখ.
- The sign-in line says ইমেইল and ইনবক্স. The pack had no earlier word for
  either.

### Japanese (ja)

- "Enhanced Mode": 拡張モード, beside 開発者モード, not the loan エンハンスド.
- "match rules": 対戦ルール.
- "Lighter far units": 遠いユニットを軽く描く. "Unit size": ユニットの大きさ.
- "Performance graph": パフォーマンスグラフ.
- The sign-in line says メールアドレス and 受信トレイ. The pack had not
  named an inbox before.

### Korean (ko)

- "Enhanced Mode": 향상 모드. 강화 모드 was the other choice.
- "match rules": 대전 규칙.
- "Lighter far units": 가벼운 먼 유닛. "Unit size": 유닛 크기.
- "Performance graph": 성능 그래프.
- The sign-in line says 이메일 and 받은편지함. The pack had not named an
  inbox before.

### Polish (pl)

- "Enhanced Mode": Tryb ulepszony. Tryb rozszerzony was the other choice.
- "match rules": zasady meczu.
- "Lighter far units": Lżejsze dalekie jednostki. "Unit size": Rozmiar
  jednostki.
- "Performance graph": Wykres wydajności.
- The sign-in line says adres e-mail and skrzynka. The pack had not named
  an inbox before.

### Brazilian Portuguese (pt-BR)

- "Enhanced Mode": Modo aprimorado, so it does not say the same as the
  European pack's Modo melhorado.
- "match rules": regras da partida.
- "Lighter far units": Unidades distantes mais leves. "Unit size": Tamanho
  da unidade.
- "Performance graph": Gráfico de desempenho.
- The sign-in line says endereço de e-mail and caixa de entrada. The pack
  had not named an inbox before.

### European Portuguese (pt-PT)

- "Enhanced Mode": Modo melhorado.
- "match rules": regras da partida.
- "Lighter far units": Unidades distantes mais leves. "Unit size": Tamanho
  da unidade.
- "Performance graph": Gráfico de desempenho. Frames of the graph are
  fotogramas.
- The sign-in line says endereço de e-mail and caixa de entrada.

### Russian (ru)

- "Enhanced Mode": Улучшенный режим.
- "match rules": правила боя, not the pack's правила игры.
- "Lighter far units": Лёгкие дальние юниты. "Unit size": Размер юнита.
- "Performance graph": График производительности.
- The sign-in line says адрес электронной почты and входящие.

### Turkish (tr)

- "Enhanced Mode": Gelişmiş mod.
- "match rules": maç kuralları.
- "Lighter far units": Daha hafif uzak birimler. "Unit size": Birim boyutu.
- "Performance graph": Başarım grafiği.
- The sign-in line says e-posta adresi and gelen kutusu. The host stays
  kurucu, the pack's word.

### Ukrainian (uk)

- "Enhanced Mode": Покращений режим.
- "match rules": правила бою, not the pack's правила гри.
- "Lighter far units": Легші далекі підрозділи. "Unit size": Розмір
  підрозділу.
- "Performance graph": Графік швидкодії.
- The sign-in line says адреса електронної пошти and вхідні.

### Simplified Chinese (zh-Hans)

- "Enhanced Mode": 增强模式.
- "match rules": 对战规则.
- "Lighter far units": 更轻的远处单位. "Unit size": 单位大小.
- "Performance graph": 性能图. A frame of that graph is 帧.
- The sign-in line says 电子邮箱 and 收件箱.

### Traditional Chinese (zh-Hant)

- "Enhanced Mode": 增強模式.
- "match rules": 對戰規則.
- "Lighter far units": 更輕的遠處單位. "Unit size": 單位大小.
- "Performance graph": 性能圖. A frame of that graph is 影格.
- The sign-in line says 電子郵件 and 收件匣.

### 0.9.4 words

Graphics' Hardware acceleration became a Renderer of four: Software,
Hardware 2D, Legacy 3D and Full 3D. Legacy 3D is the turned 3D view as
0.9.3 drew it, the processor placing its pieces. Each pack names the four
on the Renderer strip and in its sentences alike, as the engine's notices
do; a strip segment is 76 points at 640x480, so a name over about 68 points
in the small font does not fit. Brain Lab is named from each pack's own
words for a brain and a lab; the engine's German, French, Spanish and
Italian keep "Brain Lab" as a name. These widths were measured from the
faces' advances, not with the text-fit check, which needs a game build.

### Bengali (bn)

- Legacy 3D: পুরোনো 3D. হার্ডওয়্যার 2D is the strip's widest caption, at
  about 70 points.
- Brain Lab: ব্রেইন ল্যাব.

### Japanese (ja)

- Software: ソフト, and Hardware 2D: ハード2D, since ソフトウェア does not fit
  the strip. Legacy 3D: レガシー3D. 従来3D was the other choice.
- Brain Lab: ブレインラボ.

### Korean (ko)

- Legacy 3D: 레거시 3D. 기존 3D was the other choice.
- Brain Lab: 브레인 연구소, with the pack's 연구소 for a lab. 브레인 랩 was the
  other choice.

### Polish (pl)

- Renderer: Renderer, its choices Programowy, Sprzętowy 2D, Starszy 3D and
  Pełny 3D. Sprzętowy 2D is the strip's widest caption, at about 70 points.
- Brain Lab: Laboratorium mózgów, where the engine's other European
  languages keep Brain Lab.

### Brazilian Portuguese (pt-BR)

- Software and Hardware 2D kept as written, as the engine's Spanish and
  Italian do. Legacy 3D: 3D legado.
- Brain Lab: Laboratório de cérebros.

### European Portuguese (pt-PT)

- The same names as the Brazilian pack: Software, Hardware 2D, 3D legado,
  3D completo.
- Brain Lab: Laboratório de cérebros.

### Russian (ru)

- The Renderer's choices are «Программный», «Аппаратный 2D», «Старый 3D»
  and «Полный 3D» in sentences, but the strip reads Программ. and Аппар. 2D:
  the full words are about 89 and 99 points wide. Полный 3D, at about 70,
  is the widest whole caption.
- Legacy 3D: Старый 3D. Прежний 3D does not fit the strip.
- Library › Brains › Open in Brain Lab: В ЛАБОРАТОРИЮ МОЗГОВ, in capitals
  beside its neighbours, shorter than ОТКРЫТЬ В ЛАБОРАТОРИИ МОЗГОВ.

### Turkish (tr)

- Renderer: Oluşturucu. Legacy 3D: Eski 3D. Klasik 3D was the other choice.
- Brain Lab: Beyin laboratuvarı.

### Ukrainian (uk)

- The Renderer's choices are «Програмний», «Апаратний 2D», «Старий 3D» and
  «Повний 3D» in sentences, but the strip reads Програмн. and Апарат. 2D,
  as the full words do not fit.
- Library › Brains › Open in Brain Lab: ДО ЛАБОРАТОРІЇ МОЗКІВ, in capitals
  beside its neighbours.

### Simplified Chinese (zh-Hans)

- Software: 软件, alone on the Renderer strip, where 软件渲染 would also fit.
  Legacy 3D: 旧版3D.
- "This map has start positions for {players} players", shown when there
  are more seats: 此地图只有{players}个出生位置。

### Traditional Chinese (zh-Hant)

- Software and Hardware: Taiwan's 軟體 and 硬體 (硬體2D), while the pack's
  older Hardware acceleration still says 硬件加速.


### Brain Lab's words

Brain Lab's panels, unit inspector, editor and keys came through the
interface words after 0.9.6: 143 words. The seat bar's columns, the
console's filters and the clock strip are compact; at 640x480 the seat
bar's columns give way to the seats' names down to their least widths, so
in Russian and Ukrainian, Polish too, the first headings (Metal, Energy,
Units) still end in an ellipsis there, as the English seat names do. At
1280x720 and wider every heading is whole. A factory's "yard" (YARD_OPEN,
BUGGER_OFF) had no word in any pack. Workbench stays as written, the
folder's name.

### Bengali (bn)

- Health: স্বাস্থ্য, the pack's first word for it; প্রাণ could read as lives.
- Bank: জমা ("saved up"). Stance: ভঙ্গি. Collapse and Expand: গুটাও and
  মেলে ধরো, kept apart from a Lua block's fold (ভাঁজ).
- Gone at tick: টিক {tick}-এ চলে গেছে, softer than destroyed. Brain Lab
  drawing: ব্রেইন ল্যাবের আঁকা, loose as a key name.

### Japanese (ja)

- Instructions: 計算量, not 命令数, which would meet the Orders column's 命令.
- Bank: 予備; 備蓄 is the weapon's Stockpile. Army: 戦力.
- Reload brain: 再読み込み alone, for the clock strip. Run to tick:
  ティックまで進める, long for the strip.
- Flags: ヤード開放, ヤード退避中, 被妨害 (jammed) and レーダー探知.

### Korean (ko)

- Instructions: 연산량, not 명령어, for the same reason as Japanese.
- Bank: 예비; 잔고 was the other choice. Army: 병력. Stance: 태세.
- Reload brain: 다시 불러오기 alone. Sleeping until tick: 슬립, a
  programmers' loanword.
- Flags: 야드 열림 and 야드 비우는 중.

### Polish (pl)

- Reload brain: Wczytaj ponownie, without mózg, for the clock strip;
  przeładować is the weapon's word.
- Go: Start; Idź reads as walking. Bank: Rezerwa; Zapas is the Stockpile.
- Prints and Debug: Wydruki and Diagnostyka, as the pack's Klawisze
  diagnostyczne. Health: Zdrowie, the pack's first word for it.
- Lua memory: Pam. Lua, so the game's font draws it narrower than Pamięć
  Lua. The match is a partia, while the 0.9.4 setup line says W meczu.

### Brazilian Portuguese (pt-BR)

- Bank: Saldo, as the engine's Spanish. Prints: Saídas. Random draws:
  Sorteios, which also suggests a lottery. Stops: Paradas.
- Flags: Indicadores. Script threads: Threads do script, a loanword.
- Fold and Unfold: Dobrar and Desdobrar, from code editors.
- Instructions and Lua memory: Instr. and Mem. Lua, to fit the seat bar at
  640x480; the timeline's graph says Instr. too.

### European Portuguese (pt-PT)

- The Brazilian pack's choices, with Paragens for Stops and Cronologia for
  the timeline. Bank is Saldo, as Reserva is the Stockpile.
- Changed by a reload: Alterada por um recarregamento no tick {tick},
  feminine for the partida the line does not name.

### Russian (ru)

- Bank: Резерв; Банк reads as a money bank and запас is resource storage.
- Go: Пуск, as the photo panel's Run. Ignore pauses: Без пауз, short for
  the strip.
- Seated: подключился, for "was not seated", to avoid repeating место.
- Flags: поза стройки (build stance), площадка (a factory's yard),
  маскировка заблокирована (cloak locked).
- Instructions and Lua memory: Инстр. and Пам. Lua, so the seat bar's
  other headings keep more of themselves at 640x480.

### Turkish (tr)

- A tick stays adım, with the ordinal dot keeping suffixes off the slot
  ({tick}. adımda). Step one tick: Tek adım ilerle.
- Instructions: Komutlar, which may read beside Emirler (orders);
  Talimatlar was the other choice. Bank: Birikim, a new term.
- Ignore pauses: Duraklamaları atla ("skip"). Built: Tamamlanma.
- Flags: uçak pisti (air base), alan açık and alanını boşaltıyor (the
  factory's yard). A hidden piece is saklı, apart from cloaked's gizli.
- Lua memory: Bellek, which the game's font draws narrower than Lua
  belleği.

### Ukrainian (uk)

- The Russian pack's choices: Резерв, Пуск, Без пауз, підключитися,
  Інстр. and Пам. Lua.
- The inspector's title is Підрозділ, as the seat bar's Підрозділи, while
  the key description keeps юніти, as its existing sibling does.

### Simplified Chinese (zh-Hans)

- Bank: 储备, as the engine's French Réserve; 余额 was the other choice.
- Replaying to tick: 重放, kept apart from 回放 (a recorded replay).
- Go: 前往. Owner: 所属. Seated: 入座 (未能入座), a new word.
- Flags: 机场 (air base, though it is a repair pad), 场地开放 and 清理场地
  (a factory's yard), 雷达光点 (radar contact).

### Traditional Chinese (zh-Hant)

- The Simplified pack's choices in Taiwan's words: 儲備, 重播, 前往, 所屬,
  入座, 機場, 場地開放, 清理場地, 雷達光點. Calls is 呼叫, Debug 偵錯.

- `fonts/engine-faces.json`, `tools/fonts.py` (`ENGINE_FACE_FILES`) and `fonts/README.md` record the engine's four base faces. From 0.9.1 the stack has a fifth, `NotoSansBengali-Bold-Endonyms.ttf`, after the CJK endonym face. Add it to the record and the checks, and make the record again from 0.9.1's `fonts` folder.
