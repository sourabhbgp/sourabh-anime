#!/usr/bin/env python3
"""v3: take a Codex edit only inside one region of the original frame (the counter, or the arm), so nothing else in
the frame changes. Region = a box; inside it, the pixels where the edit differs (diff > T), grown and feathered.
Rows below `full_y` (fraction) inside the box are taken whole (a flat counter strip).
Usage: region_paste.py orig.png edit.png out.png x0 y0 x1 y1 [full_y]   (box as fractions of width/height)"""
import sys
import numpy as np
from PIL import Image, ImageFilter

o = Image.open(sys.argv[1]).convert("RGB")
e = Image.open(sys.argv[2]).convert("RGB").resize(o.size, Image.LANCZOS)
x0, y0, x1, y1 = map(float, sys.argv[4:8])
full = float(sys.argv[8]) if len(sys.argv) > 8 else 2.0
W, H = o.size
a, b = np.asarray(o).astype(np.int16), np.asarray(e).astype(np.int16)
d = np.abs(a - b).sum(2)
m = np.zeros((H, W), bool)
X0, Y0, X1, Y1 = int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)
m[Y0:Y1, X0:X1] = d[Y0:Y1, X0:X1] > 45
m[int(full * H):Y1, X0:X1] = True
mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(4))
box = np.zeros((H, W), np.uint8)
box[Y0:Y1, X0:X1] = 255
mi = Image.fromarray(np.minimum(np.asarray(mi), np.asarray(Image.fromarray(box).filter(ImageFilter.GaussianBlur(3)))))
Image.composite(e, o, mi).save(sys.argv[3])
mi.save(sys.argv[3] + ".mask.png")
