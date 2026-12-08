#!/usr/bin/env python3
"""r8 Mummy 30 v2: paste only her changed hair/clothes from a Codex edit back onto the approved frame.
Usage: .venv-parler/bin/python paste.py OLD NEW OUT --box x0,y0,x1,y1 [--face x0,y0,x1,y1] [--thr 26] [--mask MASK]
  --box   the region where her hair/clothes may change (everything outside stays pixel-identical to OLD)
  --face  an ellipse kept from OLD (face unchanged), feathered
  --mask  reuse a saved mask (e.g. 02a's mask on 02b) instead of computing one
Writes OUT and OUT-mask.png; prints the mean shift found and the changed area.
"""
import argparse
import cv2
import numpy as np
from scipy import ndimage as ndi

ap = argparse.ArgumentParser()
ap.add_argument("old"); ap.add_argument("new"); ap.add_argument("out")
ap.add_argument("--box", required=True); ap.add_argument("--poly"); ap.add_argument("--face"); ap.add_argument("--thr", type=float, default=26)
ap.add_argument("--mask"); ap.add_argument("--noalign", action="store_true")
a = ap.parse_args()

O = cv2.imread(a.old, cv2.IMREAD_COLOR).astype(np.float32)
N = cv2.imread(a.new, cv2.IMREAD_COLOR)
h, w = O.shape[:2]
if N.shape[:2] != (h, w):
    N = cv2.resize(N, (w, h), interpolation=cv2.INTER_LANCZOS4)
N = N.astype(np.float32)
x0, y0, x1, y1 = map(int, a.box.split(","))
inbox = np.zeros((h, w), np.uint8); inbox[y0:y1, x0:x1] = 1
if a.poly:
    pts = np.array([[int(v) for v in q.split(",")] for q in a.poly.split(";")], np.int32)
    inbox = np.zeros((h, w), np.uint8); cv2.fillPoly(inbox, [pts], 1)

if not a.noalign and not a.mask:
    g1 = cv2.cvtColor(O.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    g2 = cv2.cvtColor(N.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    bg = (1 - cv2.dilate(inbox, np.ones((41, 41), np.uint8))).astype(np.uint8)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(g1, g2, M, cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), bg, 5)
        N = cv2.warpAffine(N, M, (w, h), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        print("align affine", np.round(M, 4).tolist())
    except cv2.error as e:
        print("align failed, none applied", e)

if a.mask:
    m = cv2.imread(a.mask, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
else:
    d = np.abs(cv2.GaussianBlur(O, (5, 5), 0) - cv2.GaussianBlur(N, (5, 5), 0)).max(2)
    core = (d > a.thr) & (inbox > 0)
    core = ndi.binary_opening(core, iterations=1)
    core = ndi.binary_closing(core, structure=np.ones((3, 3)), iterations=8)
    core = ndi.binary_fill_holes(core)
    lab, n = ndi.label(core)
    if n:
        sizes = ndi.sum(core, lab, range(1, n + 1))
        core = np.isin(lab, 1 + np.where(sizes >= 400)[0])
    core = ndi.binary_dilation(core, iterations=6) & (inbox > 0)
    m = cv2.GaussianBlur(core.astype(np.float32), (0, 0), 3)
    if a.face:
        fx0, fy0, fx1, fy1 = map(int, a.face.split(","))
        fm = np.zeros((h, w), np.float32)
        cv2.ellipse(fm, ((fx0 + fx1) // 2, (fy0 + fy1) // 2), ((fx1 - fx0) // 2, (fy1 - fy0) // 2), 0, 0, 360, 1, -1)
        fm = cv2.GaussianBlur(fm, (0, 0), 4)
        m = m * (1 - fm)
    m = m * inbox
m3 = m[..., None]
R = O * (1 - m3) + N * m3
cv2.imwrite(a.out, np.clip(R + 0.5, 0, 255).astype(np.uint8))
cv2.imwrite(a.out[:-4] + "-mask.png", (m * 255).astype(np.uint8))
outside = np.abs(R - O).max(2)[inbox == 0].max()
print(f"changed area {(m > 0.5).mean() * 100:.1f}% of frame; max diff outside box {outside:.1f}")
