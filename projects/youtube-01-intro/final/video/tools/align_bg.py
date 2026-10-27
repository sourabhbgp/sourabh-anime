"""Align bg-kitchen-wide.png to the exact part 1 panel placement (scale 0.5625, left 656.25).
The extended background's centre is the s5k panel stretched about 1.67% horizontally around x=1005
(measured: content offset -5.75 px at x=660, +4.0 px at x=1230, 0 at about 1005; no vertical offset).
So the panel stays exact and the background is remapped (piecewise linear in x only, no new pixels drawn):
  centre [656.25, 1263.75]: src = x + (x - 1005) * K
  left  [0, 656.25]       : 0 -> 0, 656.25 -> its centre value
  right [1263.75, 1920]   : its centre value -> 1920
Usage: align_bg.py in.png out.png [K C [x0-x1]]   (defaults: kitchen K=1/60, C=1005; stove close-up: K=0.01182, C=1020)
"""
import sys
from PIL import Image
K = float(sys.argv[3]) if len(sys.argv) > 3 else 1 / 60.0
C0 = float(sys.argv[4]) if len(sys.argv) > 4 else 1005.0
src = Image.open(sys.argv[1]).convert("RGB"); W, H = src.size
c = lambda x: x + (x - C0) * K
L, R = 656.25, 1263.75
out = Image.new("RGB", (W, H))
def band(x0, x1, a, b):  # output columns [x0,x1) take src = a*x + b
    w = x1 - x0
    t = src.transform((w, H), Image.AFFINE, (a, 0, a * x0 + b, 0, 1, 0), resample=Image.BICUBIC)
    out.paste(t, (x0, 0))
aL = c(L) / L; band(0, 656, aL, 0)
band(656, 1264, 1 + K, -C0 * K)
aR = (W - c(R)) / (W - R); band(1264, W, aR, c(R) - aR * R)
# optional argv[5] "x0-x1": a thin light line baked into the extension's join (stove bg: x 1262-1264 after the remap,
# right where the panel feather ends) is replaced by a linear blend of the columns either side (nothing drawn)
if len(sys.argv) > 5:
    x0, x1 = map(int, sys.argv[5].split("-")); px = out.load()
    for y in range(H):
        a, b = px[x0 - 1, y], px[x1 + 1, y]
        for x in range(x0, x1 + 1):
            t = (x - x0 + 1) / (x1 - x0 + 2)
            px[x, y] = tuple(round(a[i] * (1 - t) + b[i] * t) for i in range(3))
out.save(sys.argv[2])
