"""Recolour one brown iris to his honey gold (the picture-left eye) when the local model draws two brown eyes on a small
face. Colour only: inside a small circle, brown iris pixels (not the black pupil/lines, not the white highlight, not the
brighter skin) get the gold hue; shading stays as drawn. Usage: eye_gold.py <in.png> <out.png> x y r [grey [brown]]   (grey: the iris is drawn grey; brown: make it his brown eye)"""
import sys, colorsys
import numpy as np
from PIL import Image
src, out, x, y, r = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
grey = len(sys.argv) > 6
brown = len(sys.argv) > 7 and sys.argv[7] == "brown"
gold2brown = "gold2brown" in sys.argv[6:]  # a gold iris that should be his brown eye  # the other eye: grey iris -> his plain brown
a = np.asarray(Image.open(src).convert("RGB")).astype(float) / 255
H, W, _ = a.shape
for j in range(max(0, y - r), min(H, y + r + 1)):
    for i in range(max(0, x - r), min(W, x + r + 1)):
        if (i - x) ** 2 + (j - y) ** 2 > r * r:
            continue
        h, s, v = colorsys.rgb_to_hsv(*a[j, i])
        if gold2brown:
            if 0.08 < h < 0.18 and s > 0.35 and v > 0.25:
                a[j, i] = colorsys.hsv_to_rgb(0.065, 0.6, v * 0.55)
            continue
        if (s < 0.3 and 0.2 < v < 0.8) if grey else (h <= 0.12 and s > 0.3 and 0.12 < v < 0.75):  # iris only
            a[j, i] = colorsys.hsv_to_rgb(0.07, 0.6, v * 0.75) if brown else colorsys.hsv_to_rgb(0.105, max(s, 0.85), min(1.0, v * 1.5))
Image.fromarray((a * 255).round().astype(np.uint8)).save(out)
print(out)
