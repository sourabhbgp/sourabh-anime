"""The frozen world reflected in his eye is grey: inside the iris circle every pixel that is not his gold iris goes
grey (same frozen grade as grade_seg.py). Colour only. Usage: grey_reflection.py <in.png> <out.png> cx cy r [lid=x0,y0,x1,y1]  (lid: his lower eyelid line; skin below it stays)"""
import sys
import numpy as np
from PIL import Image, ImageFilter
src, out, cx, cy, r = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
im = Image.open(src).convert("RGB")
o = np.asarray(im).astype(float)
hsv = np.asarray(im.convert("HSV")).astype(float) / 255
H, W = hsv.shape[:2]
yy, xx = np.mgrid[:H, :W]
disc = (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r
gold = (hsv[..., 0] > 0.09) & (hsv[..., 0] < 0.18) & (hsv[..., 1] > 0.25) & (hsv[..., 2] > 0.45)
glint = (hsv[..., 2] > 0.93) & (hsv[..., 1] < 0.2)  # the white light glint on the iris stays as drawn
grey_mask = disc & ~gold & ~glint
for a in sys.argv[6:]:
    if a.startswith("lid="):
        x0, y0, x1, y1 = map(int, a[4:].split(","))
        seg = (xx >= x0) & (xx < x1)  # one straight piece of the lid; several lid= pieces make a curve
        grey_mask &= ~seg | (yy < y0 + (xx - x0) * (y1 - y0) / (x1 - x0))
m = np.asarray(Image.fromarray((grey_mask * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1.2))).astype(float)[..., None] / 255
g = (o[..., 0] * 0.3 + o[..., 1] * 0.59 + o[..., 2] * 0.11)[..., None]
grey = np.clip(g * 1.05, 0, 255)  # same lighter neutral grey as grade_seg.py
Image.fromarray(np.clip(o * (1 - m) + grey * m, 0, 255).astype(np.uint8)).save(out)
print(out)
