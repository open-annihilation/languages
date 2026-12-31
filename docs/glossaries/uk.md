# Ukrainian (uk) glossary: Keys

The rest of the voice is the pack's own: infinitives on buttons and on
confirmation questions, ти in an instruction (`натисни`, `утримуй`), «quotes»,
and the apostrophe ʼ (U+02BC). This section is the one term for each key idea.

| English | Ukrainian |
|---|---|
| key layout | розкладка клавіш |
| key editor | редактор клавіш |
| action (a binding; also where English still says "command" for one) | дія |
| changes of your own | власні зміни |
| clash | конфлікт |
| latch / latched | закріпити / закріплено |
| latchable (the filter) | Закріпити |
| unbound (the filter) | Порожньо |
| letter (of a key) | літера |
| place (of a key) | позиція |
| hold to confirm | Утримувати для підтвердження |

Named keys stay Latin where the keyboard prints them: Shift, Ctrl, Alt, Esc,
Escape, Enter, Tab, Space, Backspace, Delete, Insert, Home, End, Page Up,
Page Down, F1–F12, Win. In a sentence, Space is `пробіл`. Arrows are
`Стрілка вгору`, `Стрілка вниз`, `Стрілка вліво`, `Стрілка вправо`. Numpad
is `Цифровий блок`. Mouse buttons: `Ліва кнопка`, `Права кнопка`,
`Середня кнопка`. Wheel: `Коліщатко вгору`, `Коліщатко вниз`.

## 0.9.3

- Enhanced Mode: Покращений режим. The switch's revision is Ревізія {n}.
- match rules, beside a мод: правила бою.
- Lighter far units: Легші далекі підрозділи. Simpler bodies far away.
  Off: Далекі підрозділи лишаються в повному вигляді.
- Unit size: Розмір підрозділу.
- Performance graph: Графік швидкодії.
- Play Any Game, the Single Player screen that starts any mission of a
  campaign: вибір будь-якої місії, after 3.1c's Select Any Mission (Обрати
  будь-яку місію). The menu is «Одиночна гра». DRDEATH stays as written.
- A replay's free slot for the watcher: вільне місце для перегляду.

## 0.9.4

- Renderer: Рендерер. Its four choices, masculine as «Базовий» and
  «Повний» were, in «» in a sentence: «Програмний», «Апаратний 2D»,
  «Старий 3D» (the turned view as 0.9.3 drew it) and «Повний 3D». The
  Renderer strip's segments hold about nine letters, so it reads Програмн.,
  Апарат. 2D, Старий 3D, Повний 3D. "a 3D renderer": 3D-рендерер. "In 3D":
  У 3D.
- Graphics card: Відеокарта. Its choices: Авто, Енергозбереження, Висока
  продуктивність.
- 3D camera, the switch that was Allow full 3D mode: 3D-камера.
- The Graphics page's headings: ГРАФІЧНИЙ РЕЖИМ, ЕКРАН, КАМЕРА,
  ПІДРОЗДІЛИ, ЕФЕКТИ, ВОДА.
- Brain Lab: Лабораторія мозків, from the pack's мозок and лабораторія.
  Library › Brains › Open in Brain Lab: До Лабораторії мозків, beside
  Перевірити з цим модом.
- A seat there is місце, a team команда (`Команда {number}`, `Без
  команди`).

## 0.9.5

- Cursor size: Розмір вказівника. The mouse cursor is the pack's word for
  Pointer: вказівник миші. 100% stays as the row's choices show it.
- The window drawn on another graphics card: відеокарта, as on the
  Graphics card row.

## Brain Lab's panels and editor

- A tick is такт, as in replays (`Такт {tick}`, `до такту {tick}`, `на
  такті {tick}`). The clock line's states: Пауза, Гра до такту {tick},
  Повтор до такту {tick} (replayed from tick 0), Звичайна швидкість,
  Швидкість {speed}. Run to tick: Грати до такту, its button Пуск. Ignore
  pauses: Без пауз.
- Reloading a brain's code is перезавантаження (Перезавантажити мозок,
  Перезавантажено на такті {tick}, Змінено перезавантаженням на такті
  {tick}); a weapon's reload is Перезарядка.
- The seat bar is панель місць; its new columns are Армія, Відмови, Інстр.
  (instructions; the timeline's graph too), Резерв (the instruction bank,
  not resource storage) and Пам. Lua, short so that the existing columns
  keep more of their headings at 640x480. The console's filters: Вивід,
  Виклики, Накази, Відмови, Розділи (brain.section), Випадкові числа,
  Зупинки (a brain stopped), Налагодження, Усі місця. The timeline is
  Шкала часу.
- A panel's buttons: Згорнути, Розгорнути; its grips: Перетягуй, щоб
  перемістити / змінити розмір.
