#!/usr/bin/env python3
"""Framing gate (Sourabh's rule: a character fills at most about half the frame, the room always shows,
camera push-ins on character panels end at or under 1.10x). Run before every render; exit 1 on a breach.

Checks every scale value tweened or set on a camera (.cam / panel / shot) element in video/compositions/*.html.
Inserts, chips, stickers and graphics may scale more: mark such a line with the comment `/* framing-ok */`.

Usage: python3 scripts/check_framing.py projects/<reel> [max=1.10]
"""
import re, sys
from pathlib import Path
reel = Path(sys.argv[1]); cap = float(sys.argv[2]) if len(sys.argv) > 2 else 1.10
bad = []
for f in sorted((reel / "video/compositions").glob("*.html")):
    for n, line in enumerate(f.read_text().splitlines(), 1):
        if "framing-ok" in line:
            continue
        if not re.search(r"\bcam|panel|shot|bgimg|kb\b|akb|bkb|ckb", line, re.I):
            continue
        for m in re.finditer(r"scale\s*[:=(]\s*([0-9.]+)", line):
            v = float(m.group(1))
            if v > cap + 1e-6:
                bad.append(f"{f.name}:{n}: scale {v} > {cap}: {line.strip()[:110]}")
if bad:
    print(f"FRAMING GATE FAILED ({len(bad)}): camera push-ins on character panels must end at or under {cap}x")
    print("\n".join(bad)); sys.exit(1)
print(f"framing gate: ok (all camera scales <= {cap})")
