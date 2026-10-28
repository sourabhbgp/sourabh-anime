"""Turn-sheet drift: cut a 3x2 sheet into its 6 panels (auto gutters), measure the hair bounding box (black, hero side)
and the shoulder top per panel, write a strip. Usage: sheet_drift.py <sheet> <strip_out> [x0,y0,x1,y1 crop of the grid]"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
im = Image.open(sys.argv[1]).convert("RGB")
if len(sys.argv) > 3: im = im.crop(tuple(map(int, sys.argv[3].split(","))))
a = np.asarray(im).astype(float); L = a @ [0.3, 0.59, 0.11]; H, W = L.shape
white = (L > 240).astype(float)
cols = np.where(white.mean(0) > 0.9)[0]; rows = np.where(white.mean(1) > 0.9)[0]
def cuts(idx, n, size):
    groups = np.split(idx, np.where(np.diff(idx) > 1)[0] + 1) if len(idx) else []
    mids = [int(g.mean()) for g in groups if 0 < g.mean() < size - 1 and len(g) < size * 0.1]
    return mids if len(mids) == n - 1 else [size * k // n for k in range(1, n)]
cx = [0] + cuts(cols, 3, W) + [W]; cy = [0] + cuts(rows, 2, H) + [H]
panels = [(cx[c], cy[r], cx[c + 1], cy[r + 1]) for r in range(2) for c in range(3)]
pw = min(p[2] - p[0] for p in panels); ph = min(p[3] - p[1] for p in panels)
strip = Image.new("RGB", (pw * 6, ph)); hs = []
for i, (x0, y0, x1, y1) in enumerate(panels):
    p = a[y0:y0 + ph, x0:x0 + pw]; pl = p @ [0.3, 0.59, 0.11]
    hair = (pl < 40) & ((p.max(-1) - p.min(-1)) < 25); hair[:, int(pw * 0.6):] = False   # hero is on the left
    lab, n = nd.label(hair); sz = nd.sum(hair, lab, range(1, n + 1)); hair = lab == 1 + np.argmax(sz)
    ys, xs = np.where(hair); hs.append((xs.min(), ys.min(), xs.max(), ys.max()))
    strip.paste(Image.fromarray(p.astype(np.uint8)), (i * pw, 0))
strip.save(sys.argv[2])
w0 = hs[0][2] - hs[0][0]
for i, (x0, y0, x1, y1) in enumerate(hs):
    print(f"panel {i + 1}: hair box x {x0}-{x1} y {y0}-{y1}  w {x1 - x0} h {y1 - y0}  (w vs panel 1: {100 * (x1 - x0) / w0:.0f}%)  "
          f"centre dx {((x0 + x1) - (hs[0][0] + hs[0][2])) / 2:+.0f}px")
print("panel size", pw, ph)
