# Brazilian Portuguese (pt-BR) glossary and style guide for Open Annihilation

One glossary, one voice. Every translator follows this file exactly. When a
term is listed here, use it as written, every time. When a term is not
listed, choose the modern Brazilian Portuguese a Brazilian RTS player would
expect (the Brazilian editions of StarCraft, Age of Empires and Command &
Conquer, and the Brazilian interfaces of today's games and operating
systems are the model), and keep your own choice consistent within your
chunk. The spelling is the 2009 orthographic agreement's, as Brazil writes
it (`ação`, `ideia`, `autodestruição`, `antiaéreo`, `contra-ataque`).

## 1. Voice and grammar

- Statements and hints (a full sentence): the present indicative, neutral
  and plain. "Settings were not saved." → `As configurações não foram
  salvas.` "The processor draws and scales the view." → `O processador
  desenha e dimensiona a imagem.`
- Instructions to the player: the impersonal imperative of Brazilian
  interfaces, the third person singular (`Clique`, `Selecione`, `Escolha`,
  `Tente novamente mais tarde.`). Never `tu` and its forms (`clica`,
  `seleciona`, `teu`). Leave the subject out; write `você` only when a
  sentence cannot do without it. `seu`, `sua` are the player's.
- Confirmation questions: `Deseja` and an infinitive. "Replace the game
  files?" → `Deseja substituir os arquivos do jogo?` A short question that
  is a dialog's title may be a bare infinitive: `Sair do jogo?`
- Labels, buttons, menu items, setting names and headings: noun phrases
  or infinitives, no full stop, in sentence case (only the first word and
  names capitalized). "Open folder" → `Abrir pasta`, "Try again" →
  `Tentar novamente`, "Mouse wheel zoom" → `Zoom com a roda do mouse`.
  Where the English is in capitals, so is the Portuguese (`OPÇÕES`,
  `SAIR`).
- Short status words: the participle or the gerund, agreeing with what it
  describes, masculine singular when nothing says otherwise. "Installed"
  → `Instalado`, "Downloading" → `Baixando`, "Not found" → `Não
  encontrado`, "Failed" → `Falhou`, "Waiting" → `Aguardando`, "Ready" →
  `Pronto`, "Off" / "On" → `Desligado` / `Ligado`.
- Mission briefings and in-fiction messages (HQ talking to the Commander):
  a crisp military register. Orders in the imperative (`Leve suas unidades
  até o Portal e proteja-o.`), statements in the indicative, the
  Commander addressed as `Comandante`, the side's own forces as `nossas
  forças`. No slang, no exclamations the English does not have.
- The briefings' fixed words: `MISSION` → `MISSÃO`, `PRIORITY` →
  `PRIORIDADE`, `PRIORITY CRITICAL` → `PRIORIDADE CRÍTICA`, `INFO FEED` →
  `INFORMAÇÕES`, `INTEL FEED` → `INFORMAÇÕES DA INTELIGÊNCIA`, `END` →
  `FIM`, `WARNING` → `ATENÇÃO`, `Suggestions:` → `Sugestões:`, `Battle
  Tactics:` → `Táticas de batalha:`, `Mission T01: …` → `Missão T01: …`
  with the missions table's name. CORE's own briefings speak as a machine:
  `INTELL-TAP:` → `GRAMPO-INTEL:`, `DO SO NOW.` → `EXECUTE AGORA.`, and
  `Arm vermin` → `a praga ARM`.
- Units' spoken lines and the message log: short and clipped, as a
  soldier speaks on the radio.
- Keep Latin acronyms and key names as written: SHIFT, CTRL, ALT, ESC,
  Esc, TCP, IP, CD, DirectPlay, GPU, fps, KB, MB, GB, F1-F12.
- Punctuation: Portuguese spacing (no space before `: ? !`). Quotes are
  straight `"` and `'`, never “ ” or « », which the game's fonts lack.
  Keep `…`, `·`, `→`, `›`, `✓`, `✕`, `—` only where the English has them.
  Never write `;` (the table format ends a value at `;`): use a comma, a
  full stop or a dash. Never write `//`.
- Characters: the pack is drawn in the modern fonts (3.1c's menu fonts lack
  `ã`, `õ` and the capitals `Ã Õ Ç Â Ê Ô À`), but its own words keep to
  Windows-1252 all the same; only the signs the English itself uses (`✓`,
  `✕`, `→`) go beyond it. The letters the language needs are `á à â ã é ê
  í ó ô õ ú ü ç` and their capitals. Do not use `ª` or `º` (ordinals):
  write the number as a word or recast.

## 2. Placeholders and numbers (hard rules)

- Every placeholder of the English stays, exactly as written: `{name}`,
  `{size}`, `%s`, `%d`, `%i`, `%.1f`, `%%`, `%1$s` and so on. Never
  translate, drop, add or respell one.
- printf conversions (`%s`, `%d`, …) stay in the ORDER of the English,
  since they are filled in that order. Reword the sentence if needed.
  `{name}` slots may move.
- Every number written in digits stays (`1/32`, `2x`, `3.1c`, `16x16`,
  `9 x 21`). Decimal points stay as the English writes them: the engine
  fills its own values in that form.
- Staged captions written with `|` (`Easy|Medium|Hard`) keep exactly the
  same number of stages, each translated in order.
