#!/usr/bin/env python3
"""Framing gate (Sourabh's rule: a character fills at most about half the frame, the room always shows,
camera push-ins on character panels end at or under 1.10x). Run before every render; exit 1 on a breach.

Checks every scale value tweened or set on a camera (.cam / panel / shot) element in video/compositions/*.html.
Inserts, chips, stickers and graphics may scale more: mark such a line with the comment `/* framing-ok */`.
Moving shots (a tilt or push over a single image larger than the frame, Sourabh 2026-10-12) may scale more: mark the
line `/* moving-shot */`. They are listed for a manual check: the character stays at most about half the frame at
every moment of the move (check the first, middle and last frame).

Usage: python3 scripts/check_framing.py projects/<reel> [max=1.10]
"""
import re, sys
from pathlib import Path
reel = Path(sys.argv[1]); cap = float(sys.argv[2]) if len(sys.argv) > 2 else 1.10
bad, moving = [], []
for f in sorted((reel / "video/compositions").glob("*.html")):
    for n, line in enumerate(f.read_text().splitlines(), 1):
        if "framing-ok" in line:
            continue
        if "moving-shot" in line:
            moving.append(f"{f.name}:{n}: {line.strip()[:110]}")
            continue
        if not re.search(r"\bcam|panel|shot|bgimg|kb\b|akb|bkb|ckb", line, re.I):
            continue
        for m in re.finditer(r"scale\s*[:=(]\s*([0-9.]+)", line):
            v = float(m.group(1))
            if v > cap + 1e-6:
                bad.append(f"{f.name}:{n}: scale {v} > {cap}: {line.strip()[:110]}")
if moving:
    print(f"moving shots to check by eye (character at most half the frame at first, middle, last frame): {len(moving)}")
    print("\n".join(moving))
if bad:
    print(f"FRAMING GATE FAILED ({len(bad)}): camera push-ins on character panels must end at or under {cap}x")
    print("\n".join(bad)); sys.exit(1)
print(f"framing gate: ok (all camera scales <= {cap})")
