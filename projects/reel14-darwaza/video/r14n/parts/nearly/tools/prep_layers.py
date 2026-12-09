#!/usr/bin/env python3
"""r14n nearly: each Codex in-place drawing (and the cab wave and Mummy 55 lap arm from their approved drawings) becomes
a layer on its LOCKED plate: resize to the crop, ECC-register on the parts that must not change, keep only the pixels
that really changed inside the ROI (plate px polygons / ellipses), feather, gain-match on a ring. Out: art/r14n-nearly/
layers/<id>.png (RGBA, plate size) + layers.json. Usage (repo root): .venv-parler/bin/python .../tools/prep_layers.py"""
import json
from pathlib import Path

import cv2
import numpy as np
import scipy.ndimage as nd
from PIL import Image

PRJ = Path(__file__).resolve().parents[5]
ART = PRJ / "art/r14n-nearly"
OUT = ART / "layers"
OUT.mkdir(exist_ok=True)
CROPS = json.load(open(ART / "in/crops.json"))
PW, PH = 1440, 2559
ARM_CAB = [("poly", [(0, 520), (485, 520), (485, 980), (600, 1120), (600, 1950), (0, 1950)])]
ARM_M55 = [("poly", [(720, 640), (1210, 640), (1210, 1840), (600, 1840), (600, 1170), (735, 1150)])]
HEAD_AIR = [("poly", [(150, 430), (665, 430), (665, 760), (860, 760), (860, 1000), (700, 1180), (420, 1260), (150, 1000)])]
JAW_CAB = [("poly", [(670, 955), (1055, 955), (1055, 1300), (670, 1300)])]
MOUTH_CAB = [("ell", 862, 1068, 120, 62)]
ONLY = None
# id: (source file, crop or None (whole plate), base file, rois, thr, grow, register?)
SPEC = {
    "CAB-mid": ("raw/CAB-mid.png", "CAB_FACE_g", "video/s3/src/S3-04g-hd.png", MOUTH_CAB, 10, 4, True),
    "CAB-open": ("video/s3/src/S3-04f-hd.png", None, "video/s3/src/S3-04g-hd.png", JAW_CAB, 14, 8, False),
    "CAB-w1": ("video/r13/art/S3-04f-w1.png", None, "video/s3/src/S3-04f-hd.png", ARM_CAB, 14, 6, True),
    "CAB-w2": ("video/r13/art/S3-04f-w2.png", None, "video/s3/src/S3-04f-hd.png", ARM_CAB, 14, 6, True),
    "CAB-w3": ("video/r13/art/S3-04f-w3.png", None, "video/s3/src/S3-04f-hd.png", ARM_CAB, 14, 6, True),
    "M55-A1": ("raw/M55-A1.png", "M55_b", "video/r14/src/S5-04b-hd.png", ARM_M55, 14, 6, True),
    "M55-A2": ("raw/M55-A2.png", "M55_b", "video/r14/src/S5-04b-hd.png", ARM_M55, 14, 6, True),
    "M55-A3": ("video/r14/src/S5-04c-hd.png", None, "video/r14/src/S5-04b-hd.png", ARM_M55, 14, 6, False),
    "AIR-t": ("raw/AIR-t.png", "AIR_i1", "video/r7/src/S4-02c-i1-hd.png", HEAD_AIR, 10, 6, True),
}


def rd(p):
    p = Path(p)
    p = p if p.is_absolute() else (ART / p if (ART / p).exists() else PRJ / p)
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def roi_mask(rois):
    m = np.zeros((PH, PW), np.uint8)
    for r in rois:
        if r[0] == "ell":
            cv2.ellipse(m, (r[1], r[2]), (r[3], r[4]), 0, 0, 360, 1, -1)
        else:
            cv2.fillPoly(m, [np.array(r[1], np.int32)], 1)
    return m.astype(bool)


def gray(a):
    return cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), 1.5)


def register(D, P, keep):
    s = 0.5
    d, p = cv2.resize(gray(D), None, fx=s, fy=s), cv2.resize(gray(P), None, fx=s, fy=s)
    k = cv2.resize(keep.astype(np.uint8), (d.shape[1], d.shape[0]), interpolation=cv2.INTER_NEAREST)
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(p, d, W, cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), k, 3)
    except cv2.error as e:
        print("   ecc fail", e)
    W[:, 2] /= s
    out = cv2.warpAffine(D, W, (P.shape[1], P.shape[0]), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_REPLICATE)
    return out, W


meta = {}
for i, (src, crop, base, rois, thr, grow, reg) in SPEC.items():
    B = rd(base)
    D0 = rd(src)
    if crop:
        c = CROPS[crop]
        x0, y0, w, h = c["x"], c["y"], c["w"], c["h"]
    else:
        x0, y0, w, h = 0, 0, PW, PH
    P = B[y0:y0 + h, x0:x0 + w]
    D = cv2.resize(D0, (w, h), interpolation=cv2.INTER_LANCZOS4) if D0.shape[:2] != (h, w) else D0
    roi = roi_mask(rois)[y0:y0 + h, x0:x0 + w]
    keep = ~nd.binary_dilation(roi, iterations=30)
    W = np.eye(2, 3)
    if reg:
        D, W = register(D, P, keep)
    res = float(np.abs(gray(D) - gray(P))[keep].mean())
    diff = cv2.GaussianBlur(np.abs(D - P).mean(2), (0, 0), 2.0)
    m = (diff > thr) & roi
    m = nd.binary_opening(m, iterations=2)
    m = nd.binary_closing(m, iterations=5)
    m = nd.binary_fill_holes(m)
    lab, n = nd.label(m)
    if n:
        sz = nd.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sz > 400)[0])
    m = nd.binary_dilation(m, iterations=grow) & nd.binary_dilation(roi, iterations=2)
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.5)
    a[~nd.binary_dilation(roi, iterations=6)] = 0
    ring = nd.binary_dilation(m, iterations=25) & ~m & (diff < 8)
    g = (P[ring].mean(0) / np.maximum(D[ring].mean(0), 1)) if ring.sum() > 300 else np.ones(3)
    Dg = np.clip(D * g, 0, 255)
    full = np.zeros((PH, PW, 4), np.float32)
    full[y0:y0 + h, x0:x0 + w, :3] = Dg
    full[y0:y0 + h, x0:x0 + w, 3] = a * 255
    Image.fromarray(full.round().astype(np.uint8), "RGBA").save(OUT / f"{i}.png")
    ys, xs = np.nonzero(m)
    meta[i] = dict(base=base, gain=np.round(g, 3).tolist(), affine=np.round(W, 4).tolist(), keep_resid=round(res, 2),
                   bbox=[int(xs.min()) + x0, int(ys.min()) + y0, int(xs.max()) + x0, int(ys.max()) + y0] if len(xs) else None,
                   px=int(m.sum()))
    print(i, meta[i], flush=True)
json.dump(meta, open(OUT / "layers.json", "w"), indent=1)
