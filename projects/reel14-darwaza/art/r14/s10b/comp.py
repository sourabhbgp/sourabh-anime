#!/usr/bin/env python3
"""Composite a Codex redraw of HER into the approved frame: everything outside her region stays the approved pixels.
usage: comp.py old.png new.png poly_mask.png out.png [--protect protect_mask.png] [--band 45] [--thr 22] [--no-reg]
  - new is registered to old (ECC affine on the background outside the dilated polygon)
  - mask = polygon (feathered) + changed pixels in a band around it (her loose strands, pallu), minus protect
  - writes out.png and out-mask.png; prints the registration shift and pixels changed outside the mask (must be 0)"""
import sys, argparse
import cv2, numpy as np
ap = argparse.ArgumentParser()
ap.add_argument("old"); ap.add_argument("new"); ap.add_argument("poly"); ap.add_argument("out")
ap.add_argument("--protect"); ap.add_argument("--band", type=int, default=45); ap.add_argument("--thr", type=float, default=22)
ap.add_argument("--extra"); ap.add_argument("--no-reg", action="store_true"); ap.add_argument("--feather", type=float, default=3.0)
a = ap.parse_args()
old = cv2.imread(a.old).astype(np.float32); new = cv2.imread(a.new).astype(np.float32)
if new.shape != old.shape:
    new = cv2.resize(new, (old.shape[1], old.shape[0]), interpolation=cv2.INTER_LANCZOS4)
poly = cv2.imread(a.poly, 0) > 127
h, w = poly.shape
k = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
if not a.no_reg:
    bg = (~cv2.dilate(poly.astype(np.uint8), k(40)).astype(bool)).astype(np.uint8)
    if a.protect:
        bg &= (cv2.imread(a.protect, 0) < 128).astype(np.uint8)
    g0 = cv2.cvtColor(old, cv2.COLOR_BGR2GRAY); g1 = cv2.cvtColor(new, cv2.COLOR_BGR2GRAY)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(g0, g1, M, cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), bg, 5)
        new = cv2.warpAffine(new, M, (w, h), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    except cv2.error as e:
        print("ECC failed:", e)
    print("affine", np.round(M, 4).tolist())
d = cv2.GaussianBlur(np.abs(new - old).mean(2), (0, 0), 1.5)
band = cv2.dilate(poly.astype(np.uint8), k(a.band)).astype(bool)
if a.extra:
    band |= cv2.imread(a.extra, 0) > 127
ch = (d > a.thr) & band
ch = cv2.morphologyEx(ch.astype(np.uint8), cv2.MORPH_OPEN, k(1))
n, lab, st, _ = cv2.connectedComponentsWithStats(ch)
keep = np.zeros_like(poly)
for i in range(1, n):                                   # only change blobs that touch the polygon
    blob = lab == i
    if (blob & cv2.dilate(poly.astype(np.uint8), k(3)).astype(bool)).any():
        keep |= blob
m = (poly | keep).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k(4))
m = cv2.dilate(m, k(2)).astype(np.float32)
if a.protect:
    m *= (cv2.imread(a.protect, 0) < 128)
m = cv2.GaussianBlur(m, (0, 0), a.feather)
if a.protect:
    m *= (cv2.imread(a.protect, 0) < 128)
out = old * (1 - m[..., None]) + new * m[..., None]
cv2.imwrite(a.out, np.clip(out + 0.5, 0, 255).astype(np.uint8))
cv2.imwrite(a.out.replace(".png", "-mask.png"), (m * 255).astype(np.uint8))
o = np.clip(out + 0.5, 0, 255).astype(np.uint8).astype(np.int16)
print("changed outside mask:", int(((np.abs(o - old.astype(np.int16)).max(2) > 1) & (m < 1e-3)).sum()))
