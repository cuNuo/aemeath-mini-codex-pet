#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Desktop floating pet (Claude edition) for Linux / X11 + PyQt5.

A frameless, always-on-top, per-pixel-transparent window that renders the
original aemeath pixel character frame-by-frame and switches animations based
on a state file (<project>/state.json) written by the Claude Code hooks.

Design notes / production version:
  * Winner base was _cand/pet_2.py (shared union bounding box -> zero inter-frame
    jitter while preserving the original intra-animation motion).
  * Fixes merged from the adversarial review:
      - Add WA_ShowWithoutActivating so the window never steals terminal focus
        on launch (spec: 不抢终端焦点) while keeping StrongFocus so Esc/Q work
        after the user clicks/drags it.
      - State polling now distinguishes a *transient* read error (file half
        written / mid-write truncation / brief IO error) from a genuinely
        missing/invalid file. On a transient error we HOLD the last good state
        instead of flickering to idle for one tick (spec: 写到一半,要容错).
  * Pure PyQt5 + stdlib. Reads only the PNG spritesheet and state.json.
    No services, no network. Errors go to stderr; never crashes.

Run:  python3 pet.py
"""

import os
import sys
import json
import time
import signal
import traceback

try:
    from PyQt5 import QtCore, QtGui, QtWidgets
    from PyQt5.QtCore import Qt
except Exception as exc:  # pragma: no cover
    sys.stderr.write("FATAL: PyQt5 is required but could not be imported: %s\n" % exc)
    sys.exit(1)


# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #
# Resolve everything relative to this file so the port can live anywhere.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_PATH = os.path.join(BASE_DIR, "state.json")


def _resolve_sprite():
    """Find the 8x9 spritesheet PNG.

    This port lives at <repo>/ports/claude-code/, so by default it reuses the
    upstream sheet at <repo>/dist/spritesheet.png (no duplicated asset). A local
    assets/spritesheet.png overrides it if present (e.g. a custom character).
    """
    candidates = [
        os.path.join(BASE_DIR, "assets", "spritesheet.png"),
        os.path.normpath(os.path.join(BASE_DIR, "..", "..", "dist", "spritesheet.png")),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    return candidates[0]  # report the expected local path in the error


SPRITE_PATH = _resolve_sprite()

FRAME_W = 192
FRAME_H = 208
COLS = 8
ROWS = 9

SCALE = 2                  # integer nearest-neighbour upscale (crisp pixels)
SCREEN_MARGIN = 24         # margin from screen edge (bottom-right placement)
POLL_MS = 200              # how often to poll the state file

# state -> (row, frame_count, fps)
STATE_TABLE = {
    "idle":      (0, 6, 5),
    "run-right": (1, 8, 10),
    "run-left":  (2, 8, 10),
    "wave":      (3, 4, 7),
    "jump":      (4, 5, 10),
    "failed":    (5, 8, 8),
    "waiting":   (6, 6, 4),
    "run":       (7, 6, 10),
    "review":    (8, 6, 8),
}

# Instantaneous states fall back to idle after a timeout (seconds).
INSTANT_TIMEOUT = {
    "wave": 6,
    "review": 10,
    "failed": 10,
    "jump": 4,
}
# Longer-lived states expire after this many seconds -> idle.
PERSISTENT_TIMEOUT = 120  # applies to run / waiting

DEFAULT_STATE = "idle"

# Sentinels for the state reader.
HOLD = object()     # transient read error -> keep current animation state
MISSING = object()  # file absent / empty content -> use default (idle)


def eprint(*args):
    sys.stderr.write(" ".join(str(a) for a in args) + "\n")
    sys.stderr.flush()


# --------------------------------------------------------------------------- #
# Sprite handling
# --------------------------------------------------------------------------- #
class SpriteStore:
    """Loads the spritesheet and slices it into per-state QPixmap frames.

    All frames are cropped to one *shared* union content bounding box (computed
    across every frame of every state), so the character keeps a consistent
    size/position and the original per-frame motion offsets are preserved
    (no jitter, no lost jump arc). Each frame is then upscaled by an integer
    factor with nearest-neighbour (FastTransformation) for crisp pixel art.
    """

    def __init__(self, path, scale):
        self.scale = max(1, int(scale))
        self.frames = {}      # state -> list[QPixmap]
        self.max_size = QtCore.QSize(FRAME_W * self.scale, FRAME_H * self.scale)
        self._load(path)

    def _load(self, path):
        if not os.path.isfile(path):
            eprint("ERROR: spritesheet not found: %s" % path)
            return
        sheet = QtGui.QPixmap(path)
        if sheet.isNull():
            eprint("ERROR: failed to decode spritesheet (QPixmap null): %s" % path)
            return
        if sheet.width() < COLS * FRAME_W or sheet.height() < ROWS * FRAME_H:
            eprint("WARNING: spritesheet smaller than expected (%dx%d)" %
                   (sheet.width(), sheet.height()))

        # First pass: slice every frame and accumulate a shared union bbox.
        raw_by_state = {}
        union = None
        for state, (row, count, _fps) in STATE_TABLE.items():
            raws = []
            for col in range(count):
                x = col * FRAME_W
                y = row * FRAME_H
                if x + FRAME_W > sheet.width() or y + FRAME_H > sheet.height():
                    continue
                frame = sheet.copy(x, y, FRAME_W, FRAME_H)
                raws.append(frame)
                bbox = self._content_bbox(frame.toImage())
                if bbox is not None:
                    union = bbox if union is None else union.united(bbox)
            if not raws:
                raws.append(sheet.copy(0, 0, FRAME_W, FRAME_H))
            raw_by_state[state] = raws

        if union is None or union.isEmpty():
            union = QtCore.QRect(0, 0, FRAME_W, FRAME_H)

        # Small padding around the union box, clamped to frame bounds.
        pad = 2
        union = union.adjusted(-pad, -pad, pad, pad)
        union = union.intersected(QtCore.QRect(0, 0, FRAME_W, FRAME_H))

        self.max_size = QtCore.QSize(union.width() * self.scale,
                                     union.height() * self.scale)

        # Second pass: crop every frame to the shared box and upscale crisply.
        for state, raws in raw_by_state.items():
            out = []
            for frame in raws:
                cropped = frame.copy(union)
                scaled = cropped.scaled(
                    cropped.width() * self.scale,
                    cropped.height() * self.scale,
                    Qt.IgnoreAspectRatio,
                    Qt.FastTransformation,  # nearest neighbour -> crisp pixels
                )
                out.append(scaled)
            self.frames[state] = out

    @staticmethod
    def _content_bbox(img):
        """Bounding rect of non-transparent pixels in a QImage, or None.

        Fast path: scan the ARGB32 byte buffer one row at a time, using bytes
        slicing/count on the alpha channel. Pure stdlib (no numpy).
        """
        if img is None or img.isNull():
            return None
        img = img.convertToFormat(QtGui.QImage.Format_ARGB32)
        w, h = img.width(), img.height()
        if w <= 0 or h <= 0:
            return None
        bpl = img.bytesPerLine()
        ptr = img.constBits()
        try:
            nbytes = img.sizeInBytes()
        except AttributeError:  # older PyQt5
            nbytes = img.byteCount()
        ptr.setsize(nbytes)
        buf = bytes(ptr)

        minx, miny, maxx, maxy = w, -1, -1, -1
        for y in range(h):
            base = y * bpl
            # ARGB32 little-endian -> alpha byte is at pixel offset +3.
            alpha = buf[base + 3: base + 3 + w * 4: 4]
            # Quickly skip fully-transparent rows.
            if not alpha or alpha.count(0) == len(alpha):
                continue
            if miny < 0:
                miny = y
            maxy = y
            # Leftmost / rightmost opaque pixel in this row.
            first = next(i for i, a in enumerate(alpha) if a)
            last = len(alpha) - 1 - next(i for i, a in enumerate(reversed(alpha)) if a)
            if first < minx:
                minx = first
            if last > maxx:
                maxx = last

        if maxx < 0 or maxy < 0:
            return None
        return QtCore.QRect(minx, miny, maxx - minx + 1, maxy - miny + 1)

    def get(self, state):
        if state in self.frames and self.frames[state]:
            return self.frames[state]
        return self.frames.get(DEFAULT_STATE) or []

    def ok(self):
        return bool(self.frames.get(DEFAULT_STATE))


# --------------------------------------------------------------------------- #
# State resolution
# --------------------------------------------------------------------------- #
def read_state(path):
    """Read state.json defensively.

    Returns one of:
      * (state_str, ts_or_None) on a successful parse
      * MISSING  when the file is genuinely absent (use default state)
      * HOLD     on a transient error (mid-write truncation / partial JSON /
                 brief IO error) -> caller should keep the current state
    """
    try:
        with open(path, "r") as fh:
            data = fh.read()
    except FileNotFoundError:
        return MISSING
    except OSError:
        return HOLD
    except Exception:
        return HOLD

    if not data.strip():
        # Truncated/empty: almost certainly a mid-write snapshot.
        return HOLD

    try:
        obj = json.loads(data)
    except ValueError:
        # Half-written JSON -> transient, keep current state.
        return HOLD
    except Exception:
        return HOLD

    if not isinstance(obj, dict):
        return MISSING

    state = obj.get("state")
    if not isinstance(state, str):
        return MISSING

    ts = obj.get("ts")
    try:
        ts = float(ts)
    except (TypeError, ValueError):
        ts = None
    return (state, ts)


def resolve_state(raw_state, ts, now):
    """Apply decay rules and return an effective animation state."""
    if raw_state is None or raw_state not in STATE_TABLE:
        return DEFAULT_STATE

    age = None
    if ts is not None:
        age = now - ts
        if age < 0:
            age = 0

    # Instantaneous actions: fall back to idle after their timeout, and also
    # if we cannot tell their age (no/invalid ts) -> treat as expired.
    if raw_state in INSTANT_TIMEOUT:
        if age is None or age > INSTANT_TIMEOUT[raw_state]:
            return DEFAULT_STATE
        return raw_state

    # run / waiting expire after PERSISTENT_TIMEOUT.
    if raw_state in ("run", "waiting"):
        if age is not None and age > PERSISTENT_TIMEOUT:
            return DEFAULT_STATE
        return raw_state

    # idle and any other recognised persistent state pass through.
    return raw_state


# --------------------------------------------------------------------------- #
# Pet widget
# --------------------------------------------------------------------------- #
class Pet(QtWidgets.QWidget):
    def __init__(self, store):
        super().__init__(None)
        self.store = store

        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WA_NoSystemBackground, True)
        # Show without grabbing keyboard focus from the terminal (spec).
        self.setAttribute(Qt.WA_ShowWithoutActivating, True)
        self.setWindowTitle("Claude Pet")
        # StrongFocus so Esc/Q work once the user clicks/drags the pet.
        self.setFocusPolicy(Qt.StrongFocus)

        size = store.max_size
        if not size.isValid() or size.isEmpty():
            size = QtCore.QSize(FRAME_W * store.scale, FRAME_H * store.scale)
        self.setFixedSize(size)

        # animation state
        self.current_state = DEFAULT_STATE
        self.frame_index = 0
        self._drag_offset = None

        # label that draws the current frame, centred
        self.label = QtWidgets.QLabel(self)
        self.label.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setGeometry(0, 0, size.width(), size.height())

        # timers (all on the GUI thread)
        self.anim_timer = QtCore.QTimer(self)
        self.anim_timer.timeout.connect(self._advance_frame)

        self.poll_timer = QtCore.QTimer(self)
        self.poll_timer.timeout.connect(self._poll_state)
        self.poll_timer.start(POLL_MS)

        self._apply_state(DEFAULT_STATE, force=True)
        self._poll_state()
        self._place_bottom_right()

    # ---- placement -------------------------------------------------------- #
    def _place_bottom_right(self):
        screen = QtWidgets.QApplication.primaryScreen()
        if screen is None:
            return
        geo = screen.availableGeometry()
        x = geo.right() - self.width() - SCREEN_MARGIN
        y = geo.bottom() - self.height() - SCREEN_MARGIN
        self.move(max(geo.left(), x), max(geo.top(), y))

    # ---- animation -------------------------------------------------------- #
    def _apply_state(self, state, force=False):
        if state == self.current_state and not force:
            return
        self.current_state = state
        self.frame_index = 0
        _row, _count, fps = STATE_TABLE.get(state, STATE_TABLE[DEFAULT_STATE])
        fps = max(1, int(fps))
        self.anim_timer.stop()
        self.anim_timer.start(int(1000 / fps))
        self._render_frame()

    def _advance_frame(self):
        frames = self.store.get(self.current_state)
        if not frames:
            return
        self.frame_index = (self.frame_index + 1) % len(frames)
        self._render_frame()

    def _render_frame(self):
        frames = self.store.get(self.current_state)
        if not frames:
            self.label.clear()
            return
        if self.frame_index >= len(frames):
            self.frame_index = 0
        self.label.setPixmap(frames[self.frame_index])

    # ---- polling ---------------------------------------------------------- #
    def _poll_state(self):
        try:
            result = read_state(STATE_PATH)
        except Exception:
            return  # never crash; keep current state
        if result is HOLD:
            # Transient read error (mid-write etc.) -> keep current state.
            return
        if result is MISSING:
            effective = DEFAULT_STATE
        else:
            raw, ts = result
            effective = resolve_state(raw, ts, time.time())
        self._apply_state(effective)

    # ---- interaction ------------------------------------------------------ #
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_offset = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
        else:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._drag_offset is not None and (event.buttons() & Qt.LeftButton):
            self.move(event.globalPos() - self._drag_offset)
            event.accept()
        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_offset = None
            event.accept()
        else:
            super().mouseReleaseEvent(event)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Escape, Qt.Key_Q):
            QtWidgets.QApplication.quit()
        else:
            super().keyPressEvent(event)

    def contextMenuEvent(self, event):
        menu = QtWidgets.QMenu(self)
        quit_action = menu.addAction("Quit")
        chosen = menu.exec_(event.globalPos())
        if chosen == quit_action:
            QtWidgets.QApplication.quit()


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #
def main():
    # We do our own integer nearest-neighbour upscaling; do NOT let Qt smooth-
    # rescale the window on HiDPI displays (would re-blur the pixel art).
    try:
        QtWidgets.QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, False)
    except Exception:
        pass

    app = QtWidgets.QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(True)

    store = SpriteStore(SPRITE_PATH, SCALE)
    if not store.ok():
        eprint("ERROR: no usable sprite frames loaded; the pet may be invisible.")
        # Continue anyway so the process does not crash.

    pet = Pet(store)
    pet.show()
    pet.raise_()

    # Allow Ctrl+C from a terminal to terminate cleanly. Keep the Qt event
    # loop responsive to SIGINT/SIGTERM via a periodic no-op timer.
    try:
        signal.signal(signal.SIGINT, signal.SIG_DFL)
        signal.signal(signal.SIGTERM, signal.SIG_DFL)
    except Exception:
        pass
    _wake = QtCore.QTimer()
    _wake.start(300)
    _wake.timeout.connect(lambda: None)

    sys.exit(app.exec_())


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
