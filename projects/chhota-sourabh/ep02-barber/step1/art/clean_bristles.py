#!/usr/bin/env python3
"""v3: remove the black hair flecks from the shaving brush's white bristle dome (local, the brush only).
Dome = near-white pixels in a box round the brush, holes filled row by row and column by column, shrunk so the
outline stays. Dark pixels inside it (plus a 2 px fringe) are filled by diffusion from the white around them.
Usage: clean_bristles.py in.png out.png x0 y0 x1 y1   (box in pixels round the bristles)"""
import sys
import numpy as np
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(int, sys.argv[3:7])
im = np.asarray(Image.open(src).convert("RGB")).astype(np.float64)
c = im[y0:y1, x0:x1].copy()
r, g, b = c[..., 0], c[..., 1], c[..., 2]
white = (r > 215) & (g > 205) & (b > 220)
h, w = white.shape
rows = np.zeros_like(white)
cols = np.zeros_like(white)
for y in range(h):
    xs = np.nonzero(white[y])[0]
    if len(xs) > 8:
        rows[y, xs[0]:xs[-1] + 1] = True
for x in range(w):
    ys = np.nonzero(white[:, x])[0]
    if len(ys) > 8:
        cols[ys[0]:ys[-1] + 1, x] = True
dome = rows & cols


def erode(m, k):
    m = m.copy()
    for _ in range(k):
        n = m.copy()
        n[1:] &= m[:-1]; n[:-1] &= m[1:]; n[:, 1:] &= m[:, :-1]; n[:, :-1] &= m[:, 1:]
        m = n
    return m


def dilate(m, k):
    m = m.copy()
    for _ in range(k):
        n = m.copy()
        n[1:] |= m[:-1]; n[:-1] |= m[1:]; n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]
        m = n
    return m


inner = erode(dome, 4)
lum = 0.3 * r + 0.59 * g + 0.11 * b
dark = (lum < 130) & inner
hole = (dilate(dark, 3) | (dilate(dark, 6) & (lum < 228))) & erode(dome, 2)
print(f"dome {dome.sum()} px, flecks {dark.sum()} px, filled {hole.sum()} px")
out = c.copy()
out[hole] = np.array([245, 240, 247.0])
for _ in range(400):
    p = np.pad(out, ((1, 1), (1, 1), (0, 0)), mode="edge")
    avg = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
    out[hole] = avg[hole]
im[y0:y1, x0:x1] = out
Image.fromarray(im.round().clip(0, 255).astype(np.uint8)).save(dst)
np.save(dst + ".mask.npy", hole)
