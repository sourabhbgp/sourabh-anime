"""Finds the best integer offset (dx, dy) of an edit against its base by minimising the mean diff on a box outside the
changed region (the edit must sit on the base before only the changed box is pasted). Usage: align.py base edit x0 y0 x1 y1"""
import sys
import numpy as np
from PIL import Image
b = np.asarray(Image.open(sys.argv[1]).convert("L"), dtype=np.float32)
e = np.asarray(Image.open(sys.argv[2]).convert("L").resize((b.shape[1], b.shape[0]), Image.LANCZOS), dtype=np.float32)
x0, y0, x1, y1 = map(int, sys.argv[3:7])
best = None
for dy in range(-8, 9):
    for dx in range(-8, 9):
        d = np.abs(b[y0:y1, x0:x1] - e[y0 + dy:y1 + dy, x0 + dx:x1 + dx]).mean()
        if best is None or d < best[0]: best = (d, dx, dy)
print("diff %.2f dx %d dy %d" % best)
