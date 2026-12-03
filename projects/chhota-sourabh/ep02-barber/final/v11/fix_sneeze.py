#!/usr/bin/env python3
"""V10-BRIEF 8: remove the faint lid-crease arcs over the closed eyes of the sneeze drawing (v9/faces/OF-sneeze-clean.png)
by inpainting the mid-tone (not black) strokes in the band between the brows and the lash lines -> v10/faces/OF-sneeze-clean.png"""
import cv2, numpy as np
from pathlib import Path
H = Path(__file__).resolve().parent
im = cv2.imread(str(H / "../v9/faces/OF-sneeze-clean.png"))
x0, y0 = 280, 760
skin = np.median(im[y0 + 120:y0 + 140, x0 + 150:x0 + 250].reshape(-1, 3), 0)
d = np.abs(im.astype(np.int32) - skin).sum(2)
lum = im.mean(2)
m = (d > 22) & (lum > 95)                       # mid-tone strokes, not the black lid / brow lines
band = np.zeros(m.shape, bool)
band[y0 + 70:y0 + 130, x0 + 70:x0 + 390] = True  # upper side arcs (clear of the fringe at the left)
band[y0 + 130:y0 + 192, x0 + 10:x0 + 390] = True
m |= (d > 10) & (lum > 95) & np.pad(np.ones((22, 340), bool), ((y0 + 170, im.shape[0] - y0 - 192), (x0 + 30, im.shape[1] - x0 - 370)))
band[y0 + 120:y0 + 145, x0 + 160:x0 + 240] = False
m &= band
m = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
a = np.clip(cv2.GaussianBlur(m, (0, 0), 1.2) * 1.5, 0, 1)
dk = (lum < 95).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(dk)
big = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 300])
a[big] = 0                                       # the black lash and brow lines stay; the thin crease cores go
a = a[..., None]
out = (im * (1 - a) + skin * a).astype(np.uint8)
cv2.imwrite(str(H / "faces/OF-sneeze-clean.png"), out)
print("inpainted px", int(m.sum()))
