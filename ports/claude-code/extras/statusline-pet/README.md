# Statusline pet (optional, in-pane)

A lightweight alternative to the desktop window: a **text/emoji** indicator that
lives **inside** the Claude Code pane via its `statusLine`.

It cannot show the real pixel sprite — Claude Code captures the statusline
script's stdout and strips terminal graphics escapes (Kitty/Sixel/iTerm), so the
in-pane surface is text-only. Trade-off: in-pane but emoji, vs. the desktop
window which shows the real animated aemeath in its own floating window.

It reads the same `state.json` the desktop pet uses, so the port's hooks drive it
too.

## Enable

Replace `<PORT_DIR>` with the absolute path to `ports/claude-code` and add to
`~/.claude/settings.json`:

```json
"statusLine": {
  "type": "command",
  "command": "python3 <PORT_DIR>/extras/statusline-pet/statusline.py",
  "refreshInterval": 3
}
```

Edit `LOOK` / `PET_NAME` at the top of `statusline.py` to change faces, colours,
or the name.
