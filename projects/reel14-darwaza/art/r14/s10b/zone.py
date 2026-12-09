#!/usr/bin/env python3
"""Paste only what changed inside a zone from an in-place edit onto its locked plate.
usage: zone.py plate.png edit.png zone.png out.png [--thr 16] [--grow 6] [--fill]
  edit registered to plate (ECC affine outside the zone); mask = changed pixels inside the zone (closed, grown,
  feathered; --fill also fills holes); prints the shift and pixels changed outside the zone (must be 0)"""
import argparse, cv2, numpy as np
ap = argparse.ArgumentParser()
for x in ("plate", "edit", "zone", "out"): ap.add_argument(x)
ap.add_argument("--thr", type=float, default=16); ap.add_argument("--grow", type=int, default=6); ap.add_argument("--fill", action="store_true")
a = ap.parse_args()
B = cv2.imread(a.plate).astype(np.float32); E = cv2.imread(a.edit).astype(np.float32)
Z = cv2.imread(a.zone, 0) > 127
h, w = Z.shape
el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
bg = (~cv2.dilate(Z.astype(np.uint8), el(30)).astype(bool)).astype(np.uint8)
M = np.eye(2, 3, dtype=np.float32)
try:
    _, M = cv2.findTransformECC(cv2.cvtColor(B, cv2.COLOR_BGR2GRAY), cv2.cvtColor(E, cv2.COLOR_BGR2GRAY), M,
                                cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), bg, 5)
    E = cv2.warpAffine(E, M, (w, h), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
except cv2.error as e:
    print("ECC failed", e)
print("affine", np.round(M, 4).tolist())
d = cv2.GaussianBlur(np.abs(E - B).mean(2), (0, 0), 1.5)
m = ((d > a.thr) & Z).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, el(1))
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, el(8))
if a.fill:
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(m, cs, -1, 1, -1)
m = cv2.dilate(m, el(a.grow)) & Z.astype(np.uint8)
m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.0) * Z
out = B * (1 - m[..., None]) + E * m[..., None]
cv2.imwrite(a.out, np.clip(out + .5, 0, 255).astype(np.uint8))
cv2.imwrite(a.out.replace(".png", "-mask.png"), (m * 255).astype(np.uint8))
o = np.clip(out + .5, 0, 255).astype(np.int16)
print(a.out, "mask px", int((m > .5).sum()), "changed outside zone:", int(((np.abs(o - B.astype(np.int16)).max(2) > 1) & ~Z).sum()))