- Gender and number after a slot are unknown. Do not put an article or a
  contracted preposition (`do`, `da`, `no`, `na`, `ao`) straight before a
  slot whose gender is not known: name the thing first (`o mapa {map}`,
  `o pacote {pack}`, `de {name}`), or recast. After a count, write the
  plural (`{count} arquivos`), as the English does.
- `{device}` and `{cloud}` are filled with this pack's `device` and `the
  cloud`, or with the system's own name for them (`iPad`, `iCloud`).
  Translate `device` as `dispositivo` and `the cloud` as `nuvem`, with no
  article, and write the sentences so either fills them: `neste {device}`,
  `em {cloud}`, `via {cloud}` (never `na {cloud}` or `da {cloud}`).
- A tab or line break never goes into a translation.

## 3. Names kept as written

- **ARM** and **CORE**, the two sides: always Latin capitals, whatever the
  English case (Arm, Core, ARM, CORE). Both are masculine, as `o
  exército`: `o ARM`, `o CORE`, `do CORE`, `contra o ARM`. Used as an
  adjective they take no article and do not agree: `unidades CORE`,
  `forças ARM`, `Comandante ARM`, `Campanha CORE`.
- Open Annihilation, OA, Core Prime (the service and registry), Total
  Annihilation, Total Annihilation: The Core Contingency, Total
  Annihilation: Battle Tactics, Cavedog Entertainment, GT Interactive,
  Steam, GOG, Windows, macOS, Linux, DirectX, DirectPlay: as written.
- File names, folder names, extensions, keys, URLs and version strings
  (`3.1c`, `oamod.yaml`, `totala1.hpi`, `.oalang`): as written.

## 4. Fiction: places and names

Invented names stay as written; ordinary words are translated.

| English | Portuguese |
|---|---|
| Core Prime (the CORE home planet, in the fiction) | Core Prime |
| Empyrrean | Empyrrean |
| Galactic Gate / the Gate | Portal Galáctico / o Portal |
| Thalassean | Thalassean |
| Tergiverse IV | Tergiverse IV |
| Barathrum | Barathrum |
| Rougpelt | Rougpelt |
| Aqueous Minor | Aqueous Minor |
| Aegus | Aegus |
| Dump (moon of Core Prime) | Dump |
| Hydross | Hydross |
| Lusch | Lusch |
| Temblor | Temblor |
| Gelidus | Gelidus |
| Krogoth | Krogoth |
| Central Consciousness | Consciência Central |
| Larab Harbor | Porto de Larab |
| Bromid Maze | Labirinto de Bromid |
| Brooban's Isle | Ilha de Brooban |
| Motien Ramp | Rampa de Motien |
| Xantippe's Abyss | Abismo de Xantippe |
| Slolam Pilago | Slolam Pilago |
| Isle Parche | Ilha Parche |
| Vebreen Fleet | Frota Vebreen |
| the Arm/Core war | a guerra entre ARM e CORE |
| patterning (CORE's transfer of minds into machines) | transferência de padrão |
| Com Pattern (a mission's name) | Padrão Com |
| nanolathe, nanolathing | nanotorno, nanotorneamento |
| homeworld | planeta natal |
| Crustal 8 (Barathrum's plates) | Crosta 8 |
| the Serpent, the Scorpion (indigenous life-forms, units Sea Serpent and Scorpion) | o Serpent, o Scorpion (plural Serpents, Scorpions), kept as unit names |
| the beacon (Alien Beacon) / the implosion device | o sinalizador / o dispositivo de implosão |
| the contingent Core Commander | o Comandante CORE da contingência |

## 5. Game terms

| English | Portuguese |
|---|---|
| Commander | Comandante |
| unit | unidade |
| building, structure | construção, estrutura |
| Kbot, KBot, kbot | Kbot (masc., plural Kbots) |
| vehicle | veículo |
| tank | tanque |
| aircraft / plane | aeronave / avião |
| ship | navio |
| submarine, sub | submarino |
| hovercraft | hovercraft (masc., plural hovercrafts) |
| seaplane | hidroavião |
| amphibious | anfíbio |
| builder (a unit that builds) | construtor, unidade de construção |
| factory, plant | fábrica |
| lab (Kbot Lab) | laboratório |
| shipyard | estaleiro |
| metal | metal |
| energy | energia |
| resources | recursos |
| storage | armazenamento (amount), depósito (building) |
| income / production | renda / produção |
| metal extractor (mex) | extrator de metal |
| metal maker | conversor de metal |
| solar collector | coletor solar |
| wind generator | gerador eólico |
| tidal generator | gerador maremotriz |
| fusion reactor / fusion power plant | reator de fusão / usina de fusão |
| geothermal | geotérmico |
| radar | radar |
| sonar | sonar |
| jammer (radar/sonar) | bloqueador (bloqueador de radar, de sonar) |
| line of sight, LOS | linha de visão |
| cloak, cloaked | camuflagem, camuflado |
| stealth | furtivo |
| wreck, wreckage, corpse | destroços |
| feature (rocks, trees, wrecks on a map) | elemento, elementos do mapa |
| laser | laser |
| plasma | plasma |
| missile / rocket | míssil / foguete |
| artillery | artilharia |
| flak | antiaéreo, flak |
| torpedo | torpedo |
| depth charge | carga de profundidade |
| mine (land / sea) | mina / mina naval |
| nuke, nuclear missile | míssil nuclear |
| anti-nuke, missile defense | defesa antimísseis |
| EMP | EMP |
| D-Gun (Disintegrator Gun) | D-Gun (Canhão Desintegrador) |
| anti-air | antiaéreo |
| ally, alliance | aliado, aliança |
| enemy | inimigo |
| team | equipe |
| kills / losses | abates / perdas |
| veteran / veterancy | veterano / experiência |
| victory / defeat | vitória / derrota |
| paused | pausado (the title: PAUSA) |
| Tech Level 1 / 2 | Nível tecnológico 1 / 2 |
| Adv., Advanced (unit names) | Avançado, Avançada (after the noun) |
| build menu | menu de construção |
| control group (select groups) | grupo |
| selection, select | seleção, selecionar |
| waypoint | ponto de passagem |
| queue | fila |
| self-destruct | autodestruição |
| map | mapa |
| match, game (one played) | partida |
| the game (the program) | o jogo |

### Orders (buttons and their states; also used in touch controls)

| English | Portuguese |
|---|---|
| ATTACK | ATACAR |
| MOVE | MOVER |
| STOP | PARAR |
| PATROL | PATRULHAR |
| DEFEND / GUARD | DEFENDER / proteger (in sentences) |
| RECLAIM | RECICLAR |
| REPAIR | REPARAR |
| CAPTURE | CAPTURAR |
| LOAD / UNLOAD (transports) | CARREGAR / DESCARREGAR |
| ORDERS | ORDENS |
| BUILD | CONSTRUIR |
| BLAST / D-GUN | D-GUN |
| ASSIST | AJUDAR |
| Fire orders: Hold Fire / Return Fire / Fire At Will | Ordens de fogo: Cessar fogo / Revidar / Fogo à vontade |
| Move orders: Hold Position / Maneuver / Roam | Ordens de movimento: Manter posição / Manobrar / Vagar |
| On / Off (a unit) | Ligado / Desligado |
| Activate / Deactivate | Ativar / Desativar |
| Cloaked / Visible | Camuflado / Visível |
| Resurrect | Ressuscitar |
| arm (an order, on touch and controller rings) / ARM ORDER | preparar (a ordem) / PREPARAR |
| QUEUE / ADD / FORCE / CLEAR / STORE (touch) | FILA / ADICIONAR / FORÇAR / LIMPAR / GUARDAR |
| Patrolling / Guarding (builders) | Patrulhando / Protegendo |

## 6. Menus and modes

| English | Portuguese |
|---|---|
| Single Player | Um jogador |
| Multiplayer | Multijogador |
| Campaign | Campanha |
| Mission | Missão |
| Briefing | Briefing |
| Skirmish | Escaramuça |
| Battle Room | Sala de batalha |
| Lobby / Lounge | Lobby |
| host / join | criar (a game) / entrar; the host: o anfitrião |
| player | jogador |
| computer player, AI | Computador (3.1c's "Computer"), IA ("AI") |
| watcher, spectator / watch | espectador / assistir |
| replay | replay |
| recorder, recording | gravador, gravação |
| saved game / save / load | jogo salvo / salvar / carregar |
| Options | Opções |
| Settings | Configurações |
| Preferences | Preferências |
| Previous Menu / Back | Menu anterior / Voltar |
| Main menu / Game menu | Menu principal / Menu do jogo |
| Exit, Quit | Sair |
| Exit to the system | Sair para o sistema |
| OK / Cancel / Done / Close / Apply | OK / Cancelar / Concluído / Fechar / Aplicar |
| Retry, Try again | Tentar novamente |
| Continue / Resume | Continuar / Continuar (the game menu's button is too narrow for Voltar ao jogo) |
| Easy / Medium / Hard | Fácil / Médio / Difícil |
| Help | Ajuda |
| Chat | Chat |
| Cheats | Trapaças |
| game speed | velocidade do jogo |
| Sound / Music / Volume / Movies | Som / Música / Volume / Vídeos |
| Credits | Créditos |
| Intro | Introdução |
| Restrictions | Restrições |
| SINGLE / MULTI / INTRO / EXIT (title screen) | UM JOGADOR / MULTIJOGADOR / ABERTURA / SAIR |
| On / Off (3.1c's sound toggles) | Sim / Não, as 3.1c's French and Italian say Oui and Sì |
| the game menu's Settings (OA settings) | Config. |
| Wind Speed / Gravity (briefing) | Vento / Gravidade |

## 7. Open Annihilation's interface

| English | Portuguese |
|---|---|
| Library | Biblioteca |
| mod | mod (masc., plural mods) |
| mod profile | perfil do mod |
| hacks, standard hacks (engine behaviour a mod switches on) | ajustes, ajustes padrão |
| map / map pack | mapa / pacote de mapas |
| language pack | pacote de idioma |
| package | pacote |
| expansion | expansão |
| base game | jogo base |
| registry (a server listing packages) | repositório |
| catalogue | catálogo |
| download (verb / noun) / install / update / remove / delete | baixar / download / instalar / atualizar, atualização / remover / excluir |
| version / revision | versão / revisão |
| roll back | reverter |
| folder / file | pasta / arquivo |
| archive (an .hpi, .ufo, .ccx or .gp3 file; a zip) | arquivo compactado |
| game files / game folder / game archives | arquivos do jogo / pasta do jogo / arquivos compactados do jogo |
| device | dispositivo |
| free (space) | livre (`{size} free` → `{size} livres`) |
| screen / window / full screen | tela / janela / tela cheia |
| zoom, zoom in / out | zoom, aproximar / afastar |
| graphics | gráficos |
| hardware acceleration | aceleração por hardware |
| vertical sync | sincronização vertical |
| anti-aliasing | antisserrilhamento |
| frame rate | taxa de quadros |
| resolution | resolução |
| modern fonts | fontes modernas |
| font / text size | fonte / tamanho do texto |
| controller / trackpad / stick / gyro / D-pad | controle / trackpad / analógico / giroscópio / direcional |
| touch | toque |
| haptics | vibração |
| pointer | ponteiro |
| Developer Mode | Modo desenvolvedor |
| Language / System default | Idioma / Padrão do sistema |
| snap (click snap) | encaixe, encaixar (the click is drawn to the nearest target) |
| the host (of a shared game) | anfitrião |
| shared game / network play | partida em rede / jogo em rede |
| HUD | HUD |
| Unicode | Unicode |
| install ID | ID de instalação |
| demo | demo |
| content | conteúdo |
| key (keyboard) / key binding | tecla / atalho |

## 8. Unit names

Proper names stay in English, as written, as Brazilian editions of RTS
games keep them: they are the units' code names, and a player recognizes
them across languages and mods. Generic names, which say what a unit or
building is, are translated. Use these exactly, in units.tdf and wherever
a unit is named (briefings, help, messages). Names are written with their
main words capitalized; descriptions in sentence case.

Generic: Adv. Aircraft Plant Fábrica de Aeronaves Avançada · Adv.
Construction Aircraft Aeronave de Construção Avançada · Adv. Construction
Kbot Kbot de Construção Avançado · Advanced Construction Sub Submarino de
Construção Avançado · Adv. Construction Vehicle Veículo de Construção
Avançado · Adv. Kbot Lab Laboratório de Kbots Avançado · Aircraft Plant
Fábrica de Aeronaves · Advanced Radar Tower Torre de Radar Avançada ·
Advanced Sonar Station Estação de Sonar Avançada · Air Repair Pad
Plataforma de Reparo Aéreo · Adv. Shipyard Estaleiro Avançado · Advanced
Torpedo Launcher Lançador de Torpedos Avançado · Adv. Vehicle Plant Fábrica
de Veículos Avançada · Alien Beacon Sinalizador Alienígena · Construction
Aircraft Aeronave de Construção · Construction Hovercraft Hovercraft de
Construção · Construction Kbot / KBot Kbot de Construção · Cloakable Fusion
Reactor Reator de Fusão Camuflável · Commander Comandante · Construction
Ship Navio de Construção · Construction Seaplane Hidroavião de Construção ·
Construction Vehicle Veículo de Construção · Decoy Commander Comandante
Isca · Implosion Device Dispositivo de Implosão · Dragon's Teeth Dentes de
Dragão · Floating Dragon's Teeth Dentes de Dragão Flutuantes · Energy
Storage Depósito de Energia · Floating Metal Maker Conversor de Metal
Flutuante · Fortification Wall Muralha de Fortificação · Fusion Reactor
Reator de Fusão · Fusion Power Plant Usina de Fusão · Galactic Gate Portal
Galáctico · Geothermal Powerplant Usina Geotérmica · Hovercraft Platform
Plataforma de Hovercrafts · Kbot Lab Laboratório de Kbots · L.L.T. L.L.T. ·
Light Laser Tower Torre de Laser Leve · Heavy Laser Tower Torre de Laser
Pesado · Metal Maker Conversor de Metal · Metal Extractor Extrator de Metal
· Area Mine Mina de Área · Focused Mine Mina Focada · HE Area Mine Mina de
Área AE · Precision Mine Mina de Precisão · Nuclear Mine Mina Nuclear · Moho
Metal Maker Conversor de Metal Moho · Moho Mine Mina Moho · Metal Storage
Depósito de Metal · Seaplane Platform Plataforma de Hidroaviões · Radar
Tower Torre de Radar · Solar Collector Coletor Solar · Sonar Station
Estação de Sonar · Shipyard Estaleiro · Targeting Facility Central de Mira ·
Tidal Generator Gerador Maremotriz · Torpedo Launcher Lançador de Torpedos
· Underwater Energy Storage Depósito de Energia Submarino · Underwater
Fusion Plant Usina de Fusão Submarina · Underwater Metal Extractor Extrator
de Metal Submarino · Underwater Metal Storage Depósito de Metal Submarino ·
Vehicle Plant Fábrica de Veículos · Wind Generator Gerador Eólico ·
Hydration Plant Usina de Hidratação · Fortitude Missile Defense Defesa
Antimísseis Fortitude · Krogoth Gantry Pórtico Krogoth · Mobile Artillery
Artilharia Móvel · Missile Frigate Fragata de Mísseis · Resurrection Kbot
Kbot de Ressurreição.

Kept as written (proper names, codes and the like): FARK · A.K. · Gaat Gun
· Defender - NS · M-104, M-209, M-303, M-420, M-515, M-610 · Archer ·
Swatter · Ambusher · Protector · Pelican · Anaconda · Annihilator · Eraser
· Atlas · Eagle · Millenium · Brawler · Big Bertha · Bulldog · Colossus ·
Triton · Conqueror · Stunner · Zipper · Jeffy · Stingray · Fido · Freedom
Fighter · Flakker · Flash · Flea · Guardian · Hammer · Hawk · Sentinel ·
Jammer · Jethro · Lancet · Panther · Penetrator · Marky · Luger · Maverick
· Merl · Wombat · Tiny · Podger · Ranger · Peeper · Phoenix · Skeeter ·
Peewee · Defender · Rocko · Crusader · Samson · Scarab · Scorpion · Fibber
· Albatross · Seer · Seahawk · Tornado · Skimmer · Retaliator · Escort ·
Shooter · Spider · Infiltrator · Sea Serpent · Stumpy · Lurker · Piranha ·
Bear · Thunder · Hulk · Invader · Vulcan · Warrior · Phalanx · Zeus ·
Slinger · Gimp · Rapier · Shredder · Vulture · Warlord · Buzzsaw · The Can
· Hive · Crasher · Executioner · Doomsday Machine · Deleter · Freaker ·
Weasel · Thunderbolt · Fink · Cobra · Stinger · Instigator · Goliath ·
Dominator · Hunter · Hurricane · Intimidator · Krogoth · Leveler ·
Hedgehog · Nixer · Slasher · Spoiler · Morty · Immolator · Searcher ·
Punisher · Pyro · Raider · Reaper · Pulverizer · Roach · Enforcer · Crock
· Typhoon · Copperhead · Voodoo · Scrubber · Shadow · Shark · Silencer ·
Phantom · Snapper · Spectre · Parasite · Leviathan · Storm · Snake · Sumo
· Turtle · Thud · Titan · Toaster · Neutron · Truck · Envoy · Valkyrie ·
Vamp · Avenger · Viper · Voyeur · Informer · Diplomat. A kept name takes
the article of what it is: `o Flash` (a tank), `a Big Bertha` (a cannon),
`o Krogoth`.

Unit classes in descriptions: Bomber bombardeiro · Fighter caça · Stealth
Fighter caça furtivo · Strategic Bomber bombardeiro estratégico · Gunship
aeronave de ataque · Scout / Air Scout batedor / batedor aéreo · Radar
Plane avião-radar · Transport transporte (Air Transport transporte aéreo,
Transport Ship navio de transporte) · Battleship encouraçado · Cruiser
cruzador · Destroyer destróier · Frigate fragata · Submarine submarino ·
Submarine Killer caça-submarinos · (Light) Carrier porta-aviões (leve) ·
Light / Medium / Heavy Tank tanque leve / médio / pesado · Assault Tank
tanque de assalto · Amphibious Tank tanque anfíbio · Hovertank tanque
hovercraft · Infantry Kbot Kbot de infantaria · Assault Kbot Kbot de
assalto · Artillery Kbot Kbot de artilharia · Missile Tower torre de
mísseis · Plasma Battery bateria de plasma · Plasma Cannon canhão de plasma
· Energy Weapon arma de energia · Mine Layer lança-minas · Mobile Radar
radar móvel · Radar Jammer bloqueador de radar · Perimeter Defense defesa
de perímetro · Produces Aircraft / Kbots / Vehicles / Ships produz
aeronaves / Kbots / veículos / navios · Produces Energy produz energia ·
Produces Metal produz metal · Extracts Metal extrai metal · Converts Energy
into Metal converte energia em metal · Increases Energy Storage aumenta o
armazenamento de energia · Increases Metal Storage aumenta o armazenamento
de metal · Indigenous Lifeform forma de vida nativa · Naval Series série
naval.

## 9. Width

Portuguese runs about a quarter longer than English, close to the
Ukrainian. Captions on 3.1c's fixed-size buttons (its menus' buttons, tabs,
short labels) must stay short: no more than the English's letters and
about a third, and no longer than the Ukrainian's. Prefer the shortest
natural wording for a button: `Iniciar` over `Iniciar campanha` when the
screen already says it, `Carregar` over `Carregar jogo`. Abbreviate with a
full stop only when nothing shorter is natural (`Avanç.`, `Descarr.`), and
never in a sentence. Sentences in dialogs and hints may be as long as they
need to be; the text-fit check measures Open Annihilation's own screens.
The pictures' captions (pictures.tdf) are one word each.

## 10. Keys

One word for each idea, in the key editor, the overlay, Settings › Controls,
Settings › Accessibility, Library › Keys and the install question. Sentence
case in a label (`Esquema de teclas`), as the rest of this file.

| English | Portuguese |
|---|---|
| key layout | esquema de teclas (`esquema` alone where the screen already says keys) |
| key editor | editor de teclas |
| action (a binding; also where English still says "command" for one) | ação |
| key binding | atalho |
| helper (a setting of the key editor) | auxiliar (plural auxiliares) |
| changes of your own | suas alterações |
| clash | conflito |
| latch / latched | fixar / fixado |
| unbound (the filter) | Sem tecla |
| letter (of a key) | letra |
| place (of a key) | posição |
| hold to confirm | Segure para confirmar |
| Clone (a layout) | Clonar |
| Share / Paste (a layout) | Compartilhar / Colar |
| Sharing (the heading) | Compartilhamento |
| primary (the selected unit the others follow) | principal |
| idle (builders, factories) | ociosos, ociosas |
| countdown | contagem regressiva |

Named keys stay as the keyboard prints them: Shift, Ctrl, Alt, Option, Esc,
Escape, Enter, Tab, Backspace, Delete, Insert, Home, End, Page Up, Page
Down, Caps Lock, F1–F12, Win. In a sentence, Space is `barra de espaço`;
the key's name alone is `Espaço`. Arrows are `Seta para cima`, `Seta para
baixo`, `Seta para a esquerda`, `Seta para a direita`. Numpad is `Teclado
numérico` (`Numpad add` → `Teclado numérico +`). Mouse buttons: `Botão
esquerdo`, `Botão direito`, `Botão do meio`. Wheel: `Roda para cima`, `Roda
para baixo`.

## 11. Brains, mutators and the later screens

The words Open Annihilation 0.8.5 to 0.8.9 added.

| English | Portuguese |
|---|---|
| brain (a computer player's mind, installed from the Library) | cérebro (the Library's tab: Cérebros) |
| built-in player | jogador integrado |
| computer player | computador (3.1c's Computer); `jogador do computador` only where a sentence needs it |
| Rush / Turtle / Learned / Teaching (brain styles) | Rush / Defensivo / Treinado / Didático |
| mutator | mutador (the Library's tab and the button: Mutadores) |
| Fog of War | Névoa de guerra |
| Full 3D Mode / Full 3D | Modo 3D completo / 3D completo |
| Basic / Full (hardware acceleration's choices) | Básico / Completo, the choices' names, also in sentences (`em Completo`, `Requer a aceleração por hardware em Completo.`) |
| Smooth motion | Movimento suave |
| New unit shadows | Novas sombras de unidades |
| overlay / Arrange overlays | sobreposição / Organizar sobreposições |
| badge | emblema |
| Accessibility | Acessibilidade (heading ACESSIBILIDADE) |
| Engine Limits | Limites do motor |
| Whiteboard (key bindings) | Quadro branco |
| Megamap | Megamapa |
| Watching (key bindings) | Espectador |
| world (a mod's world, the Library's filter) / WORLD | mundo / MUNDO (`Mundo: {tag} ({count})`) |
| tag / TAGS | tag / TAGS |
| In use (the Library's pill) | Em uso |
| rev (short for revision) | rev. |
| Ready when you are (sample chat) | Quando quiser |
| camera (Full 3D) / orbit / pan | câmera / orbitar / deslocar |
| Mouse look | Olhar com o mouse |
| Developer (key bindings) | Desenvolvedor |
| view (the part of the map on screen) | visão (`centra a visão`, `Desloca a visão para cima`) |
| seat (a player's place in a game) | lugar (`Lugar {n}`) |
| tab (a screen's tab) | aba |
| bookmark (a stored view) / marker (the whiteboard's) | marcador / marca |

## 0.9.3

- Enhanced Mode: Modo aprimorado. The switch's revision is Revisão {n}.
- match rules, beside a mod: regras da partida.
- Lighter far units: Unidades distantes mais leves. Simpler bodies far
  away. Off: Unidades distantes mantêm a imagem completa.
- Unit size: Tamanho da unidade.
- Performance graph: Gráfico de desempenho. A frame of it is a quadro.
- Play Any Game, the Single Player screen that starts any mission of a
  campaign: escolha de missão, after 3.1c's Select Any Mission (Escolher
  qualquer missão). The menu is Um jogador. DRDEATH stays as written.
- A replay's free slot for the watcher: vaga para assistir.

## 0.9.4

- Renderer: Renderizador. Its four choices, also in sentences: Software,
  Hardware 2D, 3D legado (the turned view as 0.9.3 drew it) and 3D completo,
  the glossary's Full 3D. "a 3D renderer": um renderizador 3D. "In 3D": No
  3D.
- Graphics card: Placa de vídeo. Its choices: Automático, Economia de
  energia, Alto desempenho.
- 3D camera, the switch that was Allow full 3D mode: Câmera 3D.
- The Graphics page's headings: MODO GRÁFICO, TELA, CÂMERA, UNIDADES,
  EFEITOS, ÁGUA.
- Brain Lab: Laboratório de cérebros, from the pack's cérebro and
  laboratório. Library › Brains › Open in Brain Lab: Abrir no Laboratório de
  cérebros.
- A seat there is lugar, a team equipe (`Equipe {number}`, `Sem equipe`).

## 0.9.5

- Cursor size: Tamanho do ponteiro. The mouse cursor is the pack's word for
  Pointer: ponteiro do mouse. 100% stays as the row's choices show it.
- The window drawn on another graphics card: placa, as on the
  Graphics card row.

## Brain Lab's panels and editor

- The panels: the seat bar is a barra de lugares, its columns Exército,
  Recusadas (refused orders, also the console's filter), Instr.
  (instructions; the timeline's graph too), Saldo (the instruction bank's
  balance) and Mem. Lua: the game's own font draws Instr. and Mem. Lua
  narrower than Instruções and Memória Lua, so the seat bar fits at
  640x480. The clock strip's buttons: Editor, Recarregar cérebro and
  Ignorar pausas. The console is the pack's console, the timeline Linha do
  tempo. A panel's − and +: Recolher, Expandir. Its grips: Arraste para
  mover, Arraste para redimensionar.
- The console's filters: Saídas (what the brain printed), Chamadas,
  Ordens, Recusadas, Seções, Sorteios (random draws), Paradas (the brain
  stopped) and Depuração; Todos os lugares. A line that names the Debug
  filter says Depuração.
- A tick stays tick: `Tick {tick}`, `no tick {tick}`, `até o tick`. Run to
  tick: Ir até o tick, its button Ir. The clock: Pausado, Avançando até o
  tick, Repetindo até o tick (a replay to a tick it passed), Velocidade
  normal, Velocidade {speed}.
- Reloading a brain's code: recarregar, recarregamento (`Alterada por um
  recarregamento no tick {tick}`, `Recarregado no tick {tick}.`). A
  weapon's reload in the inspector: Recarga.
- The unit inspector is titled Unidade. Its rows: Dono, Vida, Construído,
  Posição, Postura, Indicadores; its parts Fila de ordens, Fila secundária,
  Caminho (Procurando um caminho), Armas with Recarga, Alvo and Estoque,
  Ordens dadas, Threads do script, Peças. A thread is Executando,
  Dormindo até o tick, Aguardando a rotação / o movimento de {piece}.
- The flags are lower case and agree with unidade, feminine: viva,
  morrendo, estrutura, armada, base aérea, não selecionável, contato de
  radar, bloqueada (jammed, as the pack's bloqueador), camuflagem ligada,
  camuflagem travada, ativa, camuflada, postura de construção, ocupada,
  pátio aberto (a factory's yard), liberando o pátio, transportada. A
  hidden piece: oculta.
- The editor: Editor. Lua's blocks fold: Dobrar bloco, Desdobrar bloco,
  Desdobrar tudo, as code editors say it. The caret is the editor's cursor
  (`cursor do editor`). A pause a brain asks for: `Pausado no tick {tick}
  por brain.debug.pause`.
- Workbench stays as the folder's name: `a cópia de {brain} na pasta
  Workbench`. A file's and a folder's errors name the slot first and agree
  with arquivo and pasta (`{file} não pode ser lido`, `{folder} não pode
  ser listada`). The reasons after "could not start" are lower case.
- The keys name Brain Lab in full after the action: Pausa do Laboratório
  de cérebros, Painéis…, Desenhos…, Editor…, Mapa inteiro do Laboratório
  de cérebros. Step one tick: Avançar um tick, as photo mode's Step a tick.
  Next / Previous seat's view: Visão do próximo lugar, Visão do lugar
  anterior.

## Kingdoms

The rules for every pack are in [kingdoms.md](kingdoms.md); these are the
Brazilian Portuguese words. The voice is fantasy war: the briefings give
plain orders in the imperative (Proteja, Conjure, Avance), the maps'
stories read like a chronicle, and buttons and messages keep the voice of
Total Annihilation's. The player is `você` only where a sentence needs it.

- **Sides:** Aramon, Taros, Veruna, Zhon, Creon and Darien as written, with
  no article of their own (de Aramon, em Taros), feminine when something
  must agree (toda Veruna). Adjectives and people: aramoniano, tarosiano,
  verunano, zhoniano, creoniano, in lower case in a sentence. Kandran does
  not change (origem kandran, Ruínas Kandran).
- **People** as written. Elsin, Lokken, Emen, Joreth, Dernhest, Buriash and
  Leimar are he, Kirenna, Thirsha and Ayla she. What Heligrin, Duma Goh and
  Mirazi Heket are is not known: write no form that shows it (Estátua de
  Heket, Não deixe Heligrin morrer). Lord and Lordling are both Lorde,
  Baron Barão, Baroness Baronesa, the Sage o Sábio.
- **Gods:** Anu, Lihr, Garacaius, Belial as written, Tammuz Tamuz.
- **Places** as written, with the ordinary word translated: Porto de Narmer,
  Dedos de Ullin, Coração de Thesh.
- **Mana:** a mana, feminine; Lodestone Pedra de Mana, Divine Lodestone
  Pedra de Mana Divina, Sacred Stone Pedra Sagrada, sacred site local
  sagrado, mana site fonte de mana.
- **Making:** conjurar, conjuração for what mages make; invocar for soldiers
  and beasts called up; construir where hands build. Intangible Mass Massa
  intangível. Raising dead: erguer os mortos. Clear is limpar.
- **Monarch** monarca (o or a, by the person). **Crusades** Cruzadas, Darien
  Crusades Cruzadas de Darien. The Iron Plague A Praga de Ferro, The Book of
  Darien O Livro de Darien; a player's Book of is Livro de.
- **The Boneyards** stays, masculine singular in Kingdoms' own texts (Sair do
  Boneyards); House casa, House Creed Credo da casa, War Room Sala de guerra, Gathering reunião, Order of
  Honor Ordem da Honra, Council of Terror Conselho do Terror, Territory
  território, page chamado, chamar. Novice, Seasoned, Expert: Novato,
  Experiente, Especialista.
- **Creator, host:** anfitrião. A scripted map is com script.
- **Buildings:** Keep Torreão, Stronghold Fortaleza, Citadel Cidadela,
  Bastion Bastião, Castle Castelo, Sea Fort Forte Marítimo, Barracks
  Quartel, Cabal Cabala, Abyss Abismo, Enclave Enclave, Watch Tower Torre de
  Vigia, Guard Tower Torre de Guarda, Floating Tower Torre Flutuante, Navy
  Yard Estaleiro Naval, Wall Muralha, Gate Portão.
- **Mages and priests:** Mago Arqueiro, Mago Construtor, Mago do Fogo, Mago
  da Mente, Torre dos Magos; Acólito, Sacerdote, Sacerdotisa, Sacerdote
  Sombrio, Sacerdote das Trevas (Darkest). Dark is Sombrio in a unit's name
  (Pedreiro Sombrio, Mão Sombria), Black Negro.
- **Riders:** Horseman Ginete, Knight Cavaleiro, Sky Knight Cavaleiro
  Celeste, Amazon Knight Cavaleira Amazona, Beast Rider Ginete de Feras.
- **Beasts and their masters:** beast fera; Tratador de Feras (Handler),
  Domador de Feras (Tamer), Senhor das Feras (Lord), Ginete de Feras
  (Rider); Roc Roca, Drake Draco, Wisp Fogo-fátuo, Ghoul Carniçal, Trapdoor
  Spider Aranha-de-alçapão, Spirit Wolf Lobo Espectral, Orm Orm.
- **People of the land:** Farmer Fazendeiro, Field Hand Lavrador, Peasant
  Camponês, Serf Servo, Vagrant Andarilho, Beggar Mendigo. Deer Cervo, Buck
  Gamo. Zombie Zumbi.
- **Weapons:** Lightning Relâmpago, Thunderbolt Raio, Beam Feixe, Blast
  Rajada, Breath Sopro; Trebuchet Trabuco, Ballista Balista, Crossbow Besta,
  Arrow Flecha, Bolt Virote.
- **What a unit leaves:** Cadáver de X for a corpse, Carcaça de X for a
  beast's carcass, Restos de X for a flame, a stone or a machine.
  Petrificado and Congelado agree with the unit (Harpia Petrificada).
- **Things on a map:** Damaged danificado, Destroyed destruído, Ruined em
  Ruínas, Sacked saqueado, Pillaged and Plundered pilhado, Ransacked
  revirado. Units and things have their main words in capitals.
- **A map's size** is `9 x 7, 2-4 jogadores, 32 MB`, in the Crusades followed
  by `, mapa das Cruzadas de Darien.` and the story. Miles are léguas.
- **Results:** Kills Abates, Losses Perdas, Score Pontos. A seat's Empty is
  Vazio, Blocked Bloqueado; the Gate's Open and Closed are Aberto and
  Fechado. The ready mark is OK.
- **Narrow captions:** Unid. for the units' columns, Eq. 1 to Eq. 4, Jogad.:,
  Tempo texto, Linhas texto, Vol. música, Vol. unidades, Resolução for Screen
  Size, Negar todos for Reject All.
- **The War Room's words:** login entrar, entrada; user name nome de jogador; Whisper
  sussurrar, Whisper Lock and UnLock Fixar and Soltar sussurro; Mute
  silenciar; Boot expulsar, Reject recusar; frequency frequência; Ladder
  classificação; rank posto; Set Champion and Set Leader Nomear campeão and
  Nomear líder; Pledge Fealty Jurar lealdade; crest brasão; affiliation
  (Honor or Terror) facção, since lado is Aramon's or Taros's; Contested Em
  disputa; Debriefing Pós-batalha; Quick Play Partida rápida.
- **Network messages:** the peer is o outro jogador, "this machine" este
  computador, the starting commander o monarca inicial.
- **A unit's name** is drawn whole however long it is. A short one still reads
  better on a button.

### Narrow places

- **The list of keys** (Ctrl+/ in a battle) is narrow: Selecionar iguais
  (Select same type), + grupo 1 (Add group), Todos os construtores,
  Deslocar à esquerda.
- The size **Desktop** stays Desktop.

## Words for two games

- **the developer** (of a game) a desenvolvedora; graphics pack pacote de gráficos;
  shader shader, masculine; tileset tileset; a latched key tecla fixada, its label rótulo;
  hardware cursor cursor por hardware; speech fala; disk image imagem de disco;
  the check that a person downloads verificação.
- **Kingdoms** alone, the game, takes o (do Kingdoms, no Kingdoms). Total
  Annihilation: Kingdoms and TA: Kingdoms as written.

## 0.9.15

- Kingdoms' orders:
  - Heal: Curar
  - Clear away: Limpar
  - Gate: Portão
  - First weapon: Primeira arma
  - Second weapon: Segunda arma
- Kingdoms' screens:
  - Scorecard: Placar
  - Briefing: Briefing
  - Unit card: Ficha da unidade
  - Full map: Mapa inteiro
  - Diplomacy: Diplomacia
- Groups in formation:
  - Assign formation 1: Formação 1
- Brain Lab's words on a unit:
  - monarch: monarca
  - god: deus
  - dragon: dragão
  - Armour: Armadura
  - Veteran level: Nível de veterano
  - Mind-controlled: Sob controle mental
  - paralysed: paralisada
  - turned to stone: petrificada
  - frozen: congelada
- Rules of a mod:
  - Pathfinding: Busca de caminho
  - Transports: Transportes
  - Unit Scripts: Scripts de unidade
  - Reload Bars: Barras de recarga
  - TADR Pathing: Busca de caminho TADR
- TADR is a name and stays. The number of a formation ends its name after a
  space, so the list of keys can leave it out.
