#!/usr/bin/env bash
# Wire the pet into Claude Code by merging its hooks into ~/.claude/settings.json.
#
# - Backs up the existing settings.json first.
# - Idempotent: re-running does not create duplicate hook entries.
# - Preserves any hooks you already have for the same events.
# - Uses THIS project's absolute path, so it is correct wherever the project lives.
#
# Run it yourself (Claude Code will not modify your settings automatically):
#     bash install.sh
set -eu

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOOK="${ROOT}/hooks/hook.sh"
SETTINGS="${HOME}/.claude/settings.json"
PYTHON="$(command -v python3 || echo /usr/bin/python3)"

chmod +x "${ROOT}/hooks/hook.sh" "${ROOT}/pet-start.sh" 2>/dev/null || true

[ -f "${HOOK}" ] || { echo "ERROR: ${HOOK} not found." >&2; exit 1; }
mkdir -p "$(dirname "${SETTINGS}")"

HOOK_PATH="${HOOK}" SETTINGS_PATH="${SETTINGS}" "${PYTHON}" - <<'PY'
import json, os, shutil, time

hook = os.environ["HOOK_PATH"]
path = os.environ["SETTINGS_PATH"]

# state written by each Claude Code lifecycle event
events = {
    "SessionStart":     ("wave",    None),
    "UserPromptSubmit": ("run",     None),
    "PreToolUse":       ("run",     "*"),
    "PostToolUse":      ("run",     "*"),
    "Notification":     ("waiting", None),
    "Stop":             ("review",  None),
    "SubagentStop":     ("review",  None),
}

settings = {}
if os.path.isfile(path):
    try:
        with open(path) as fh:
            settings = json.load(fh) or {}
    except Exception as e:
        print("WARNING: could not parse existing settings.json (%s); starting fresh." % e)
        settings = {}
    # backup
    bak = "%s.bak.%d" % (path, int(time.time()))
    shutil.copyfile(path, bak)
    print("Backed up existing settings -> %s" % bak)

hooks = settings.setdefault("hooks", {})
added = 0
for event, (state, matcher) in events.items():
    cmd = "bash %s %s" % (hook, state)
    groups = hooks.setdefault(event, [])
    # already wired?  (any group containing our exact command)
    present = any(
        any(h.get("command") == cmd for h in g.get("hooks", []))
        for g in groups if isinstance(g, dict)
    )
    if present:
        continue
    entry = {"hooks": [{"type": "command", "command": cmd}]}
    if matcher is not None:
        entry["matcher"] = matcher
    groups.append(entry)
    added += 1

with open(path, "w") as fh:
    json.dump(settings, fh, ensure_ascii=False, indent=2)
    fh.write("\n")

print("Merged %d pet hook(s) into %s" % (added, path))
print("Restart Claude Code for the hooks to take effect.")
PY

echo
echo "Done. Next:"
echo "  1) Restart Claude Code (hooks load at startup)."
echo "  2) Start the pet:   bash \"${ROOT}/pet-start.sh\""
