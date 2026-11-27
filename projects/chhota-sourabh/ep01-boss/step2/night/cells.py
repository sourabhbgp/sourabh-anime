"""cut a white-gutter grid into cells: cells.py grid.png outdir prefix"""
import sys, numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB"); a = np.asarray(im).astype(int)
white = a.min(axis=2) > 225
def runs(prof, n):
    m = prof > 0.9
    segs, i = [], 0
    while i < len(m):
        if not m[i]:
            j = i
            while j < len(m) and not m[j]: j += 1
            segs.append((i, j)); i = j
        else: i += 1
    segs = [s for s in segs if s[1] - s[0] > 40]
    return segs
cols = runs(white.mean(axis=0), 4); rows = runs(white.mean(axis=1), 4)
print(len(cols), len(rows))
k = 1
for r in rows:
    for c in cols:
        im.crop((c[0], r[0], c[1], r[1])).resize(((c[1]-c[0])*3, (r[1]-r[0])*3), Image.LANCZOS).save(f"{sys.argv[2]}/{sys.argv[3]}{k:02d}.png"); k += 1
