# Traditional Chinese (zh-Hant) glossary and style guide

One glossary, one voice. The pack starts from the Simplified Chinese pack
(`docs/glossaries/zh-Hans.md` and `zh-Hans/`) and says it as Taiwan writes
it: the terms differ, not only the character forms (軟體, not 软件 with its
strokes swapped). When a term is listed here, use it as written, every time.
When a term is not listed, keep the simplified pack's sentence and write
each character in the traditional form Taiwan uses for that word.

The face is Noto Sans CJK TC Bold (face 3, not the Hong Kong face). A
character both Chinese faces draw is still taken from this face, so the
regional form is Taiwan's.

## 1. Voice

- The player is 你. An instruction takes 請. A question takes 嗎？.
- 命令 stays the unit order. A key-binding action is 動作, not 命令.
- Labels, buttons and headings stay noun phrases, as the simplified pack
  writes them. Do not add 請 to a button.
- Mission briefings keep the simplified pack's register: HQ talking to the
  commander, 建議 for the suggestions, the colour codes `&Y`, `&R` and `&G`
  left where they are.
- Named keys stay Latin, as the keyboard prints them: Shift, Ctrl, Alt,
  Esc, Tab, Enter, F1–F12, Delete, Home, End, Page Up, Page Down, Win.
- ARM and CORE stay Latin capitals. Open Annihilation, OA, Core Prime,
  Total Annihilation and the expansion names stay as written. File names,
  extensions, URLs and version strings (`3.1c`, `totala1.hpi`, `.oalang`)
  stay as written.
- 橫掃千軍 is this game's Chinese name. Do not rename it.
- A place the simplified pack transliterated stays that spelling in
  traditional characters (叶恩巴库 becomes 葉恩巴庫). Do not invent a new
  spelling.

## 2. Placeholders and numbers

- Every placeholder stays, exactly: `{name}`, `{size}`, `%s`, `%d`, `%i`,
  `%.1f`, `%%` and the rest. Never translate, drop, add or respell one.
- printf conversions stay in the same order as the English. `{name}` may
  move.
- Digits stay digits (`1/32`, `3.1c`, `16x16`).
- A caption written with `|` keeps the same number of stages, in order.
- Never write `;`, `//` or a tab inside a value. The table format ends a
  value at `;`.

## 3. Taiwan terms

