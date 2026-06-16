#!/usr/bin/env bash
# Claude Code hook -> write the pet's current state.
#
# Usage:  hook.sh <state>        e.g.  hook.sh run
# Writes <project-root>/state.json which pet.py polls and animates.
# Pure POSIX-ish bash, no node/jq, so it runs in any hook environment.
STATE="${1:-idle}"

# Project root = parent of the directory holding this script (works wherever
# the project is moved to).
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

printf '{"state":"%s","ts":%s}\n' "$STATE" "$(date +%s)" > "$ROOT/state.json"

# A hook must exit cleanly or it can block Claude Code.
exit 0