- The unit inspector's title is Підрозділ, as the seat bar's Підрозділи.
  Its rows and parts: Власник, Здоровʼя, Збудовано, Позиція, Режим (the
  stances), Прапорці, Черга наказів, Друга черга, Шлях, Перезарядка, Ціль,
  Боєзапас, Віддані накази, Потоки скрипту, Деталі. A thread Виконується,
  Спить до такту {tick} or Чекає повороту / руху {piece}. The keys'
  descriptions keep юніти, as the other key descriptions do.
- The flags are short lower-case words, masculine for the unit: живий,
  гине, споруда, озброєний, авіабаза, не виділяється, радарна позначка,
  заглушений, маскування увімк., маскування заблоковано, активний,
  замаскований, поза будування, зайнятий, майданчик відкрито, звільняє
  майданчик, перевозиться. A piece is прихована.
- The editor is Редактор. Fold and unfold a block of Lua: Згорнути блок,
  Розгорнути блок, Розгорнути все; the caret is курсор.
- A pause a brain asks for: Пауза на такті {tick} за викликом
  brain.debug.pause. brain.debug.pause, Lua, Esc and UTF-8 stay as written.
- Workbench stays as written, the folder's name: копія мозку {brain} у
  Workbench.
- A file the editor cannot use puts the file's slot first with an
  impersonal verb (`{file} не вдається прочитати`) or a dash (`{file} — не
  папка`). A reason after a colon is lower case.
- The keys' names: Пауза в Лабораторії мозків, Крок на один такт (Крок на
  такт is photo mode's), Панелі Лабораторії мозків, Вигляд наступного /
  попереднього місця, Уся мапа в Лабораторії мозків, Малюнки в Лабораторії
  мозків, Редактор Лабораторії мозків. A count takes the colon (`Стартових
  позицій: {count}`, `Ще пауз: {count}`).

## Kingdoms

The rules for every pack are in [kingdoms.md](kingdoms.md); these are the
Ukrainian words. The voice is fantasy war: ви and plain imperatives in the
briefings (Знищіть, Бережіть, Збережіть життя), a storyteller's voice in the
maps' descriptions. An order to a unit is «Нехай жриця збудує», not an
instrumental (`збудуйте жрицею`).

- **Spelling of names:** by the Ukrainian rules, not from the Russian: h is г
  (Дернгест, Гекет, Гелігрін, Мʼгарі), i after a consonant is і (Елсін,
  Кіренна), the apostrophe is ʼ (U+02BC). A land's genitive ends in -у
  (Арамону, Таросу, Жону, Креону, Дарієну), a town's in -а (Елама, Нармера,
  Калуена, Шекелеша).
- **Sides:** Арамон, Тарос, Веруна, Жон, Креон; Дарієн. Adjectives
  арамонський, тароський, верунський, жонський, креонський; people арамонці,
  таросці, верунці, жонці, креонці.
- **People:** Елсін, Кіренна, Тірша, Локкен, Мудрець; Джорет, Емен, Айла,
  лорд Буріаш, лорд Дернгест, барон Леймар, Дума Го, Солан Рікс decline;
  Міразі Гекет and Гелігрін do not. Гелігрін's gender is not known: write no
  form that shows it.
- **Gods:** Ану (does not decline), Беліал, Лір, Таммуз, Гаракай.
- **Places:** Абіад, Лотол, Шекелеш, Закум, Елам, Нармер, Мʼгарі, Каора,
  Кувера, Калуен, Переам, Лендра, Серце Теша, Пальці Улліна. Кандрани,
  кандранський.
- **Mana:** мана; Lodestone камінь мани, Divine Lodestone Священний камінь,
  Sacred Stone камінь святилища, sacred site священне місце, mana site
  джерело мани.
- **Making:** сотворити, сотворіння for units and buildings by magic;
  прикликати for soldiers; збудувати, звести where hands build. Intangible
  Mass Безтілесна маса. Unit is підрозділ, Підр. in a narrow column.
- **Cloak** is маскування, as in Total Annihilation.
- **Monarch** монарх. **Crusades** Хрестові походи, Darien Crusades Хрестові
  походи Дарієну. The Iron Plague «Залізна чума», The Book of Darien Книга
  Дарієну.
- **The Boneyards** stays; House дім (a building is будинок), House Creed
  кредо дому, War Room Військова зала, Gathering зібрання, Order of Honor
  Орден Честі, Council of Terror Рада Жаху, Territory територія, page виклик.
  Novice, Seasoned, Expert: Новачок, Бувалий, Знавець. The creator is хост,
  the battle room кімната бою.
- **Buildings:** Keep Фортеця, Stronghold Твердиня, Citadel Цитадель, Bastion
  Бастіон, Castle Замок, Sea Fort Морський форт, Barracks Казарми, Cabal
  Капище, Abyss Безодня, Enclave Анклав, Watch Tower Дозорна вежа, Guard Tower
  Сторожова вежа, Floating Tower Плавуча вежа, Navy Yard and shipyard
  корабельня, outpost застава. A wall is мур.