| English | Simplified pack | Traditional (Taiwan) |
|---|---|---|
| software | 软件 | 軟體 |
| network (computers) | 网络 | 網路 |
| the internet | 互联网 | 網際網路 |
| a learned network (a brain's) | 网络 | 神經網路 |
| information | 信息 | 資訊 |
| chat message | 聊天信息 | 聊天訊息 |
| message | 消息 | 訊息 |
| default | 默认 | 預設 |
| settings (the noun) | 设置 | 設定 |
| set up (a factory, a group, a path) | 设置 | 設置 |
| memory (RAM) | 内存 | 記憶體 |
| mouse | 鼠标 | 滑鼠 |
| screen | 屏幕 | 螢幕 |
| resolution | 分辨率 | 解析度 |
| disk | 磁盘 | 磁碟 |
| hard disk | 硬盘 | 硬碟 |
| disc | 光盘 | 光碟 |
| keyboard | 键盘 | 鍵盤 |
| server | 服务器 | 伺服器 |
| folder | 文件夹 | 資料夾 |
| file | 文件 | 檔案 |
| computer | 计算机 | 電腦 |
| dialog | 对话框 | 對話方塊 |
| copy | 复制 | 複製 |
| compatible | 兼容 | 相容 |
| online / offline | 在线 / 离线 | 線上 / 離線 |
| networked play | 联机 | 連線 |
| interface | 界面 | 介面 |
| log | 日志 | 日誌 |
| menu | 菜单 | 選單 |
| window | 窗口 | 視窗 |
| user | 用户 | 使用者 |
| link | 链接 | 連結 |
| load | 加载 | 載入 |
| save | 保存 | 儲存 |
| activate | 激活 | 啟用 |
| support | 支持 | 支援 |
| data | 数据 | 資料 |
| search | 搜索 | 搜尋 |
| paste / cut | 粘贴 / 剪切 | 貼上 / 剪下 |
| clipboard | 剪贴板 | 剪貼簿 |
| print | 打印 | 列印 |
| quit / exit | 退出 | 結束 |
| finish or leave | 结束或退出 | 結束或離開 |
| thread | 线程 | 執行緒 |
| port | 端口 | 連接埠 |
| driver | 驱动 | 驅動程式 |
| program | 程序 | 程式 |
| a sequence (自毀, 內爆) | 程序 | 程序 |
| uninstall | 卸载 | 解除安裝 |
| unload | 卸载 | 卸載 |
| Help (the button) | 帮助 | 說明 |
| help (the verb, a help file) | 帮助 / 帮助文件 | 幫助 / 說明檔案 |
| video recording, replay, film | 录像 | 錄影 |
| capture a movie | 录制影片 | 錄製影片 |
| movie | 影片 | 影片 |
| custom | 自定义 | 自訂 |
| shortcut (a file) | 快捷方式 | 捷徑 |
| shortcut key | 快捷键 | 快速鍵 |
| icon | 图标 | 圖示 |
| variable | 变量 | 變數 |
| queue | 队列 | 佇列 |
| laser | 激光 | 雷射 |
| quality | 质量 | 品質 |
| video (a setting) | 视频 | 視訊 |
| audio | 音频 | 音訊 |
| hardware | 硬件 | 硬體 |
| the mouse pointer | 鼠标指针 | 滑鼠指標 |
| a cursor the game draws, a caret | 光标 | 游標 |
| full screen | 全屏 | 全螢幕 |
| debug | 调试 | 偵錯 |
| a string | 字符串 | 字串 |
| a character of a text | 字符 | 字元 |
| text | 文本 | 文字 |
| a text field | 文本框 | 文字方塊 |
| a control on a screen | 控件 | 控制項 |
| a game controller | 手柄 | 控制器 |
| a key layout | 按键布局 | 按鍵配置 |
| respond | 响应 | 回應 |
| time out | 超时 | 逾時 |
| create | 创建 | 建立 (創建者, the creator, stays) |
| add | 添加 | 新增; 加入 for joining or putting in a place |
| get (the button) | 获取 | 取得 |
| send | 发送 | 傳送 (發送傳呼 stays) |
| run | 运行 | 執行 |
| apply | 应用 | 套用 |
| undo | 撤销 | 復原 |
| reset | 重置 | 重設 |
| restart | 重启 | 重新啟動 |
| scroll | 滚动 | 捲動 |
| drag | 拖动 | 拖曳 |
| clone | 克隆 | 複製 |
| disable | 禁用 | 停用 |
| import / export | 导入 / 导出 | 匯入 / 匯出 |
| built in | 内置 | 內建 |
| store, a storage | 存储 | 儲存 |
| store as a group (the button) | 存储 | 存入 |
| access | 访问 | 存取 |
| device | 设备 | 裝置 |
| command line | 命令行 | 命令列 |
| macro | 宏 | 巨集 |
| byte | 字节 | 位元組 |
| address (of a network) | 地址 | 位址 |
| verify a file | 校验 | 驗證 |
| signing key | 签名密钥 | 簽名金鑰 |
| source code | 源码 | 原始碼 |
| patch | 补丁 | 修補程式 |
| unpack | 解压 | 解壓縮 |
| disk image | 磁盘映像 | 磁碟映像檔 |
| Documents | 文档 | 文件 |
| home page | 主页 | 首頁 |
| update channel | 更新通道 | 更新頻道 |
| performance | 性能 | 效能 |
| sample (a pixel's) | 采样 | 取樣 |
| communication | 通信 | 通訊 |
| through, by means of | 通过 | 透過 |
| tag, tab, bookmark | 标签, 书签 | 標籤, 書籤 (籤, never 簽) |
| track (a target) | 跟踪 | 追蹤 |
| missile | 导弹 | 飛彈 |
| guided torpedo | 制导鱼雷 | 導引魚雷 |
| plasma | 等离子体 | 電漿 |
| fusion, a reactor | 聚变, 反应堆 | 核融合, 反應爐 |
| nanolathe | 纳米车床 | 奈米車床 |
| battleship | 战列舰 | 戰艦 (戰列艦 for Kingdoms' Man of War) |
| cheat code | 作弊码 | 密技 |
| cheese | 奶酪 | 起司 |

Click stays the simplified pack's verbs, in traditional characters:
點按, 單擊, 點擊, 雙擊. Do not rewrite them as 按一下. The order-button
captions are two hanzi plus the letter (`卸載U`, `攻擊A`), and
`啟用|停用` stays two and two.

## 4. Characters that do not take the other traditional form

Unihan lists a second traditional form for these. The pack keeps the form
Taiwan writes for the word, and a phrase in section 3 covers the cases
that change.

| Stays | Changes, by the phrase |
|---|---|
| 干 in 干擾, 若干 | 乾燥, 乾脆, 乾旱 |
| 刮 in 搜刮 | (颳 is wind; the pack has none) |
| 后 as 後, except 皇后, 太后, 王后 | |
| 里 as 裡, except 公里, 海里, 英里 | |
| 面, 系 in 系統, 只 as "only" | 艦隻, 船隻; 關係, 聯繫 |
| 制 in 控制, 限制, 強制 | 製造, 製作, 複製, 繪製, 標誌 |
| 复 as 復 in 恢復, 修復 | 複雜, 重複, 複製; 覆蓋, 反覆 |
| 发 as 發 | 頭髮, 毛髮 |
| 卷 | 席捲, 捲起, 捲土重來 |
| 借 in 借調 | 藉助 |
| 舍 in 舍伍德 | 窮追不捨 |
| 游 is not a blanket 遊 | 遊戲, 遊擊, 漫遊, 遊玩, 遊騎兵 |
| 台 as 臺 | 颱風, 臺灣 |
| 松 as 鬆 in 鬆開, 輕鬆 | |
| 范 as 範 in 範圍 | |
| 斗 as 鬥 in 戰鬥 | 漏斗, 北斗 stay 斗 |
| 谷, 折, 征, 向, 蒙, 板, 曲, 表, 旋, 注 in 注意 | 註冊, 註釋, 備註 |

## 5. Unit names

Unit names are the simplified pack's names in the forms above. Ranger
(游骑兵导弹舰) is 遊騎兵飛彈艦. A jammer stays 干擾 (橡皮擦雷達干擾機甲,
干擾者雷達干擾車), never 幹擾. A laser tower is 雷射塔 (刺鰩重型雷射塔,
輕型雷射塔).

## 6. The name in the language list

`name` is 繁體中文. Those four characters are already in the engine's
endonym face, `NotoSansCJKsc-Bold-Endonyms.otf`, so the list can draw the
name before the pack is installed. Locales are `zh-Hant`, `zh-TW`, `zh-HK`
and `zh-MO`. A bare `zh` stays with the Simplified pack.

## 0.9.3

- Enhanced Mode: 增強模式. The switch's revision is 修訂號{n}.
- match rules, beside a 模組: 對戰規則.
- Lighter far units: 更輕的遠處單位. Simpler bodies far away. Off:
  遠處單位保持完整畫面。
- Unit size: 單位大小.
- Performance graph: 效能圖.
- Play Any Game, the Single Player screen that starts any mission of a
  campaign: 任意任務選擇, after 3.1c's Select Any Mission (選擇任意任務). The menu is
  單人遊戲. DRDEATH stays as written.
- A replay's free slot for the watcher: 可供觀看的位置.

## 0.9.4

- Renderer: 渲染器. Its four choices, also in sentences: 軟體, 硬體2D, 舊版3D
  (the turned view as 0.9.3 drew it) and 完整3D. Taiwan's 軟體 and 硬體,
  in Hardware acceleration too: 硬體加速. "a 3D
  renderer": 3D渲染器. "In 3D": 3D下.
- Graphics card: 顯卡. Its choices: 自動, 省電, 高效能, as Windows in Taiwan
  names them.
- 3D camera, the switch that was Allow full 3D mode: 3D視角.
- The Graphics page's headings: 圖形模式, 顯示, 視角, 單位, 特效, 水面.
- Brain Lab: 大腦實驗室. Library › Brains › Open in Brain Lab: 在大腦實驗室中打開.
- A seat there is 席位, a team 隊伍 (`隊伍{number}`, `無隊伍`).

## 0.9.5

- Cursor size: 指標大小. The mouse cursor is the pack's word for
  Pointer: 滑鼠指標. 100% stays as the row's choices show it.
- The window drawn on another graphics card: 顯卡, as on the
  Graphics card row.

## Brain Lab's panels and editor

- A tick is the pack's 邏輯幀, in full: `邏輯幀{tick}` on the clock, Run to
  tick 執行至邏輯幀. Step one tick is 前進一個邏輯幀, as the photo keys'
  Advances one tick; Step a tick keeps 單步前進.
- The panels: the seat bar 席位欄, the console 控制臺 and the timeline
  時間軸, Taiwan's word. Collapse 收合, Expand 展開; Drag to move 拖曳以移動,
  Drag to resize 拖曳以調整大小.
- The seat bar's columns: 軍隊, 被拒, 指令 (a Lua instruction, never 命令,
  the unit order), 儲備 (the bank), Lua記憶體.
- The console's filters: 輸出, 呼叫, 命令, 被拒, 區段 (brain.section),
  隨機數, 停止, 偵錯; 所有席位. The pause rows name the 偵錯 filter in “”.
  Taiwan's 呼叫 for a call and 偵錯 for debug, where the simplified pack
  says 调用 and 调试.
- Run to tick's button Go: 前往, not 執行, the pack's Run. Paused 已暫停;
  Replaying to tick 正在重播至邏輯幀, as the match is played again, not a
  回放 from the Replays section.
- A brain's reload is 重新載入: Reload brain 重新載入大腦. A weapon's reload
  in the inspector is 裝填.
- A brain takes a seat: 入座 (`大腦未能入座`); a seat a brain plays is
  由大腦執掌.
- The unit inspector: Unit 單位, Owner 所屬, Health 生命值, Built 建造進度,
  Position 位置, Stance 姿態, Flags 旗標 (Taiwan's word), Order queue
  命令佇列, Secondary queue 次要佇列, Path 路徑, Target 目標, Stockpile 庫存,
  Orders given 下達的命令, Script threads 腳本執行緒, Pieces 部件.
- A unit's flags are two to four hanzi each, joined by the engine's commas:
  存活, 瀕死, 建築, 武裝, 機場, 不可選, 雷達光點, 被干擾, 隱形開啟,
  隱形鎖定, 已啟用, 已隱形, 建造姿態, 忙碌, 場地開放, 清理場地, 被運載;
  a hidden piece 隱藏.
- The editor 編輯器. A block of Lua is 程式碼區塊: Fold block 摺疊程式碼區塊,
  Unfold block 展開程式碼區塊, Unfold all 全部展開. The caret is 游標. A
  text file is 文字檔案, UTF-8 text UTF-8文字.
- A pause by `brain.debug.pause`: `已在邏輯幀{tick}由brain.debug.pause暫停`;
  Ignore pauses 忽略暫停. The Lua name stays as written.
- Workbench stays as written, the name of the `Brains/Workbench` folder:
  `{brain}在Workbench中的副本`.
- The keys are 大腦實驗室 and the thing: 大腦實驗室暫停, 大腦實驗室面板,
  大腦實驗室整張地圖, 大腦實驗室繪圖, 大腦實驗室編輯器; a seat's view is
  席位的視角. Their descriptions end with no 。.

## Kingdoms

The rules for every pack are in [kingdoms.md](kingdoms.md); these are the
Traditional Chinese words. A name has the simplified pack's spelling in
Taiwan's forms, as sections 1 and 5 say; the sentences are written for
Taiwan. The voice is fantasy war: short imperatives in the briefings (摧毀,
保護, 別讓……喪命), a storyteller's plain Chinese in the maps' stories. A
briefing's line and a story end with 。; a caption, a hint and a one-clause
status do not.

- **Sides:** 阿拉蒙, 塔羅斯, 維魯納, 佐恩, 克里昂; 達里恩. The people are the
  name and 人 (塔羅斯人); as an attribute the name stands alone
  (塔羅斯巡邏隊).
- **People:** 艾爾辛, 琪倫娜, 瑟爾莎, 洛肯, 賢者; 艾門, 喬雷斯, 艾拉,
  布里亞什勳爵, 德恩赫斯特勳爵 (Lordling: 德恩赫斯特少主), 萊瑪爾男爵,
  杜馬·戈, 米拉齊·赫克特, 索蘭·里克斯, 赫利格林. A name in two parts takes ·.
  赫利格林's gender is not known: write no 他 or 她. The Sage is 將其, not 他.
- **Gods:** 安努, 彼列, 利爾, 塔穆茲, 加拉凱烏斯.
- **Places:** 阿比亞德, 洛索爾, 謝克萊什, 扎庫姆, 埃蘭, 納爾邁, 姆哈里,
  卡奧拉 (Kaora and Caora), 庫維拉, 卡盧恩, 佩雷姆, 倫德拉, 烏林之指,
  特什之心. 坎德蘭, its people 坎德蘭人.
- **Mana:** 法力. Lodestone 法力石, Divine Lodestone 神聖法力石, Sacred Stone
  聖石, sacred site 聖地, mana site 法力之地.
- **Making:** 召喚 for conjure and summon, and for "build" where a mage makes
  a unit or a Lodestone; 建造 and 修建 for towers, temples and works.
  Intangible Mass 無形之體. Clear, the order, 清理. Paralyzed 麻痺, not
  Total Annihilation's 癱瘓: these are living things.
- **Monarch** 君主. **Crusades** 遠征, Darien Crusades 達里恩遠征. The Iron
  Plague 《鐵疫》, The Book of Darien 《達里恩之書》; no 《》 where the title
  stands alone as a list's row.
- **The Boneyards** stays Boneyards; House 家族, House Creed 家族信條, War
  Room 作戰室 (the battle room is 戰鬥房間), Gathering 集會, Order of Honor
  榮譽騎士團, Council of Terror 恐怖議會, Territory 領地, page 傳呼. Novice,
  Seasoned, Expert: 新手, 老手, 高手.
- **Buildings:** Keep 主堡, Stronghold 要塞, Citadel 衛城, Bastion 稜堡,
  Castle 城堡, Sea Fort 海上堡壘 (fortress 堡壘), Barracks 兵營, Cabal 秘教堂,
  Abyss 深淵, Enclave 據點, Watch Tower 瞭望塔, Guard Tower 守衛塔, Floating
  Tower 浮塔, Mage Tower 法師塔. An outpost is 前哨, a camp 營地, a strong
  point 要點.
- **Siege engines:** Catapult 投石車, Trebuchet 重型拋石機, Trebuchet Ship
  拋石船, Ballista 弩炮, Mortar 臼炮, Cannon 加農炮. 炮, not 砲, as the rest of
  the pack.
- **Mages and priests:** 法師弓手, 法師工匠, 火焰法師, 心靈法師; 侍僧, 祭司,
  女祭司, 黑暗祭司, 至暗祭司. A builder is 工匠, the Dark Mason 黑暗石匠, the
  Weather Witch 天候女巫, the Alchemist 鍊金術士.
- **Beasts and their masters:** Handler 牧獸人, Tamer 馴獸師, Lord 獸王, Rider
  野獸騎手; Roc 巨鵬, Drake 飛龍, Dragon 龍, Wisp 鬼火, Basilisk 蛇怪, Kraken
  海怪, Orm 蠕蟲, Trapdoor Spider 伏地蜘蛛, Spirit Wolf 幽靈狼.
- **Crusader**, the unit, is 聖戰士; 遠征 is the Crusades alone.
- **Unit names** are drawn whole however long they are; ten characters are
  enough all the same.
- **What a unit leaves:** Corpse 屍體, Carcass 屍骸, a thing's or a wisp's
  殘骸; Stone 石化, Frozen 冰凍, straight before the name (石化弓箭手). The
  Stone Giant is 石巨人 and the Stone Wall 石牆: they are made of stone.
- **Things on a map:** Damaged 受損的, Destroyed 被毀的, Ruined 殘破的;
  Sacked, Plundered, Pillaged and Ransacked all 遭劫的; a dead plant 枯萎的.
- **A map's size** is `6 x 6，2-4人，32MB`, in the Crusades followed by
  `，達里恩遠征地圖。` and the story.
- **Chapter** is 章節, divided 章 and 節 for the large first letter. "Book
  of", over the player's name, is 書主: Chinese puts the name first, so "之書"
  cannot stand before it. The column of the ready players is 備.
- **Where Taiwan says it differently:** cheat code 密技 (作弊码), user name
  使用者名稱 (用户名), timed out 逾時 (超时), remote 遠端 (远程), optional
  選填 (可选), undo 復原 (撤销), byte 位元組 (字节), drive 磁碟機 (驱动器),
  profile 個人檔案 (个人资料), Gatling 格林機弩 (加特林弩). An animal is 牠.
- **Health bars** 血條, the game's own words for the bar over a unit. 傷害條
  is Damage bars alone, Total Annihilation's key actions.

### Narrow places

- **The list of keys** (Ctrl+/ in a battle) leaves out a number that ends
  a name after a space: 指定編隊 1, 選擇編隊 1, 加入編隊 1, 設定書籤 1, 轉到書籤 1.

## Kingdoms' War Room, network messages and the two games

- **Whisper** 密語, Whisper Lock 鎖定密語. A frequency is a gathering, 集會; the
  planet of the War Room's messages is its area, 區域. Mute and Muzzle 封鎖,
  Un-Mute 解除封鎖.
- **Rank** 軍階. **Affiliation**, Honor or Terror, is 歸屬; 陣營 is the side.
  A player of the Crusades is a 遠征者, not a 聖戰士.
- **House:** leader 族長, champion 勇士, crest 紋章, pledge fealty 宣誓效忠,
  boot 踢出, decline 婉拒.
- **Contested** 爭奪中. The Atlas of Darien 達里恩圖誌. Battle kinds: Duel
  決鬥, Winner Takes All 贏家通吃, Clash of Nations 列國爭鋒, For Fun 休閒.
- **A joining player** in a network message is 加入者, the host 主持者. A launch
  from the Boneyards is 此啟動.
- **The games:** 橫掃千軍 for Total Annihilation in a sentence and on a button;
  Total Annihilation: Kingdoms, TA: Kingdoms and Kingdoms stay as written. The
  Iron Plague is 《鐵疫》 in a sentence, 鐵疫 alone on its row. "The
  developer" of units and tilesets is 開發商; 開發者 is Developer Mode.
- **Graphics pack** 圖形包, shader 著色器, renderer 渲染器. "The demo" 試玩版.
- `MESG_BOX_NO` is the N key, not a word.

## 0.9.15

- Kingdoms' orders:
  - Heal: 治療
  - Clear away: 清理
  - Gate: 城門
  - First weapon: 第一武器
  - Second weapon: 第二武器
- Kingdoms' screens:
  - Scorecard: 記分板
  - Briefing: 任務簡報
  - Unit card: 單位卡片
  - Full map: 完整地圖
  - Diplomacy: 外交
- Groups in formation:
  - Assign formation 1: 指定隊形 1
- Brain Lab's words on a unit:
  - monarch: 君主
  - god: 神
  - dragon: 龍
  - Armour: 護甲
  - Veteran level: 老兵等級
  - Mind-controlled: 精神控制
  - paralysed: 麻痺
  - turned to stone: 石化
  - frozen: 冰凍
- Rules of a mod:
  - Pathfinding: 尋路
  - Transports: 運輸單位
  - Unit Scripts: 單位腳本
  - Reload Bars: 裝填條
  - TADR Pathing: TADR尋路
- TADR is a name and stays. The number of a formation ends its name after a
  space, so the list of keys can leave it out.
