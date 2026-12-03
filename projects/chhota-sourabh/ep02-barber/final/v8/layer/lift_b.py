#!/usr/bin/env python3
"""Ep 02 v8: lift hair treatment B (final/hairtest/B.png, the fine two-tone coat that passed the blind test) as a layer.
B is a Codex in-place edit of final/hairtest/base.png (= v6/end/clean/S1-03r1-clean.png crop x151..791, y560..1200).
1. register B (1254 px) to the base by ECC affine; 2. bring the clean base into B's pixel grid; 3. inside the base's
skin (features, outlines and blush edges excluded by colour), hair = where B is darker than the clean skin:
alpha from the luminance drop, colour unmixed (C = skin*(1-a) + hair*a); 4. write layer.png (BGRA, B's grid) and
layer.json (2x3 map B grid -> opening plate space, through the inverse of S1-03r1's plate->face affine).
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy python final/v8/layer/lift_b.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi

H = Path(__file__).resolve().parent
FIN = H.parents[1]
sys.path.insert(0, str(FIN / "v6"))
import hair

base = cv2.imread(str(FIN / "hairtest/base.png")).astype(np.float32)          # 640
Bimg = cv2.imread(str(FIN / "hairtest/B.png")).astype(np.float32)             # 1254
N = Bimg.shape[0]; n = base.shape[0]; k = n / N
Bs = cv2.resize(Bimg, (n, n), interpolation=cv2.INTER_AREA)
g = lambda a: cv2.GaussianBlur(cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 2.0).astype(np.float32)
W = np.eye(2, 3, dtype=np.float32)
_, W = cv2.findTransformECC(g(base), g(Bs), W, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), None, 5)
print("ECC (base -> B small)", np.round(W, 4).tolist())
# W maps base px -> Bs px. B grid px = Bs px / k. So base -> B grid: S(1/k) . W
T = lambda M: np.vstack([M, [0, 0, 1]])
base2B = T(np.diag([1 / k, 1 / k, 1]) [:2]) @ T(W.astype(np.float64))
baseB = cv2.warpAffine(base, base2B[:2], (N, N), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

# skin of the clean base (in B grid)
skin_c = np.median(baseB[700:820, 420:560].reshape(-1, 3), 0)                  # forehead/cheek skin
dist = np.abs(baseB - skin_c).sum(2)
sk = dist < 70
sk = ndi.binary_opening(sk, iterations=2)
lab, nl = ndi.label(sk); sizes = ndi.sum(sk, lab, range(1, nl + 1))
sk = lab == (1 + int(np.argmax(sizes)))                                         # the one face-skin region
sk = ndi.binary_fill_holes(sk) & (dist < 110)                                    # holes = hairs over blush / nose dots
dark = cv2.cvtColor(baseB.astype(np.uint8), cv2.COLOR_BGR2GRAY) < 120            # line art, eyes, brows, nostrils
sk &= ~ndi.binary_dilation(dark, iterations=4)
sk = ndi.binary_erosion(sk, iterations=2)

LB = cv2.cvtColor(Bimg.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
L0 = cv2.cvtColor(baseB.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
HAIR_L = 40.0
a = np.clip((L0 - LB - 8) / np.maximum(L0 - HAIR_L, 1), 0, 1)                    # 8 = ignore redraw noise
a[~sk] = 0
a = np.where(a < 0.06, 0, a)
a = ndi.binary_opening(a > 0, iterations=0) * a if False else a
# drop isolated specks (1-2 px noise) that are not strand-like
lab, nl = ndi.label(a > 0.15); sizes = ndi.sum(np.ones_like(a), lab, range(1, nl + 1))
small = np.isin(lab, 1 + np.where(sizes < 6)[0])
a[small] = 0
af = np.maximum(a, 1e-3)[..., None]
col = (Bimg - baseB * (1 - af)) / af
col = np.clip(col, 0, 255)
# where alpha is tiny the unmix is unstable: pull colour to the near-black / grey-brown range
hairish = np.clip(col, [15, 15, 15], [150, 150, 170])
col = np.where(a[..., None] > 0.25, hairish, np.full_like(col, 45))
layer = np.dstack([col, a * 255]).clip(0, 255).astype(np.uint8)
cv2.imwrite(str(H / "layer.png"), layer)
cv2.imwrite(str(H / "skin-mask.png"), (sk * 255).astype(np.uint8))

# B grid -> S1-03r1 frame: base px = inv(base2B) ; frame = base + (151,560)
B2frame = T(np.array([[1, 0, 151], [0, 1, 560]], float)) @ np.linalg.inv(base2B)
# plate -> S1-03r1 frame (faces6): V5C S1-03r1 = [200,690,760,1250], LM on a 600 px view
x0, y0, x1, y1 = 200, 690, 760, 1250; S = (x1 - x0) / 600
A03 = hair.affine([(x0 + u * S, y0 + v * S) for u, v in [(195, 370), (355, 365), (275, 468)]]).astype(np.float64)
B2plate = np.linalg.inv(T(A03)) @ B2frame
json.dump(dict(B2plate=B2plate[:2].tolist(), A03=A03.tolist(), base2B=base2B[:2].tolist(),
               note="layer.png is in B.png's 1254 px grid; B2plate maps it to the opening plate space (hairmap.json)"),
          open(H / "layer.json", "w"), indent=1)
# check: recomposite the layer on the clean base, compare with B
rec = baseB * (1 - a[..., None]) + col * a[..., None]
cv2.imwrite(str(H / "check-recomp.png"), np.hstack([Bimg, rec, baseB]).astype(np.uint8))
print("alpha px > 0.3:", int((a > 0.3).sum()), " skin px:", int(sk.sum()), " mean |rec-B| on skin:", round(float(np.abs(rec - Bimg).sum(2)[sk].mean()), 2))
