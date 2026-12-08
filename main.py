#!/usr/bin/env python3
"""Best AI Shorts Formula entry writer (stdlib only).

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os

ENTRY = (
    '0-2s alarm 06:00 fullscreen, VO "AI farmed as I slept'
    "\u2014balance moved?\" Caps word-by-word bold white, yellow "
    "$/times, low. 02:00 stake, 03:30 swap, 05:00 claim, RE-HOOK "
    'FAIL 1 tx reverted, balance now\u2014"Tomorrow: did it recover?" '
    "CapCut+11Labs+Runway 1.0x, 9:16 30fps. Locks repeat"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
