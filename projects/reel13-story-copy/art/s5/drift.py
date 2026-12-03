"""Measures the shift of an edit against its base on regions that should not change. drift.py a.png b.png x0,y0,x1,y1 ..."""
import sys, numpy as np
from PIL import Image
g = lambda p: np.asarray(Image.open(p).convert("L").resize((470, 836)), dtype=float)
a, b = g(sys.argv[1]), g(sys.argv[2])
for bx in sys.argv[3:]:
    x0, y0, x1, y1 = [int(v) // 2 for v in bx.split(",")]
    A = a[y0:y1, x0:x1]; best = None
    for dy in range(-15, 16):
        for dx in range(-15, 16):
            e = np.abs(A - np.roll(np.roll(b, dy, 0), dx, 1)[y0:y1, x0:x1]).mean()
            if best is None or e < best[0]: best = (round(e, 2), dx * 2, dy * 2)
    print(bx, "best(err,dx,dy)=", best, "err at 0:", round(np.abs(A - b[y0:y1, x0:x1]).mean(), 2))
