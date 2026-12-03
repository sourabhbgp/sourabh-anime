# Paste only a feathered region of NEW onto OLD after aligning NEW to OLD (integer shift search).
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
old_p, new_p, out_p = sys.argv[1:4]
x0,y0,x1,y1 = map(int, sys.argv[4].split(','))   # paste ellipse box (old coords)
feather = int(sys.argv[5]) if len(sys.argv) > 5 else 10
old = Image.open(old_p).convert('RGB'); new = Image.open(new_p).convert('RGB').resize(old.size, Image.LANCZOS)
A = np.asarray(old, dtype=np.float32); Bn = np.asarray(new, dtype=np.float32)
ax0, ay0, ax1, ay1 = x0-120, y0-120, x1+120, y1+60      # alignment window around the band
best = None
for dy in range(-10, 11):
    for dx in range(-10, 11):
        a = A[ay0:ay1, ax0:ax1]; b = Bn[ay0+dy:ay1+dy, ax0+dx:ax1+dx]
        e = np.abs(a-b).mean()
        if best is None or e < best[0]: best = (e, dx, dy)
e, dx, dy = best
print('shift', dx, dy, 'err', round(float(e), 2))
shifted = Image.fromarray(np.roll(np.roll(Bn, -dy, 0), -dx, 1).astype(np.uint8))
m = Image.new('L', old.size, 0); ImageDraw.Draw(m).ellipse((x0, y0, x1, y1), fill=255)
m = m.filter(ImageFilter.GaussianBlur(feather))
Image.composite(shifted, old, m).save(out_p)
