#!/usr/bin/env python3
"""Split a sprite sheet into cells by its white gutters. cells.py SHEET OUTDIR [scale_to_w scale_to_h]"""
import sys, numpy as np
from PIL import Image
from pathlib import Path
im = Image.open(sys.argv[1]).convert("RGB"); a = np.asarray(im).astype(int)
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
def runs(white):
    segs, s = [], None
    for i, w in enumerate(white):
        if not w and s is None: s = i
        if w and s is not None: segs.append((s, i)); s = None
    if s is not None: segs.append((s, len(white)))
    return [x for x in segs if x[1] - x[0] > 40]
wc = (a.min(2) > 235).mean(0) > 0.9
wr = (a.min(2) > 235).mean(1) > 0.9
cols, rows = runs(wc), runs(wr)
print("cols", cols, "rows", rows)
k = 0
for r in rows:
    for c in cols:
        k += 1
        cell = im.crop((c[0], r[0], c[1], r[1]))
        if len(sys.argv) > 4: cell = cell.resize((int(sys.argv[3]), int(sys.argv[4])), Image.LANCZOS)
        cell.save(out / f"c{k:02d}.png")
