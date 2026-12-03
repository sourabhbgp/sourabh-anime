"""Registers an edit on its base frame: finds the integer shift (within +-R px) that best aligns the edit to the base
OUTSIDE the change box, then takes only the box (feathered) from the shifted edit; every other pixel is the base's.
Usage: register.py <base.png> <edit.png> <out.png> x0 y0 x1 y1 [feather=14] [R=16]"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
a, b, out = sys.argv[1:4]; x0, y0, x1, y1 = map(int, sys.argv[4:8])
fe = int(sys.argv[8]) if len(sys.argv) > 8 else 14; R = int(sys.argv[9]) if len(sys.argv) > 9 else 16
A = Image.open(a).convert("RGB"); B = Image.open(b).convert("RGB").resize(A.size)
ga = np.asarray(A.convert("L"), float); gb = np.asarray(B.convert("L"), float)
# ring = band of 60 px around the box (unchanged area near the change) used to align
ring = np.zeros(ga.shape, bool)
ring[max(0, y0-60):y1+60, max(0, x0-60):x1+60] = True; ring[y0:y1, x0:x1] = False
ring[:R] = ring[-R:] = False; ring[:, :R] = ring[:, -R:] = False
best = None
for dy in range(-R, R+1, 2):
    for dx in range(-R, R+1, 2):
        s = np.roll(np.roll(gb, dy, 0), dx, 1); e = np.abs(s - ga)[ring].mean()
        if best is None or e < best[0]: best = (e, dx, dy)
e0, bx, by = best
for dy in range(by-1, by+2):
    for dx in range(bx-1, bx+2):
        s = np.roll(np.roll(gb, dy, 0), dx, 1); e = np.abs(s - ga)[ring].mean()
        if e < best[0]: best = (e, dx, dy)
e, dx, dy = best
Bs = Image.fromarray(np.roll(np.roll(np.asarray(B), dy, 0), dx, 1))
m = Image.new("L", A.size, 0); ImageDraw.Draw(m).rectangle((x0, y0, x1, y1), fill=255)
m = m.filter(ImageFilter.GaussianBlur(fe))
Image.composite(Bs, A, m).save(out)
print(f"ok {out} shift dx={dx} dy={dy} ring err {e:.1f}")
