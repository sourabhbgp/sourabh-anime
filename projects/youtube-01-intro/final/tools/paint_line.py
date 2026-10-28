"""Paint out a stray dark line lying on the plain grey wall (our own pixels): inside a box, dark neutral pixels
(L < 90, saturation < 25: line art on the wall, never his skin or shirt) are refilled from the plain wall around them.
Usage: paint_line.py <in> <out> x0,y0,x1,y1 | x1,y1,x2,y2,...(polygon) [...]"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
a = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float); L = a @ [0.3, 0.59, 0.11]; s = a.max(-1) - a.min(-1)
hole = np.zeros(L.shape, bool)
from PIL import ImageDraw
med = nd.median_filter(L, 25)
for b in sys.argv[3:]:
    v = list(map(int, b.split(",")))
    if len(v) == 4: v = [v[0], v[1], v[2], v[1], v[2], v[3], v[0], v[3]]
    pm = Image.new("L", (L.shape[1], L.shape[0]), 0); ImageDraw.Draw(pm).polygon(list(zip(v[::2], v[1::2])), fill=255)
    m = np.asarray(pm) > 0
    hole |= m & (L < med - 8) & (s < 25)          # the line and its soft edge
hole = nd.binary_dilation(hole, iterations=2) & (s < 25)
known = (~nd.binary_dilation(hole, iterations=2) & (s < 25) & (L > 90)).astype(float)
fill = a.copy(); done = ~hole
for sg in (3, 8, 20, 50):
    den = nd.gaussian_filter(known, sg); f = np.stack([nd.gaussian_filter(a[..., c] * known, sg) for c in range(3)], -1) / np.maximum(den, 1e-6)[..., None]
    ok = (den > 0.2) & ~done; fill[ok] = f[ok]; done |= ok
w = nd.gaussian_filter(hole.astype(float), 0.8)[..., None]
Image.fromarray(np.clip(a * (1 - w) + fill * w, 0, 255).round().astype(np.uint8)).save(sys.argv[2]); print(sys.argv[2], int(hole.sum()))
