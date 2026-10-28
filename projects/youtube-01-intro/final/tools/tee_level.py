"""OLDBOY's tee to one grey level across cuts (QA v2 #3): inside a hand-placed torso polygon, tee-band pixels (luma lo..hi)
are scaled by a gain; line art below 25 and lighter skin above hi stay as drawn (smooth ramps, no banding). Colour only.
Usage: tee_level.py <in> <out> gain lo hi x,y x,y x,y ..."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, out, gain, lo, hi = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
pts = [tuple(map(int, p.split(","))) for p in sys.argv[6:]]
im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(float)
m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(3))).astype(float) / 255
L = a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11
ss = lambda e0, e1, x: np.clip((x - e0) / (e1 - e0), 0, 1) ** 2 * (3 - 2 * np.clip((x - e0) / (e1 - e0), 0, 1))
w = ss(lo - 10, lo + 10, L) * (1 - ss(hi - 10, hi + 10, L)) * m  # how much each pixel is "tee"
f = 1 + (gain - 1) * w
Image.fromarray(np.clip(a * f[..., None], 0, 255).round().astype(np.uint8)).save(out)
print(out)
