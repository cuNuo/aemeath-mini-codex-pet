#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claude Code statusLine 宠物 —— 在对话底部显示一个随 agent 状态变化的小宠物。
- 状态来自本移植的 state.json（由 hooks/hook.sh 在各生命周期事件写入）
- Claude Code 把会话信息以 JSON 从 stdin 传入（model / workspace 等）
- 输出一行文本（statusLine 只能文字 + ANSI 颜色，不能画图）
"""
import sys, os, json, time

HOME = os.path.expanduser("~")
# state.json lives at the project root (two levels up: extras/statusline-pet/).
STATE_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "state.json"
)
STATE_FILE = os.path.normpath(STATE_FILE)
PET_NAME = "爱弥斯"

# 瞬时状态：写入后超过 N 秒就回落到 idle（statusLine 刷新较慢，给长一点）
TRANSIENT = {"wave": 6, "review": 10, "failed": 10, "jump": 4}
# "干活/等待"类状态若长时间没新事件，视为过期 -> idle
STALE = 120

# 每个状态 -> (emoji, 中文标签, ANSI 颜色码)
LOOK = {
    "idle":    ("(˘ω˘)", "打盹", "90"),   # 灰
    "run":     ("(>ω<)", "干活中", "36"),  # 青
    "waiting": ("(・_・?)", "等你", "33"),  # 黄
    "review":  ("(๑˃ᴗ˂)", "搞定", "32"),   # 绿
    "wave":    ("(^o^)/", "来啦", "35"),    # 品红
    "failed":  ("(×﹏×)", "出错了", "31"),  # 红
    "jump":    ("\\(^o^)/", "耶", "32"),    # 绿
}
DIM, RESET = "\033[2m", "\033[0m"


def read_state():
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            d = json.load(f)
        return str(d.get("state", "idle")), int(d.get("ts", 0))
    except Exception:
        return "idle", 0


def effective(state, ts):
    """套用瞬时/过期回落逻辑，得到真正要显示的状态。"""
    age = time.time() - ts if ts else 1e9
    if state in TRANSIENT:
        return state if age < TRANSIENT[state] else "idle"
    if state in ("run", "waiting"):
        return state if age < STALE else "idle"
    return state if state in LOOK else "idle"


def read_session():
    """解析 Claude Code 从 stdin 传来的会话 JSON（失败则返回空）。"""
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def short_dir(sess):
    d = (sess.get("workspace") or {}).get("current_dir") or sess.get("cwd") or os.getcwd()
    if d.startswith(HOME):
        d = "~" + d[len(HOME):]
    return d


def model_name(sess):
    m = sess.get("model") or {}
    return m.get("display_name") or m.get("id") or "Claude"


def main():
    sess = read_session()
    state, ts = read_state()
    st = effective(state, ts)
    face, label, color = LOOK.get(st, LOOK["idle"])

    pet = f"\033[{color}m🐾{PET_NAME} {face} {label}{RESET}"
    meta = f"{DIM}{model_name(sess)} · {short_dir(sess)}{RESET}"
    sys.stdout.write(f"{pet}  {DIM}│{RESET}  {meta}")


if __name__ == "__main__":
    main()
