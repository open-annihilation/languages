# Simplified Chinese (zh-Hans) glossary: Keys

The rest of the voice is the pack's own: 你 for the player, 请 on an
instruction, 吗？ on a question, and the words the pack already uses
(模组, 资源库, 设置, 回滚, 指挥官, 单位). 命令 stays the unit order.
A key-binding action is 动作, not 命令.

| English | Chinese |
|---|---|
| key layout | 按键布局 |
| key editor | 按键编辑器 |
| action (a binding; also where English still says "command" for one) | 动作 |
| changes of your own | 自己的更改 |
| clash | 冲突 |
| latch / latched | 锁定 / 已锁定 |
| letter (of a key) | 字母 |
| place (of a key) | 位置 |
| hold to confirm | 按住以确认 |

Named keys. Shift, Ctrl, Alt, Esc, Escape, Tab, Enter, F1–F12, Delete, Home,
End, Page Up, Page Down and Win stay Latin, as the keyboard prints them.

| English | Chinese |
|---|---|
| Space | 空格 |
| Backspace | 退格 |
| Arrow up / down / left / right | 上箭头 / 下箭头 / 左箭头 / 右箭头 |
| Numpad | 小键盘 |
| Left / Right / Middle button | 左键 / 右键 / 中键 |
| Wheel up / down | 滚轮向上 / 滚轮向下 |

## 0.9.3

- Enhanced Mode: 增强模式. The switch's revision is 修订号{n}.
- match rules, beside a 模组: 对战规则.
- Lighter far units: 更轻的远处单位. Simpler bodies far away. Off:
  远处单位保持完整画面。
- Unit size: 单位大小.
- Performance graph: 性能图.
- Play Any Game, the Single Player screen that starts any mission of a
  campaign: 任意任务选择, after 3.1c's Select Any Mission (选择任意任务). The menu is
  单人游戏. DRDEATH stays as written.
- A replay's free slot for the watcher: 可供观看的位置.

## 0.9.4

- Renderer: 渲染器. Its four choices, also in sentences: 软件, 硬件2D, 旧版3D
  (the turned view as 0.9.3 drew it) and 完整3D. A notice names the one it
  changed to in “”: 改用“硬件2D”. "a 3D renderer": 3D渲染器. "In 3D": 3D下.
- Graphics card: 显卡. Its choices: 自动, 节能, 高性能, as Windows names them.
- 3D camera, the switch that was Allow full 3D mode: 3D视角, as the pack's
  camera is 视角.
- The Graphics page's headings: 图形模式, 显示, 视角, 单位, 特效, 水面.
- Brain Lab: 大脑实验室, from the pack's 大脑 and 实验室. Library › Brains ›
  Open in Brain Lab: 在大脑实验室中打开.
- A seat there is 席位, a team 队伍 (`队伍{number}`, `无队伍`).

## 0.9.5

- Cursor size: 指针大小. The mouse cursor is the pack's word for
  Pointer: 鼠标指针. 100% stays as the row's choices show it.
- The window drawn on another graphics card: 显卡, as on the
  Graphics card row.

## Brain Lab's panels and editor

- A tick is the pack's 逻辑帧, in full everywhere: `逻辑帧{tick}` on the
  clock, Run to tick 运行至逻辑帧, Step one tick 步进一个逻辑帧, as Step a
  tick. 帧 alone stays the drawn frame.
- The panels: the seat bar 席位栏, the clock strip's buttons, the console
  控制台 and the timeline 时间线. Collapse 收起, Expand 展开; Drag to move
  拖动以移动, Drag to resize 拖动以调整大小.
- The seat bar's columns: 军队, 被拒, 指令 (a Lua instruction, never 命令,
  the unit order), 储备 (the bank), Lua内存.
- The console's filters: 输出, 调用, 命令, 被拒, 区段 (brain.section),
  随机数, 停止, 调试; 所有席位. The pause rows name the 调试 filter in “”.
- Run to tick's button Go: 前往, not 运行, the pack's Run. Paused 已暂停;
  Replaying to tick 正在重放至逻辑帧, as the match is played again, not a
  回放 from the Replays section.
- A brain's reload is 重新载入, as the game reloads its data: Reload brain
  重新载入大脑. A weapon's reload in the inspector is 装填.
- A brain takes a seat: 入座 (`大脑未能入座`); a seat a brain plays is
  由大脑执掌, as elsewhere in the pack.
- The unit inspector: Unit 单位, Owner 所属, Health 生命值, Built 建造进度,
  Position 位置, Stance 姿态, Flags 标志, Order queue 命令队列, Secondary
  queue 次要队列, Path 路径, Target 目标, Stockpile 库存, Orders given
  下达的命令, Script threads 脚本线程, Pieces 部件.
- A unit's flags are two to four hanzi each, joined by the engine's commas:
  存活, 濒死, 建筑, 武装, 机场, 不可选, 雷达光点, 被干扰, 隐形开启,
  隐形锁定, 已激活, 已隐形, 建造姿态, 忙碌, 场地开放, 清理场地, 被运载;
  a hidden piece 隐藏.
- The editor 编辑器. A block of Lua is 代码块: Fold block 折叠代码块, Unfold
  block 展开代码块, Unfold all 全部展开. The caret is 光标.
- A pause by `brain.debug.pause`: `已在逻辑帧{tick}由brain.debug.pause暂停`;
  Ignore pauses 忽略暂停. The Lua name stays as written.
- Workbench stays as written, the name of the `Brains/Workbench` folder:
  `{brain}在Workbench中的副本`.
- The keys are 大脑实验室 and the thing: 大脑实验室暂停, 大脑实验室面板,
  大脑实验室整张地图, 大脑实验室绘图, 大脑实验室编辑器; a seat's view is
  席位的视角. Their descriptions end with no 。, as the pack's others.
