# Russian (ru) glossary and style guide for Open Annihilation

One glossary, one voice. Every translator follows this file exactly. When a
term is listed here, use it as written, every time. When a term is not
listed, choose the natural modern Russian a Russian RTS player would expect
(the Russian editions of StarCraft II, Warcraft III and Command & Conquer 3
/ Red Alert 3 are the model), and keep your own choice consistent within
your chunk.

Russian is its own language. The Ukrainian pack shows the tables' structure,
the context of a line and where a caption had to be shortened; it is never a
source of words. The letters і, ї, є and ґ never appear in Russian text, and
neither do Ukrainian words that happen to use shared letters (`мапа`, `обрати`,
`наразі`, `типові`, `підрозділ` and the like).

## 1. Voice and grammar

- The player is addressed as `вы`, lower case, and only when the sentence
  needs a subject at all. Most interface sentences need none.
- Instructions to the player: the formal imperative. "Try again later." →
  `Попробуйте ещё раз позже.`, "Choose the mod from the main menu." →
  `Выберите мод в главном меню.`, "Press any key" → `Нажмите любую клавишу`.
- Statements and hints: full sentences in the present or past, neutral
  register. "Settings were not saved." → `Настройки не сохранены.`,
  "The processor draws and scales the view." → `Процессор рисует и
  масштабирует изображение.`
- Confirmation questions: the infinitive. "Replace the game files?" →
  `Заменить файлы игры?`, "Remove {name}?" → `Удалить {name}?`
- Labels, buttons, menu items, settings names, headings: noun phrases or
  infinitives, as Russian interfaces write them. "Open folder" → `Открыть
  папку`, "Try again" → `Повторить`, "Mouse wheel zoom" → `Масштаб
  колесом мыши`, "Restore defaults" → `Сбросить`.
- Short status words: the short participle, neuter when there is no noun
  (`Установлено`, `Скачано`, `Не найдено`), a noun of action with an
  ellipsis for a process (`Загрузка…`, `Скачивание…`, `Ожидание…`),
  `Ошибка` for "Failed".
- Mission briefings and in-fiction messages (HQ talking to the Commander):
  a military register. Orders in the formal imperative (`Уничтожьте`,
  `Захватите`, `Удерживайте позицию`), reports in short declarative
  sentences. CORE's voice is colder and more mechanical than ARM's
  (`ВЫПОЛНЯЙТЕ НЕМЕДЛЕННО.`), as the English is.
- English capitals (OPEN FOLDER, SETTINGS) stay capitals in Russian:
  `ОТКРЫТЬ ПАПКУ`, `НАСТРОЙКИ`. Title Case English ("Load Game") becomes
  sentence case in Russian (`Загрузить игру`), and so does a button whose
  English is no longer in capitals (Change… `Изменить…`).
- Key names stay in Latin as the keyboard prints them: Shift, Ctrl, Alt,
  Esc, Escape, Enter, Tab, F1–F12, Space (`пробел` only in a sentence).
  Acronyms kept in Latin: TCP, IP, CD, DirectPlay, DLL, URL, GPU, CPU, HUD,
  fps, ID, AI only inside a file or key name. Otherwise `ИИ` for AI, `ЭМИ`
  for EMP, `ПРО` for anti-missile defence.
- Units of measure: `КБ`, `МБ`, `ГБ`, `мс`, `с`, `мин`; a space between the
  number and the unit (`2 ГБ`, `60 fps`). Sizes the engine fills in
  (`{size}`) are written by the engine as they are.
- Punctuation: Russian quotes `«…»`, inner quotes `„…“`. The dash in a
  sentence is `—` with spaces. Keep `…` or `...` as the English writes it.
  Never write `;` anywhere (a table value ends at `;`); use a full stop, a
  comma or a dash instead. A colon after a label stays a colon.
- `ё` is always written where it belongs, as the Russian editions of
  Blizzard's games write it: `ещё`, `всё`, `её`, `самолёт`, `манёвр`,
  `объём`, `включён`, `сохранён`, `отключён`, `приём`, `вертолёт`, `зелёный`,
  `чёрный`, `Орёл`, `Ёж`. Never an `е` where `ё` belongs.

## 2. Placeholders and numbers (hard rules)

- Every placeholder of the English stays, exactly as written: `{name}`,
  `{size}`, `%s`, `%d`, `%i`, `%.1f`, `%%`, `%1$s` and so on. Never
  translate, drop, add or respell one.
- printf conversions (`%s`, `%d`, …) stay in the same ORDER as in the
  English, because they are filled in that order. Reword the sentence around
  them. `{name}` slots may move freely.
- Every number written in digits in the English stays (`1/32`, `2x`,
  `3.1c`, `16x16`, `9 x 21`).
- Staged captions written with `|` (`Easy|Medium|Hard`): exactly the same
  number of stages, each translated in order.
- A slot's value has no case: the engine fills in a name in the nominative.
  Put the slot where the nominative is right: after a colon (`Установка:
  {name}`), after a noun that governs it (`мод {name}`, `карта {name}`,
  `версия {to}`), or as the subject (`{name} установлен`). Never decline
  around a slot (`{name}а`, `в {name}е`).
- A count's noun takes a form that depends on the number (1 карта, 2 карты,
  5 карт), which a slot does not know. Put the noun before the number with a
  colon (`Карт: {count}`, `Файлов: {n}`), or use an abbreviation that does
  not change (`{n} шт.`, `{n} мин`, `{n} с`), or a word that does not agree
  (`{count} из {total}`).