- **Mages and priests:** Маг-лучник, Маг-будівник, Маг вогню, Маг розуму,
  Вежа магів; Послушник, Жрець, Жриця, Темний жрець, Жрець пітьми (Darkest
  Priest).
- **Beasts and their masters:** Доглядач звірів (Handler), Приборкувач
  (Tamer), Володар звірів (Lord), Звіриний вершник (Rider); Птах Рух (рух
  alone is movement), Дрейк, Вогник (Wisp), Павук-засідник, Вовк-привид.
- **Unit names** have the first letter alone in capitals and are drawn whole,
  however long they are. Віз із бутлем, Вантажне судно, Бойовий корабель (Man
  of War) and Камʼяний гігант are short by choice, and the briefings use the
  same words. Joreth of Heldain is Джорет із Гелдейна.
- **What a unit leaves:** труп of a person or a demon, туша of a beast, each
  with the genitive; Скамʼянілий and Замерзлий agree with the unit's gender
  (Скамʼяніла гарпія; папуга and кажан are masculine).
- **A map's size** is `6 x 6, гравців: 2-4, 32 МБ`, in the Crusades followed
  by `, мапа Хрестових походів Дарієну.` and the story.
- **Results:** Kills Убито (Total Annihilation's is Знищено: its units are
  machines), Losses Втрати. A seat's Empty is Порожньо, Blocked Закрито; the
  doors are Відчинено and Зачинено.
- **Chapter** is Розділ, divided Р and ОЗДІЛ.
- **Narrow captions:** Ready is OK, Side Стор. (сторона in a sentence),
  Optional За бажанням, Help on Houses Довідка: доми. The title Darien
  Crusades is Хрестові походи alone; a sentence has the full name.
- **The War Room:** ви, as in the briefings. A frequency and a chat room are
  зібрання, a planet or an area is край. Whisper шепіт (шепнути), Whisper Lock
  закріпити шепіт, Mute заглушити, Boot вигнати, crest герб, rank ранг,
  affiliation сторона, ladder рейтинг. A house's leader is глава, its champion
  чемпіон, Pledge Fealty Скласти присягу. Contested is спірна (територія),
  Land Суходіл, Coastal Узбережжя. A user is гравець, at the login console
  імʼя користувача.
- **MESG_BOX_NO** is the key N, not a word to translate.

### Narrow places

- **The list of keys** (Ctrl+/ in a battle) has room for some 13 letters
  beside a key held with Ctrl and 8 beside three keys. So its actions are
  short: Усі на екрані, Усі маги, Мій монарх, Задати групу 1, + група 1 (Add
  group), Закладка 1, До закладки 1, Стежити: попер., Зсув ліворуч.
- **Team** over the players' list is Ком.; the size Desktop is Роб. стіл.
- The sizes S, M and L stay Latin.

## The words of 0.9.14

These serve both games and keep the interface's ти. The words of a house of
the Boneyards are Kingdoms' alone and keep ви, the same in `text.tdf` and
`interface.tdf`.

- Graphics pack: набір графіки, beside набір мап. Shader: шейдер.
- The developer (of the game): розробник, by the developer: від розробника.
- Set up a game: налаштувати, Locate…: Вказати…, a copy: копія, demo:
  демоверсія, disk image: образ диска.
- The strengths of an effect end in `100% — звичайно, 200% — найбільше.`
- Special weapon: особлива зброя, its button ОСОБЛИВА. HEAL: ЗЦІЛЕННЯ. The
  latched keys' labels: написи закріплених клавіш. Even (a scaled picture):
  рівне.
- Speech, the language the units speak: Мова озвучення. Unit speech: Репліки
  підрозділів.

## 0.9.15

- Kingdoms' orders:
  - Heal: Зцілення
  - Clear away: Розчистити
  - Gate: Брама
  - First weapon: Перша зброя
  - Second weapon: Друга зброя
- Kingdoms' screens:
  - Scorecard: Табло рахунку
  - Briefing: Брифінг
  - Unit card: Картка підрозділу
  - Full map: Уся мапа
  - Diplomacy: Дипломатія
- Groups in formation:
  - Assign formation 1: Стрій 1
- Brain Lab's words on a unit:
  - monarch: монарх
  - god: бог
  - dragon: дракон
  - Armour: Броня
  - Veteran level: Рівень ветерана
  - Mind-controlled: Розум підкорено
  - paralysed: паралізований
  - turned to stone: скамʼянілий
  - frozen: замерзлий
- Rules of a mod:
  - Pathfinding: Пошук шляху
  - Transports: Транспорти
  - Unit Scripts: Скрипти підрозділів
  - Reload Bars: Смуги перезарядки
  - TADR Pathing: Пошук шляху TADR
- TADR is a name and stays. The number of a formation ends its name after a
  space, so the list of keys can leave it out.
