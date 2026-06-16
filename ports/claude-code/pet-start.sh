#!/usr/bin/env bash
# Launch the Claude desktop pet (PyQt5) on the X11 display.
# - Resolves paths relative to this script (project is relocatable).
# - Sets DISPLAY (default :1) if not already set.
# - Refuses to start a second copy if one is already running.
# - Runs detached, logging to <project-root>/pet.log.
set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PET_PY="${ROOT}/pet.py"
LOG="${ROOT}/pet.log"
PYTHON="$(command -v python3 || echo /usr/bin/python3)"

export DISPLAY="${DISPLAY:-:1}"

if [ ! -f "${PET_PY}" ]; then
    echo "ERROR: ${PET_PY} not found." >&2
    exit 1
fi

# Already running?  (match the python interpreter running THIS pet.py)
if pgrep -f "[p]ython3?.*${PET_PY}" >/dev/null 2>&1; then
    echo "pet already running (DISPLAY=${DISPLAY}); not starting another." >&2
    exit 0
fi

echo "--- pet starting $(date -Is) (DISPLAY=${DISPLAY}) ---" >>"${LOG}"
nohup "${PYTHON}" "${PET_PY}" >>"${LOG}" 2>&1 &
PID=$!
disown "${PID}" 2>/dev/null || true
echo "pet started pid=${PID} (DISPLAY=${DISPLAY}), log: ${LOG}"
exit 0