- Past tense after a slot has a gender the slot does not know. Prefer a
  passive with a neuter subject, a noun or a present tense: "{name} left the
  game" → `{name} покидает игру` or `{name}: выход из игры`, not `{name}
  покинул игру`.
- Two slots are filled with a word this pack translates in a case, not the
  nominative, so their sentences keep one shape: `{device}` is `устройстве`
  (or the platform's own name), always written `на этом {device}`, and
  `{cloud}` is `облаке` (or the service's name), always `в {cloud}`. A
  sentence that needs another case is rebuilt around them.
- A tab or a line break never goes into a translation.

## 3. Names kept as written

- **ARM** and **CORE**, the two sides: always Latin capitals, whatever the
  English case (Arm, Core, ARM, CORE). `войска CORE`, `Командир ARM`,
  `Кампания ARM`. They do not decline. As a bare subject they take a
  singular verb in the present or future (`CORE ждёт в засаде`, `ARM
  прибывает на Гидросс`). A past tense would need a gender they do not
  have: write `силы CORE построили`, `противник проник`, or a present
  tense instead.
- Open Annihilation, OA, Core Prime (the service and registry), Total
  Annihilation, Total Annihilation: The Core Contingency, Battle Tactics, Core
  Contingency, Cavedog Entertainment, GT Interactive, Steam, Steam Deck,
  Steam Input, GOG, Windows, macOS, Linux, DirectX, DirectPlay: as written,
  undeclined.
- File names, folder names, extensions, keys, URLs, version strings (`3.1c`,
  `oamod.yaml`, `totala1.hpi`, `.oalang`, `Mods`): as written.

## 4. Fiction: places and names

Invented names are transliterated into Cyrillic, by their English sound;
ordinary words are translated. Places do not take the ARM/CORE Latin rule:
`CORE Прайм` keeps CORE in Latin because it is the side's name.

| English | Russian |
|---|---|
| Core Prime (the CORE home planet, in the fiction) | CORE Прайм |
| Empyrrean | Эмпирриан |
| Galactic Gate / the Gate | Галактические врата / Врата |
| Thalassean | Таласиан |
| Tergiverse IV | Тергиверс IV |
| Barathrum | Баратрум |
| Rougpelt | Ругпелт |
| Aqueous Minor | Аквеус Минор |
| Aqueous Body 397 | водоём 397 |
| Aegus | Эгус |
| Dump (moon of Core Prime) | Свалка |
| Hydross | Гидросс |
| Lusch | Луш |
| Temblor | Темблор |
| Gelidus | Гелидус |
| Krogoth | Крогот |
| Central Consciousness | Центральное Сознание |
| Larab Harbor | гавань Лараб |
| Bromid Maze | Лабиринт Бромид |
| Brooban's Isle | остров Брубана |
| Motien Ramp | Насыпь Мотиен |
| Landown's Interface | Разлом Лэндауна |
| the Abutment | Контрфорс |
| Xantippe's Abyss | Бездна Ксантиппы |
| Slolam Pilago | Слолам Пилаго |
| Isle Parche | остров Парче |
| the Lost Isle | Затерянный остров |
| Vebreen Fleet / Vebreen Atoll | Вебринский флот / атолл Вебрин |
| Nigh Pilago | Най Пилаго |
| Cloud Isle | Облачный остров |
| Crustal 2, Crustal 12 (a world's crustal plates) | плита 2, плита 12 |
| Novespin IV / Novaspin IV (the English has both) | Новеспин IV / Новаспин IV |
| the alien beacon | инопланетный маяк |
| the contingent Core Commander | резервный Командир CORE |
| the Serpents of Hydross (Sea Serpent) | морские змеи |
| the Scorpions of Lusch | Скорпионы |
| the Cloud Fortress | Облачная крепость |
| the Gauntlet (a passage) | Огненный коридор |
| vermin (CORE's word for ARM) | нечисть |
| the Arm/Core war | война ARM и CORE |
| patterning (CORE's transfer of minds into machines) | перенос сознания |
| nanolathe, nanolathing | наносборщик, наносборка |

Briefing headings and set phrases:

| English | Russian |
|---|---|
| MISSION 1.0001ARME / Mission T01: | МИССИЯ 1.0001ARME / Миссия T01: |
| INFO FEED, INTEL FEED | СВОДКА |
| INTELL-TAP | РАЗВЕДДАННЫЕ |
| END / DO SO NOW. | КОНЕЦ / ВЫПОЛНЯЙТЕ НЕМЕДЛЕННО. |
| PRIORITY / SPECIAL PRIORITY / PRIORITY CRITICAL / Top Priority | ПРИОРИТЕТ / ОСОБЫЙ ПРИОРИТЕТ / ВЫСШИЙ ПРИОРИТЕТ / Высший приоритет |
| WARNING / Attention / Emergency! / Alert! | ВНИМАНИЕ / Внимание / Тревога! / Тревога! |
| Suggestions: / Battle Tactics: / Note: | Советы: / Боевая тактика: / Примечание: |
| To complete this mission you must … | Для выполнения миссии … (imperative) |

The Battle Tactics missions' places (Hanan, Lipar, Meraldi, Wayneston,
Vetes, Ansapp, Novespin IV, Ravenstein, Yrdac, Prasad, Destral II, Kerrap,
Arnen, Zedtopt, Guditha, Grantham, Krocark, Terseknos, Labrodorite, Kral,
Caranat, Retorb, Chimo, Rotrey, Yollets and the rest) are transliterated once
in `missions.tdf`; the briefings use the same spelling.

## 5. Game terms

| English | Russian |
|---|---|
| Commander | Командир (capitalised, as the English does) |
| unit | юнит (interface, help); подразделение, войска, силы (briefings) |
| building, structure | здание, сооружение |
| Kbot, KBot | К-бот (К-боты, К-ботов) |
| vehicle | машина; vehicles collectively: техника |
| tank | танк |
| aircraft, plane | самолёт; aircraft collectively: авиация |
| ship | корабль |
| submarine, sub | подлодка (подводная лодка in a sentence) |
| hovercraft | ховеркрафт |
| hovertank | ховертанк |
| seaplane | гидросамолёт |
| amphibious | амфибия (`К-бот-амфибия`, `танк-амфибия`) |
| builder (a unit that builds) | строитель |
| factory, plant | завод |
| lab (Kbot Lab) | лаборатория |
| shipyard | верфь |
| metal | металл |
| energy | энергия |
| resources | ресурсы |
| storage | запас (amount), хранилище (building) |
| income / production | доход / производство |
| metal extractor (mex) | экстрактор металла |
| metal maker | синтезатор металла |
| solar collector | солнечный коллектор |
| wind generator | ветрогенератор |
| tidal generator | приливный генератор |
| fusion reactor / fusion power plant | термоядерный реактор / термоядерная электростанция |
| geothermal | геотермальный |
| radar / sonar | радар / сонар |
| jammer (radar/sonar) | глушитель (глушитель радаров, глушитель сонаров) |
| line of sight, LOS | обзор |
| cloak, cloaked | маскировка, замаскирован |
| stealth | стелс |
| wreck, wreckage, corpse | обломки |
| feature (rocks, trees, wrecks on a map) | объект |
| laser / plasma | лазер / плазма (лазерный, плазменный) |
| missile / rocket | ракета / реактивный снаряд (rocket launcher: реактивная установка) |
| artillery | артиллерия |
| flak | зенитный огонь (flak gun: зенитная пушка) |
| torpedo / depth charge | торпеда / глубинная бомба |
| mine | мина |
| nuke, nuclear missile | ядерная ракета |
| anti-nuke, missile defense | ПРО, противоракетная оборона |
| EMP | ЭМИ |
| D-Gun (Disintegrator Gun) | D-пушка (дезинтегратор) |
| anti-air | ПВО, зенитный |
| ally, alliance | союзник, союз |
| enemy | противник (враг in speech and briefings) |
| team | команда |
| kills / losses | уничтожено / потери |
| veteran / veterancy | ветеран / опыт |
| victory / defeat | победа / поражение |
| paused | пауза |
| Tech Level 1 / 2 | Тех. уровень 1 / Тех. уровень 2 |
| Adv., Advanced (unit names) | Улучш. (written out, `Улучшенный`, where the English writes Advanced and the line has room) |
| build menu | меню строительства |
| control group | группа |
| selection, select | выделение, выделить |
| waypoint | путевая точка |
| queue | очередь |
| self-destruct | самоуничтожение |
| wall (Fortification Wall, DT) | стена; Dragon's Teeth: надолбы |

### Orders (buttons and their states; also used in touch controls)

| English | Russian |
|---|---|
| ATTACK | АТАКА |
| MOVE | ДВИЖЕНИЕ |
| STOP | СТОП |
| PATROL | ПАТРУЛЬ |
| DEFEND / GUARD | ОХРАНА |
| RECLAIM | УТИЛИЗ. (утилизация, утилизировать in text) |
| REPAIR | РЕМОНТ |
| CAPTURE | ЗАХВАТ |
| LOAD / UNLOAD (transports) | ПОГРУЗ. / ВЫГРУЗ. (погрузка / выгрузка in text) |
| ORDERS | ПРИКАЗЫ |
| BUILD | СТРОЙКА (строительство in text) |
| BLAST / D-GUN | D-ПУШКА |
| ASSIST | помощь, помогать |
| Fire orders: Hold Fire / Return Fire / Fire At Will | Режим огня: Не стрелять / Ответный огонь / Свободный огонь |
| Move orders: Hold Position / Maneuver / Roam | Режим движения: На месте / Манёвр / Свободно |
| On / Off (a unit) | Включено / Выключено (ВКЛ. / ВЫКЛ. on a small button) |
| Activate / Deactivate | Активировать / Деактивировать |
| Resurrect | Воскресить |
| Patrolling / Guarding (builders) | В патруле / На охране |

## 6. Menus and modes

| English | Russian |
|---|---|
| Single Player | Одиночная игра |
| Multiplayer | Сетевая игра |
| Campaign | Кампания |
| Mission | Миссия |
| Briefing | Брифинг |
| Skirmish | Схватка |
| Battle Room, Lounge (3.1c's game setup room) | Лобби |
| host / join | хост, создать игру / присоединиться |
| the Creator (3.1c's word for the host) | хост |
| player | игрок |
| computer player, AI | компьютер (3.1c's "Computer"), ИИ ("AI") |
| watcher, spectator / watch | зритель / наблюдать |
| replay | повтор |
| recorder, recording | запись |
| saved game / save / load | сохранённая игра / сохранить / загрузить |
| Options | Параметры |
| Settings | Настройки |
| Preferences | Настройки (3.1c's own menu) |
| Previous Menu / Back | Назад |
| Main menu / Game menu | Главное меню / Меню игры |
| Exit, Quit | Выйти, Выход |
| Exit to the system | Выход в систему |
| OK / Cancel / Done / Close / Apply | OK / Отмена / Готово / Закрыть / Применить |
| Retry, Try again | Повторить |
| Continue | Продолжить |
| Easy / Medium / Hard | Лёгкий / Средний / Сложный (agreeing with the noun) |
| Help | Справка |
| Narration / No Narration | Озвучка / Без голоса (the briefing's button is narrow) |
| Chat | Чат |
| Cheats | Читы, чит-коды |
| game speed | скорость игры |
| Sound / Music / Volume / Movies | Звук / Музыка / Громкость / Видеоролики |
| Credits | Авторы |
| Intro | Заставка |

## 7. Open Annihilation's interface

| English | Russian |
|---|---|
| Library | Библиотека |
| mod | мод |
| mod profile | профиль мода |
| hacks, standard hacks (engine behaviour a mod switches on) | доработки, стандартные доработки |
| map / map pack | карта / набор карт |
| language pack | языковой пакет |
| expansion | дополнение |
| base game | основная игра |
| registry (a server listing packages) | реестр |
| catalogue | каталог |
| download (verb / noun) | скачать / скачивание; Settings › Downloads: Загрузки |
| install / update / remove / delete | установить / обновить / удалить / удалить |
| version / revision | версия / ревизия |
| roll back | откатить |
| folder / file / archive | папка / файл / архив |
| game files / game folder / game archives | файлы игры / папка игры / архивы игры |
| device | устройство |
| free (space) | свободно (`{size} free` → `Свободно: {size}`) |
| screen / window / full screen | экран / окно / полноэкранный режим |
| zoom, zoom in / out | масштаб, приблизить / отдалить |
| graphics | графика |
| hardware acceleration | аппаратное ускорение |
| vertical sync | вертикальная синхронизация |
| anti-aliasing | сглаживание |
| frame rate | частота кадров |
| resolution | разрешение |
| modern fonts | современные шрифты |
| font / text size | шрифт / размер текста |
| controller / trackpad / stick / gyro / D-pad | контроллер / трекпад / стик / гироскоп / крестовина |
| touch | сенсорное управление |
| haptics | вибрация |
| pointer | указатель |
| Developer Mode | режим разработчика |
| Language / System default | Язык / Как в системе |
| snap (click snap) | привязка |
| the host (of a shared game) | хост |
| shared game / network play | сетевая игра |
| HUD | HUD |
| Unicode | Юникод |
| install ID | ID установки |
| demo | демоверсия |
| the engine | движок |
| film (a recorded game) | запись |
| screenshot | снимок экрана |

## 8. Unit names

Generic names are translated. Proper names that are ordinary English words
are translated as Russian names (Archer → Лучник, Zipper → Молния); personal
names and invented words are transliterated (Jeffy → Джеффи, Podger →
Поджер). Use these exactly, in units.tdf and wherever a unit is named
(briefings, help, messages). A name declines in a sentence as an ordinary
Russian noun (`уничтожьте Молота`), except in a list or after a colon. A
name standing alone is written bare and declines, animate like a soldier
(`захватите Зевса`, `не потеряйте Доминаторов`); a name after its class
noun is quoted and does not decline (`эсминцы «Крестоносец»`, `пушку
«Берта»`, `транспорт «Атлас»`).

Generic: Adv. Aircraft Plant Улучш. авиазавод · Adv. Construction Aircraft
Улучш. строительный самолёт · Adv. Construction Kbot Улучш. строительный
К-бот · Advanced Construction Sub Улучш. строительная подлодка · Adv.
Construction Vehicle Улучш. строительная машина · Adv. Kbot Lab Улучш.
лаборатория К-ботов · Adv. Shipyard Улучш. верфь · Adv. Vehicle Plant Улучш.
завод техники · Advanced Radar Tower Улучшенная радарная вышка · Advanced
Sonar Station Улучшенная сонарная станция · Advanced Torpedo Launcher
Улучшенный торпедный аппарат · Air Repair Pad Ремонтная площадка · Aircraft
Plant Авиазавод · Alien Beacon Инопланетный маяк · Area Mine Площадная мина ·
Cloakable Fusion Reactor Маскируемый термоядерный реактор · Commander
Командир · Construction Aircraft Строительный самолёт · Construction
Hovercraft Строительный ховеркрафт · Construction Kbot / KBot Строительный
К-бот · Construction Seaplane Строительный гидросамолёт · Construction Ship
Строительный корабль · Construction Vehicle Строительная машина · Decoy
Commander Командир-приманка · Dragon's Teeth Надолбы · Energy Storage
Хранилище энергии · Floating Dragon's Teeth Плавучие надолбы · Floating Metal
Maker Плавучий синтезатор металла · Focused Mine Фокусированная мина ·
Fortification Wall Оборонительная стена · Fortitude Missile Defense ПРО
«Стойкость» · Fusion Power Plant Термоядерная электростанция · Fusion Reactor
Термоядерный реактор · Gaat Gun Гаат-пушка · Galactic Gate Галактические
врата · Geothermal Powerplant Геотермальная станция · HE Area Mine Фугасная
площадная мина · Hovercraft Platform Платформа ховеркрафтов · Hydration Plant
Станция гидратации · Implosion Device Имплозивное устройство · Kbot Lab
Лаборатория К-ботов · Krogoth Gantry Ангар Крогота · Light Laser Tower Лёгкая
лазерная башня · L.L.T. Л.Л.Б. · Metal Extractor Экстрактор металла · Metal
Maker Синтезатор металла · Metal Storage Хранилище металла · Missile Frigate
Ракетный фрегат · Mobile Artillery Мобильная артиллерия · Moho Metal Maker
Мохо-синтезатор металла · Moho Mine Мохо-шахта · Nuclear Mine Ядерная мина ·
Precision Mine Высокоточная мина · Radar Tower Радарная вышка · Resurrection
Kbot К-бот воскрешения · Seaplane Platform Платформа гидросамолётов ·
Shipyard Верфь · Solar Collector Солнечный коллектор · Sonar Station Сонарная
станция · Targeting Facility Центр наведения · Tidal Generator Приливный
генератор · Torpedo Launcher Торпедный аппарат · Underwater Energy Storage
Подводное хранилище энергии · Underwater Fusion Plant Подводная термоядерная
станция · Underwater Metal Extractor Подводный экстрактор металла ·
Underwater Metal Storage Подводное хранилище металла · Vehicle Plant Завод
техники · Wind Generator Ветрогенератор · Defender - NS Защитник - МС ·
M-104, M-209, M-303, M-420, M-515, M-610 as written · FARK FARK · A.K. А.К.

Proper, translated (ordinary words): Albatross Альбатрос · Ambusher Засада ·
Anaconda Анаконда · Annihilator Аннигилятор · Archer Лучник · Atlas Атлас ·
Avenger Мститель · Bear Медведь · Big Bertha Большая Берта · Brawler Задира ·
Bulldog Бульдог · Buzzsaw Циркулярка · Cobra Кобра · Colossus Колосс ·
Conqueror Завоеватель · Copperhead Медянка · Crasher Крушитель · Crock
Крокодил · Crusader Крестоносец · Defender Защитник · Deleter Ликвидатор ·
Diplomat Дипломат · Dominator Доминатор · Doomsday Machine Машина Судного дня
· Eagle Орёл · Enforcer Силовик · Envoy Посланник · Eraser Ластик · Escort
Эскорт · Executioner Палач · Fibber Враль · Fink Стукач · Flakker Зенитчик ·
Flash Вспышка · Flea Блоха · Freaker Псих · Freedom Fighter Борец за свободу
· Gimp Хромой · Goliath Голиаф · Guardian Страж · Hammer Молот · Hawk Ястреб
· Hedgehog Ёж · Hive Улей · Hulk Махина · Hunter Охотник · Hurricane Ураган ·
Immolator Испепелитель · Infiltrator Лазутчик · Informer Информатор ·
Instigator Подстрекатель · Intimidator Устрашитель · Invader Захватчик ·
Jammer Глушилка · Lancet Ланцет · Leveler Каток · Leviathan Левиафан · Lurker
Скрытень · Maverick Сорвиголова · Millenium Тысячелетие · Neutron Нейтрон ·
Panther Пантера · Parasite Паразит · Peeper Глазок · Peewee Малыш · Pelican
Пеликан · Penetrator Пробойник · Phalanx Фаланга · Phantom Фантом · Phoenix
Феникс · Piranha Пиранья · Protector Хранитель · Pulverizer Дробилка ·
Punisher Каратель · Pyro Поджигатель · Raider Рейдер · Ranger Рейнджер ·
Rapier Рапира · Reaper Жнец · Retaliator Возмездие · Roach Таракан · Samson
Самсон · Scarab Скарабей · Scorpion Скорпион · Scrubber Чистильщик · Sea
Serpent Морской змей · Seahawk Морской ястреб · Searcher Искатель · Seer
Провидец · Sentinel Часовой · Shadow Тень · Shark Акула · Shooter Стрелок ·
Shredder Шредер · Silencer Усмиритель · Skeeter Комар · Skimmer Глиссер ·
Slasher Рубака · Slinger Пращник · Snake Змея · Snapper Кусака · Spectre
Призрак · Spider Паук · Spoiler Вредитель · Stinger Жало · Stingray Скат ·
Storm Шторм · Stumpy Коротышка · Stunner Шокер · Sumo Сумо · Swatter
Мухобойка · The Can Жестянка · Thud Бух · Thunder Гром · Thunderbolt
Громовержец · Tiny Кроха · Titan Титан · Toaster Тостер · Tornado Торнадо ·
Triton Тритон · Truck Грузовик · Turtle Черепаха · Typhoon Тайфун · Valkyrie
Валькирия · Vamp Вампир · Viper Гадюка · Voodoo Вуду · Voyeur Соглядатай ·
Vulcan Вулкан · Vulture Стервятник · Warlord Полководец · Warrior Воин ·
Weasel Ласка · Wombat Вомбат · Zeus Зевс · Zipper Молния · Krogoth Крогот.

Proper, transliterated (personal names and invented words): Fido Фидо ·
Jeffy Джеффи · Jethro Джетро · Luger Люгер · Marky Марки · Merl Мерл · Morty
Морти · Nixer Никсер · Podger Поджер · Rocko Роко.

Unit classes in descriptions: Bomber Бомбардировщик · Fighter Истребитель ·
Stealth Fighter Истребитель-невидимка · Strategic Bomber Стратегический
бомбардировщик · Gunship Штурмовик · Scout / Air Scout Разведчик /
Воздушный разведчик · Radar Plane Самолёт-радар · Transport / Air Transport
Транспорт / Воздушный транспорт · Battleship Линкор · Cruiser Крейсер ·
Destroyer Эсминец · Submarine Подлодка · Battle Sub Боевая подлодка ·
Submarine Killer Охотник за подлодками · (Light) Carrier (Лёгкий) авианосец ·
Light / Medium / Heavy Tank Лёгкий / Средний / Тяжёлый танк · Assault Tank
Штурмовой танк · Amphibious Tank Танк-амфибия · Infantry Kbot Пехотный К-бот
· Assault Kbot Штурмовой К-бот · Artillery Kbot Артиллерийский К-бот ·
Missile Tower Ракетная башня · Plasma Battery Плазменная батарея · Plasma
Cannon Плазменная пушка · Energy Weapon Энергетическое оружие · Mine Layer
Vehicle Минный заградитель · Radar Jammer Глушитель радаров · Mobile Radar
Мобильный радар · Produces Aircraft / Kbots / Vehicles / Ships Производит
самолёты / К-ботов / технику / корабли · Produces Energy Производит энергию ·
Produces Metal Производит металл · Increases Energy Storage Увеличивает запас
энергии · Increases Metal Storage Увеличивает запас металла · Indigenous
Lifeform Местная форма жизни · Crawling Bomb Ползучая бомба.

## 9. Width

Russian runs longer than English, about as long as the Ukrainian. The
engine's text-fit check at 640x480 is the hard gate for Open Annihilation's
own screens. Captions on 3.1c's fixed-size buttons (its menus' buttons,
tabs, short labels) must be no longer than the Ukrainian pack's caption of
the same button; where the Ukrainian shortened or abbreviated, shorten the
Russian the same way, abbreviating with a full stop (`Улучш.`, `Макс.`,
`Тех.`, `Стр.`). Prefer the shortest natural wording for a button: `Начать`
over `Начать игру` when the screen already says "game", `Назад` for
"Previous Menu". Sentences in dialogs and hints may be as long as they need
to be.

## 10. Keys

One word for each idea, in the key editor, the overlay, Settings › Controls,
Settings › Accessibility, Library › Keys and the install question. Sentence
case in a label (`Раскладка клавиш`), as the rest of this file.

| English | Russian |
|---|---|
| key layout | раскладка клавиш |
| key editor | редактор клавиш |
| action (a binding; also where English still says "command" for one) | действие |
| changes of your own | свои изменения |
| clash | конфликт |
| latch / latched | закрепить / закреплено |
| latchable (the filter) | Закрепить |
| unbound (the filter) | Пусто |
| letter (of a key) | буква |
| place (of a key) | позиция |
| hold to confirm | Держать, подтверждая |

Named keys stay Latin where the keyboard prints them: Shift, Ctrl, Alt, Esc,
Escape, Enter, Tab, Space, Backspace, Delete, Insert, Home, End, Page Up,
Page Down, F1–F12, Win. In a sentence, Space is `пробел`. Arrows are
`Стрелка вверх`, `Стрелка вниз`, `Стрелка влево`, `Стрелка вправо`. Numpad
is `Цифровой блок` (`Numpad add` → `Цифровой блок +`). Mouse buttons:
`Левая кнопка`, `Правая кнопка`, `Средняя кнопка`. Wheel: `Колесо вверх`,
`Колесо вниз`. The order-wheel chips abbreviate the held button, `Сред.`
and `Прав.`. Settings › Accessibility is `Доступность` (heading
`ДОСТУПНОСТЬ`).

## 11. Replays, photo mode and accessibility

One word for each idea in the Library's Replays section, the playback bar,
photo mode and Settings › Accessibility.

| English | Russian |
|---|---|
| replay (a recorded game), the Replays section | повтор, `Повторы` (`ПОВТОРЫ` in Settings) |
| recording (what a replay holds) | запись |
| Watch (a replay), Watch again, Watch from {time} | Смотреть, Смотреть снова, Смотреть с {time} (3.1c's watcher stays `наблюдать`, `зритель`) |
| Keep, Kept, Imported, Exported | Оставить, Оставлено, Импорт, экспорт |
| trash | корзина |
| tick (one simulation step) | такт |
| photo, photo mode, take photo | фото, режим фото, сделать фото |
| poster, guides, safe area, thirds | постер, направляющие, безопасная зона, трети |
| shutter (the moment between two ticks) | затвор |
| Run / Slow / Freeze / Hold picture | Пуск / Медленно / Заморозка / Удержать кадр |
| Frozen / Held / Live | Заморожено / Удержано / В эфире |
| Vignette, Grain, Haze, Blur, Depth of field | Виньетка, Зерно, Дымка, Размытие, Глубина резкости |
| Share (a replay), Public, Unlisted | Поделиться, Публичный, По ссылке |
| Sign in / Sign out, handle, password | Войти / Выйти, ник, пароль |
| screen reader | чтение с экрана (в предложении `средство чтения с экрана`) |
| Colour vision, Shape cues | Цветовое зрение, Метки формы |
| focus ring | рамка фокуса |

A screen reader's role words are lower case: `кнопка`, `флажок`,
`радиокнопка`, `переключатель` (a switch), `ползунок`, `вкладка`, `список`,
`текстовое поле`, `поле поиска`, `окно`. Spoken lines about a player keep the
word `Игрок` in front of the slot, so the verb has a gender
(`Игрок {name} готов`, `Игрок {name} присоединился`). A line's date is
`Вт, 3 ноя` (`Пн Вт Ср Чт Пт Сб Вс`, `янв фев мар апр мая июн июл авг сен окт
ноя дек`).

## 0.9.3

- Enhanced Mode: Улучшенный режим. The switch's revision is Ревизия {n}.
- match rules, beside a мод: правила боя.
- Lighter far units: Лёгкие дальние юниты. Simpler bodies far away. Off:
  Дальние юниты остаются в полном виде.
- Unit size: Размер юнита.
- Performance graph: График производительности.
- Play Any Game, the Single Player screen that starts any mission of a
  campaign: выбор любой миссии, after 3.1c's Select Any Mission (Выбрать
  любую миссию). The menu is «Одиночная игра». DRDEATH stays as written.
- A replay's free slot for the watcher: свободное место для просмотра.

## 0.9.4

- Renderer: Рендерер. Its four choices, masculine as «Базовый» and
  «Полный» were, in «» in a sentence: «Программный», «Аппаратный 2D»,
  «Старый 3D» (the turned view as 0.9.3 drew it) and «Полный 3D». The
  Renderer strip's segments hold about nine letters, so it reads Программ.,
  Аппар. 2D, Старый 3D, Полный 3D. "a 3D renderer": 3D-рендерер. "In 3D":
  В 3D.
- Graphics card: Видеокарта. Its choices: Авто, Энергосбережение,
  Высокая производительность, as Windows names them.
- 3D camera, the switch that was Allow full 3D mode: 3D-камера.
- The Graphics page's headings: ГРАФИЧЕСКИЙ РЕЖИМ, ЭКРАН, КАМЕРА, ЮНИТЫ,
  ЭФФЕКТЫ, ВОДА.
- Brain Lab: Лаборатория мозгов, from the pack's мозг and лаборатория.
  Library › Brains › Open in Brain Lab: В Лабораторию мозгов, beside
  Использовать по умолчанию.
- A seat there is место, a team команда (`Команда {number}`, `Без
  команды`). A count of players or positions takes the colon
  (`стартовых позиций: {players}`), or follows до (`до {players} игроков`).

## 0.9.5

- Cursor size: Размер указателя. The mouse cursor is the pack's word for
  Pointer: указатель мыши. 100% stays as the row's choices show it.
- The window drawn on another graphics card: видеокарта, as on the
  Graphics card row.

## Brain Lab's panels and editor

- A tick is такт, as in replays (`Такт {tick}`, `до такта {tick}`, `на
  такте {tick}`). The clock line's states: Пауза, Игра до такта {tick},
  Повтор до такта {tick} (replayed from tick 0), Обычная скорость, Скорость
  {speed}. Run to tick: Играть до такта, its button Пуск. Ignore pauses: Без
  пауз.
- Reloading a brain's code is перезагрузка (Перезагрузить мозг,
  Перезагружено на такте {tick}, Изменено перезагрузкой на такте {tick}); a
  weapon's reload is Перезарядка.
- The seat bar is панель мест; its new columns are Армия, Отказы, Инстр.
  (instructions; the timeline's graph too), Резерв (the instruction bank,
  not resource storage) and Пам. Lua, short so that the existing columns
  keep more of their headings at 640x480. The console's filters: Вывод,
  Вызовы, Приказы, Отказы, Разделы (brain.section), Случайные числа,
  Остановки (a brain stopped), Отладка, Все места. The timeline is Шкала
  времени.
- A panel's buttons: Свернуть, Развернуть; its grips: Перетащите, чтобы
  переместить / изменить размер.
- The unit inspector's title is Юнит. Its rows and parts: Владелец,
  Здоровье, Построено, Позиция, Режим (the stances), Флаги, Очередь
  приказов, Вторая очередь, Путь, Перезарядка, Цель, Боезапас, Отданные
  приказы, Потоки скрипта, Детали. A thread Выполняется, Спит до такта
  {tick} or Ждёт поворота / движения {piece}.
- The flags are short lower-case words, a short adjective or participle
  where one exists, masculine for the unit: жив, гибнет, сооружение,
  вооружён, авиабаза, не выделяется, радарная отметка, заглушён, маскировка
  вкл., маскировка заблокирована, активен, замаскирован, поза стройки,
  занят, площадка открыта, освобождает площадку, перевозится. A piece is
  скрыта.
- The editor is Редактор. Fold and unfold a block of Lua: Свернуть блок,
  Развернуть блок, Развернуть всё; the caret is курсор.
- A pause a brain asks for: Пауза на такте {tick} по вызову
  brain.debug.pause. brain.debug.pause, Lua, Esc and UTF-8 stay as written.
- Workbench stays as written, the folder's name: копия мозга {brain} в
  Workbench.
- A file the editor cannot use puts the file's slot first with an
  impersonal verb (`{file} не удаётся прочитать`) or a dash (`{file} — не
  папка`). A reason after a colon is lower case.
- The keys' names: Пауза в Лаборатории мозгов, Шаг на один такт (Шаг на
  такт is photo mode's), Панели Лаборатории мозгов, Вид следующего /
  предыдущего места, Вся карта в Лаборатории мозгов, Рисунки в Лаборатории
  мозгов, Редактор Лаборатории мозгов. A count takes the colon (`Стартовых
  позиций: {count}`, `Ещё пауз: {count}`).

## Kingdoms

The rules for every pack are in [kingdoms.md](kingdoms.md); these are the
Russian words. The voice is fantasy war: plain imperatives in the briefings
(Уничтожьте, Берегите, Сохраните жизнь), a little solemn in the maps'
stories, ё always written.

- **Sides:** Арамон, Тарос, Веруна, Жон, Креон; Дариен. Adjectives
  арамонский, таросский, верунский, жонский, креонский; people арамонцы,
  таросцы, верунцы, жонцы, креонцы. All five sides decline.
- **People:** Элсин, Киренна, Тирша, Локкен, Мудрец; Джорет, Эмен, Айла,
  лорд Буриаш, лорд Дернхест, барон Леймар, Дума Го, Солан Рикс decline;
  Мирази Хекет and Хелигрин do not. Хелигрин's gender is not known: write no
  form that shows it.
- **Gods:** Ану (does not decline), Белиал, Лир, Таммуз, Гаракай.
- **Places:** Абиад, Лотол, Шекелеш, Закум, Элам, Нармер, М'хари, Каора,
  Кувера, Калуэн, Переам, Лендра, Сердце Теша, Пальцы Уллина. Кандраны,
  кандранский.
- **Mana:** мана; Lodestone камень маны, Divine Lodestone Священный камень,
  Sacred Stone камень святилища, sacred site священное место.
- **Making:** сотворить, сотворение for units and buildings by magic;
  призвать for soldiers; построить where hands build. Intangible Mass
  Бесплотная масса.
- **Monarch** монарх. **Crusades** Крестовые походы, Darien Crusades
  Крестовые походы Дариена. The Iron Plague «Железная чума».
- **The Boneyards** stays; House дом, House Creed кредо дома, War Room
  Военный зал, Gathering собрание, Order of Honor Орден Чести, Council of
  Terror Совет Ужаса, Territory территория, page вызов. Novice, Seasoned,
  Expert: Новичок, Бывалый, Знаток.
- **Buildings:** Keep Замок, Stronghold Твердыня, Citadel Цитадель, Bastion
  Бастион, Barracks Казармы, Cabal Капище, Abyss Бездна, Enclave Анклав, Sea
  Fort Морской форт, Watch Tower Дозорная башня, Guard Tower Сторожевая
  башня, Floating Tower Плавучая башня.
- **Mages and priests:** Маг-лучник, Маг-строитель, Маг огня, Маг разума,
  Башня магов; Послушник, Жрец, Жрица, Тёмный жрец, Темнейший жрец.
- **Beasts and their masters:** Зверовод (Handler), Укротитель (Tamer),
  Владыка зверей (Lord), Наездник (Rider); Рух, Дрейк, Огонёк (Wisp),
  Паук-засадник, Волк-призрак.
- **Unit names** have the first letter alone in capitals and are drawn whole.
  Engines before the commit 0e305f28ee keep 31 bytes, fifteen letters and a
  space: Воз с бутылью is short for that reason, and the briefings call it
  воз too.
- **What a unit leaves:** труп of a person or a demon, туша of a beast, each
  with the genitive; Окаменевший and Замёрзший agree with the unit's gender
  (Окаменевшая гарпия).
- **A map's size** is `6 x 6, игроков: 2-4, 32 МБ`, in the Crusades followed by
  `, карта Крестовых походов Дариена.` and the story.
- **Results:** Kills Убито (Total Annihilation's is Уничтожено: its units are
  machines), Losses Потери. A seat's Empty is Пусто, Blocked Закрыто.
- **Short captions**, where the box is narrow: `OK` for Go, Ком. for Team
  over the players' tables (as Ком. 1), Стор. for Side in the battle room,
  Раб. стол for the Desktop screen size, Походы Дариена for Darien Crusades standing
  alone, Имя дома, По желанию (Optional), Справка: дома, Изменить данные (Edit
  Registration). In a sentence the words stay Крестовые походы Дариена,
  название дома, регистрация. "Map:" is Карта:, "Map Type:" is Тип: (Суша,
  Побережье).
- **Tips of the Crusades' map** are lines of one box: no line longer than 35
  letters, or it alone is drawn smaller.
- **S, M, L** stay Latin: the map browser's sizes are also the letters of three
  groups in the key editor, where one letter fits.

- **The list of keys** (Ctrl+/ in a battle) has room for some 13 letters
  beside a key held with Ctrl, 8 beside three keys, and leaves the rest out.
  So its actions are short: Все лодки, Все на экране, Мой монарх, Задать
  группу 1, + группа 1 (Add group), Закладка 1, К закладке 1, Самоуничтож.,
  Принуд. атака, Полный экран, Своб. камера. In a sentence the words stay
  самоуничтожение, принудительная атака, полноэкранный режим.

### The War Room and network games

- A player's name follows игрок: Игрок {player} сейчас в чате. A count takes
  the colon: Боёв: {count}.
- **Whisper** шёпот, шепнуть; whisper lock (whispers go to one player alone)
  шептать только ему. **Mute, muzzle** заглушить. **Page** вызвать. Locator
  поиск.
- **Frequency** and **room**, which the English kept from Total Annihilation's
  chat, are both собрание; **planet** is область. A gathering is созвано, not
  создано.
- **Affiliation, allegiance** (Honor or Terror) лагерь. Сторона is Арамон and
  the others. Crusader крестоносец.
- **House:** leader глава, champion защитник, pledge fealty принести присягу,
  boot изгнать, reject отклонить, crest герб. Rank ранг.
- **Types of battle:** For Fun Для забавы, Duel Дуэль, Winner Takes All
  Победитель получает всё, Clash of Nations Битва народов, Deathmatch Дезматч.
- **Territory:** contested спорная, momentum перевес. One battle is бой; the
  Battles panel stays Битвы.
- The commander of a network message is монарх.

## Two games

- Both games in one window: Перейти в {game} (switch to), Сменить игру (switch
  games). Kingdoms alone is feminine, as Total Annihilation is: установленная
  Kingdoms. The Iron Plague as a part of the installation is Железная чума,
  as a product beside Kingdoms The Iron Plague.
- **Graphics pack** графический набор, after набор карт. **Shader** шейдер.
- «Старый 3D» is gone: «Полный 3D» draws what it drew.
- **Hardware cursor** аппаратный указатель; Kingdoms' own caption is Аппарат.
  курсор. **Left-click orders** Приказы левой кнопкой, after Kingdoms' Приказы
  правой кнопкой.
- **Restore defaults** По умолчанию, as RESTORE DEFAULTS is ПО УМОЛЧАНИЮ; the
  key editor's Restore Defaults is Сбросить.
- The check that a person is there: Проверка, что вы не робот.

## 0.9.15

- Kingdoms' orders:
  - Heal: Лечение
  - Clear away: Расчистка
  - Gate: Ворота
  - First weapon: 1-е оружие
  - Second weapon: 2-е оружие
- Kingdoms' screens:
  - Scorecard: Табло счёта
  - Briefing: Брифинг
  - Unit card: Карточка юнита
  - Full map: Вся карта
  - Diplomacy: Дипломатия
- Groups in formation:
  - Assign formation 1: Строй 1
- Brain Lab's words on a unit:
  - monarch: монарх
  - god: бог
  - dragon: дракон
  - Armour: Броня
  - Veteran level: Уровень ветерана
  - Mind-controlled: Разум подчинён
  - paralysed: парализован
  - turned to stone: обращён в камень
  - frozen: заморожен
- Rules of a mod:
  - Pathfinding: Поиск пути
  - Transports: Транспорты
  - Unit Scripts: Скрипты юнитов
  - Reload Bars: Полосы перезарядки
  - TADR Pathing: Поиск пути TADR
- TADR is a name and stays. The number of a formation ends its name after a
  space, so the list of keys can leave it out.
