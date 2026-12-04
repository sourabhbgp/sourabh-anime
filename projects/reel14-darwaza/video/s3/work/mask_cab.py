"""Cab (with him) cut out of S3-04a/04b: the difference to S3-04-plate, cleaned. Writes src/S3-04-cabmask.png."""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
from pathlib import Path
SRC = Path(__file__).resolve().parents[1] / "src"
pl = Image.open(SRC / "S3-04-plate-hd.png").convert("RGB")
W, H = pl.size
a = np.asarray(Image.open(SRC / "S3-04a-hd.png").convert("RGB").resize((W, H), Image.LANCZOS), np.float32)
p = np.asarray(pl, np.float32)
d = np.abs(a - p).max(2)
d = nd.gaussian_filter(d, 3)
m = d > 40
yy, xx = np.mgrid[0:H, 0:W]
box = (yy > 0.385 * H) & (yy < 0.885 * H) & (xx > 0.112 * W)
m &= box
m = nd.binary_closing(m, iterations=12)
m = nd.binary_fill_holes(m)
lab, n = nd.label(m); sz = nd.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sz)))
m = nd.binary_opening(m, iterations=4)
m = nd.binary_fill_holes(m) & box
# the hedge above the roof and left of the tail: keep only cab colours (white/grey body, black hair and trim)
hsv = np.asarray(Image.open(SRC / "S3-04a-hd.png").convert("RGB").resize((W, H), Image.LANCZOS).convert("HSV"), np.float32)
cabcol = (hsv[..., 1] < 70) | (hsv[..., 2] < 70)
edge = (yy < 0.43 * H) | (xx < 0.147 * W)
m &= ~edge | cabcol
m = nd.binary_opening(m, iterations=3)
lab, n = nd.label(m); sz = nd.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sz)))
m = nd.binary_fill_holes(m)
img = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
img.save(SRC / "S3-04-cabmask.png")
ys, xs = np.where(m); print("bbox", xs.min() / W, ys.min() / H, xs.max() / W, ys.max() / H, "area", m.mean())
