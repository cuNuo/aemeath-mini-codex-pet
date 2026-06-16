# Aemeath · Claude Code 桌宠移植 🐾

把本仓库的 Codex 桌宠 **移植到 [Claude Code](https://www.claude.com/product/claude-code)**:
一只透明悬浮在桌面上的 **同一只 aemeath 像素角色**,随 Claude Code 的工作状态(执行工具 / 等待输入 / 完成 / 空闲)实时切换动作。

本移植**复用上游 `dist/spritesheet.png`**(同一张 8×9 精灵图),不重复任何素材,只新增代码。

![六个状态](assets/preview-states.png)

![桌面实拍(透明悬浮)](assets/preview-live.png)

---

## 为什么不是画在 Claude Code 终端里?

Codex 桌面端**自带**桌宠渲染器,丢素材即可显示。**Claude Code 没有**这种功能,而且**无法在自己的终端面板里渲染像素图**:

- 它唯一的面板内可视位是 `statusLine`,只能文字 + ANSI 颜色,且会**剥离 Kitty/Sixel/iTerm 等图形协议转义**;
- 多数终端(如 gnome-terminal/VTE)也不支持内联图片协议。

所以要忠实呈现**原版像素角色**,本移植**自带一个渲染器(PyQt5 桌面悬浮窗)**,并用 Claude Code 的 **hooks** 把状态喂给它。
(若只要面板内的文字/emoji 指示,见 `extras/statusline-pet/`。)

---

## 运行要求

- Linux + 图形界面(X11;需合成器做逐像素透明,GNOME/mutter 等自带)
- Python 3 + **PyQt5**(`sudo apt install python3-pyqt5`)
- Claude Code

> 精灵图直接复用上游 `dist/spritesheet.png`(PyQt5 不解码 webp,故用 PNG)。

---

## 快速开始

```bash
cd ports/claude-code

# 1) 把 hooks 合并进 ~/.claude/settings.json(自动备份、幂等、保留你已有的 hooks)
bash install.sh
#    然后重启 Claude Code

# 2) 启动桌宠
bash pet-start.sh
```

宠物出现在主屏右下角。**左键拖动**移动;**右键 → Quit** 或(点过窗口后)**Esc/Q** 退出。

手动测试某状态:`bash hooks/hook.sh review`

---

## 工作原理

```
Claude Code 生命周期事件 ──(hooks)──▶ hooks/hook.sh ──写──▶ state.json
                                                              │ 每 200ms 轮询
                                                              ▼
                                              pet.py (PyQt5 透明悬浮窗) 播放对应像素帧
```

### 状态映射

| Claude Code 事件 | 状态 | 动作 |
|---|---|---|
| `SessionStart` | `wave` | 👋 打招呼 |
| `UserPromptSubmit` / `PreToolUse` / `PostToolUse` | `run` | 🏃 干活中 |
| `Notification` | `waiting` | 👀 等待 |
| `Stop` / `SubagentStop` | `review` | ✨ 完成 |
| (超时回落) | `idle` | 😌 待机 |

精灵图行序沿用上游(`idle / running-right / running-left / waving / jumping / failed / waiting / running / review`)。`failed`、`jump` 已实现可用,但目前无 hook 触发(Claude Code 无"工具出错"事件),可手动触发或自行扩展。

---

## 目录(仅本移植新增,**不改动上游任何文件**)

```
ports/claude-code/
├── README.md
├── NOTICE.md
├── install.sh                     # 合并 hooks 进 ~/.claude/settings.json(备份+幂等)
├── pet.py                         # 桌宠主程序(PyQt5);默认复用 ../../dist/spritesheet.png
├── pet-start.sh                   # 启动器(防重复,日志 pet.log)
├── state.json                     # 运行时状态
├── assets/                        # 仅两张本移植的预览图
├── hooks/
│   ├── hook.sh                    # 各事件写状态
│   └── claude-settings.hooks.json # 手动合并参考片段
└── extras/statusline-pet/         # 可选:面板内 emoji 版(非像素图)
```

## 自定义

- **换角色**:在本目录放 `assets/spritesheet.png`(它会覆盖上游图),保持 8×9 / 192×208 网格;帧数/帧率见 `pet.py` 的 `STATE_TABLE`。
- 放大倍数 / 边距 / 轮询频率 / 状态超时:`pet.py` 顶部常量。
- 开会话自动启动:把 `pet-start.sh` 挂进 `SessionStart` hook(自带防重复)。

## 卸载

```bash
pkill -f "pet.py"
# 从 ~/.claude/settings.json 删掉本移植加的 hooks(install.sh 留有 settings.json.bak.* 备份可还原)
```

## 许可与署名

本移植代码以 MIT 提供(与上游一致)。像素美术与角色 **Aemeath(爱弥斯)** 归上游与原作者所有,详见上游 [`LICENSE`](../../LICENSE) 与 [`NOTICE.md`](../../NOTICE.md)。非商业爱好者作品。
