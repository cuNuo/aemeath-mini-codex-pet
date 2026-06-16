# Notice & attribution (Claude Code port)

This subdirectory is a fan-made port of this repository's Codex pet to
[Claude Code](https://www.claude.com/product/claude-code).

- **Artwork & character**: it reuses the repository's own `dist/spritesheet.png`
  (the character **Aemeath / 爱弥斯**). All art rights remain as stated in the
  repository root [`LICENSE`](../../LICENSE) and [`NOTICE.md`](../../NOTICE.md).
  No new artwork is added by this port.
- **Port code** (`pet.py`, `*.sh`, `extras/`): MIT, consistent with the upstream
  license.

Claude Code has no native pet renderer (unlike the Codex desktop app), so this
port supplies its own PyQt5 desktop window and drives it from Claude Code hooks.
See `README.md` for details. Non-commercial hobby work.
