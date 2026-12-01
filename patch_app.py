#!/usr/bin/env python3
"""Patch CleanPanel app.js: fix the country dropdown closing instantly on mobile.

Root cause: openDD() auto-focuses the dropdown search input. On mobile that
opens the virtual keyboard, which fires a window 'resize' (viewport height
shrinks) and the global resize handler calls closeDD() immediately.

Fix 1: only auto-focus the search input on non-touch devices.
Fix 2: only close the dropdown on resize when the window WIDTH changes
(keyboard open/close changes height, not width).
"""
import sys

PATH = "/opt/panel/web/app.js"

OLD_RESIZE = "window.addEventListener('resize', closeDD);"
NEW_RESIZE = (
    "let _ddW = window.innerWidth;\n"
    "window.addEventListener('resize', () => { if (window.innerWidth !== _ddW) { _ddW = window.innerWidth; closeDD(); } });"
)

OLD_FOCUS = "setTimeout(() => inp.focus(), 10);"
NEW_FOCUS = "if (!window.matchMedia('(pointer: coarse)').matches) setTimeout(() => inp.focus(), 10);"

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        src = f.read()
    orig = src
    if OLD_RESIZE in src:
        src = src.replace(OLD_RESIZE, NEW_RESIZE, 1)
        print("patched: resize handler (width-only)")
    else:
        print("WARN: resize handler pattern not found")
    if OLD_FOCUS in src:
        src = src.replace(OLD_FOCUS, NEW_FOCUS, 1)
        print("patched: search input autofocus (no touch)")
    else:
        print("WARN: autofocus pattern not found")
    if src != orig:
        with open(PATH, "w", encoding="utf-8") as f:
            f.write(src)
        print("app.js patched OK")
    else:
        print("no changes applied")
        sys.exit(1)

if __name__ == "__main__":
    main()
