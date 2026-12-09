#!/usr/bin/env python3
"""s5 package: turn each Codex in-place drawing into a layer on the LOCKED plate (S5-03b close, S5-02c wide).

For each drawing: resize to its crop, register it to the plate crop (ECC affine on the parts that must not change),
take only the pixels that really changed inside the drawing's ROI (polygons/ellipses in plate px), feather, gain-match
on a ring of unchanged pixels. Output: art/r14m-s5/layers/<id>.png (RGBA, crop size) + layers.json (offsets).
Everything outside the alpha is the plate's own pixels, so the body, room and head never move.

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14m/parts/s5/tools/prep_layers.py <plates dir> [ids...]
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
import scipy.ndimage as nd

PRJ = Path(__file__).resolve().parents[5]
ART = PRJ / "art/r14m-s5"
RAW, OUT = ART / "raw", ART / "layers"
OUT.mkdir(exist_ok=True)
PL = Path(sys.argv[1])
CROPS = json.load(open(ART / "in/crops.json"))

# id: crop, roi (plate px: ("box", x0, y0, x1, y1) / ("ell", cx, cy, ax, ay) / ("poly", [(x, y), ...])), thr, grow
FACE_EYES = [("ell", 455, 805, 140, 60), ("ell", 660, 800, 120, 60), ("ell", 470, 720, 160, 45), ("ell", 650, 715, 130, 45)]
MOUTH = [("ell", 535, 1000, 105, 55)]
SPEC = {
    "A1-cheek": ("C_FULL", [("poly", [(640, 560), (1130, 560), (1130, 1160), (1440, 1160), (1440, 2300), (640, 2300)])], 16, 6),
    "A2-chest": ("C_FULL", [("poly", [(640, 560), (1130, 560), (1130, 1160), (1440, 1160), (1440, 2300), (560, 2300), (560, 1250)])], 16, 6),
    "A3-low": ("C_FULL", [("poly", [(640, 560), (1130, 560), (1130, 1160), (1440, 1160), (1440, 2450), (300, 2450), (300, 1300)])], 16, 6),
    "F-blink": ("C_FACE", FACE_EYES, 10, 4),
    "F-half": ("C_FACE", FACE_EYES, 10, 4),
    "F-glance": ("C_FACE", FACE_EYES, 10, 4),
    "F-mid": ("C_FACE", MOUTH, 10, 4),
    "F-down": ("C_FACE", FACE_EYES + MOUTH, 10, 4),
    "K-tap": ("C_COLL", [("box", 1010, 340, 1430, 1100)], 10, 6),
    "K-turn": ("C_COLL", [("box", 1010, 340, 1430, 1100)], 10, 6),
    "K-walk1": ("C_COLL", [("box", 1010, 340, 1430, 1100)], 10, 6),
    "K-walk2": ("C_COLL", [("box", 1010, 340, 1430, 1100)], 10, 6),
    "K-empty": ("C_COLL", [("box", 1010, 340, 1430, 1100)], 8, 10),
    "W-blink": ("W_FACE", [("ell", 590, 880, 140, 45)], 10, 3),
    "W-half": ("W_FACE", [("ell", 590, 880, 140, 45)], 10, 3),
    "W-glance": ("W_FACE", [("ell", 590, 880, 140, 45)], 10, 3),
    "W-mouse": ("W_HAND", [("box", 70, 1600, 450, 2000)], 12, 6),
    "W-knock": ("W_COLL", [("box", 1090, 390, 1430, 1010)], 10, 5),
    "W-tap": ("W_COLL", [("box", 1090, 390, 1430, 1010)], 10, 5),
}
OVERRIDE = json.load(open(ART / "roi-override.json")) if (ART / "roi-override.json").exists() else {}


def roi_mask(shape, x0, y0, rois):
    m = np.zeros(shape, np.uint8)
    for r in rois:
        if r[0] == "box":
            cv2.rectangle(m, (r[1] - x0, r[2] - y0), (r[3] - x0, r[4] - y0), 1, -1)
        elif r[0] == "ell":
            cv2.ellipse(m, (r[1] - x0, r[2] - y0), (r[3], r[4]), 0, 0, 360, 1, -1)
        else:
            cv2.fillPoly(m, [np.array([(x - x0, y - y0) for x, y in r[1]], np.int32)], 1)
    return m.astype(bool)


def gray(a):
    return cv2.GaussianBlur(cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), 1.5)


def register(D, P, keep):
    """warp D onto P (affine), fitted only where `keep` (the parts that must not change)"""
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
    sc = np.sqrt(abs(np.linalg.det(W[:, :2])))
    return out, W, sc


def main():
    ids = sys.argv[2:] or list(SPEC)
    meta = json.load(open(OUT / "layers.json")) if (OUT / "layers.json").exists() else {}
    for i in ids:
        if not (RAW / f"{i}.png").exists():
            print(i, "no raw yet")
            continue
        crop, rois, thr, grow = SPEC[i]
        if i in OVERRIDE:
            rois = OVERRIDE[i].get("rois", rois)
            thr, grow = OVERRIDE[i].get("thr", thr), OVERRIDE[i].get("grow", grow)
        c = CROPS[crop]
        x0, y0, w, h = c["x"], c["y"], c["w"], c["h"]
        P = cv2.cvtColor(cv2.imread(str(PL / f"{c['plate']}.png")), cv2.COLOR_BGR2RGB).astype(np.float32)[y0:y0 + h, x0:x0 + w]
        D = cv2.cvtColor(cv2.imread(str(RAW / f"{i}.png")), cv2.COLOR_BGR2RGB)
        D = cv2.resize(D, (w, h), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
        roi = roi_mask(P.shape[:2], x0, y0, rois)
        keep = ~nd.binary_dilation(roi, iterations=30)
        if keep.mean() < 0.15:                                   # ROI fills the crop: fit on all of it
            keep = np.ones_like(keep)
        Dw, W, sc = register(D, P, keep)
        res = np.abs(gray(Dw) - gray(P))[keep]
        diff = cv2.GaussianBlur(np.abs(Dw - P).mean(2), (0, 0), 2.0)
        m = (diff > thr) & roi
        if i.startswith("A"):                                    # arm: only the solid moved silhouette, no stray re-inked folds
            m = nd.binary_opening(m, iterations=4)
        m = nd.binary_closing(m, iterations=4)
        if i.startswith("A"):                                    # the plate's own phone + hand at the ear always goes
            fb = np.zeros_like(m)
            fb[690 - y0:1180 - y0, 690 - x0:1040 - x0] = True
            m |= (diff > 8) & fb
        m = nd.binary_fill_holes(m)
        lab, n = nd.label(m)
        if n:
            sz = nd.sum(m, lab, range(1, n + 1))
            m = np.isin(lab, 1 + np.where(sz > (6000 if i.startswith("A") else 120))[0])
        m = nd.binary_dilation(m, iterations=grow) & nd.binary_dilation(roi, iterations=grow)
        a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3.0)
        a[~nd.binary_dilation(roi, iterations=grow + 6)] = 0
        ring = nd.binary_dilation(m, iterations=25) & ~m & (diff < 8)
        g = (P[ring].mean(0) / np.maximum(Dw[ring].mean(0), 1)) if ring.sum() > 300 else np.ones(3)
        Dg = np.clip(Dw * g, 0, 255)
        rgba = np.dstack([Dg, a * 255]).round().astype(np.uint8)
        cv2.imwrite(str(OUT / f"{i}.png"), cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))
        ys, xs = np.nonzero(m)
        meta[i] = dict(plate=c["plate"], x=x0, y=y0, w=w, h=h, gain=np.round(g, 3).tolist(), scale=round(float(sc), 4),
                       shift=np.round(W[:, 2], 1).tolist(), keep_resid=round(float(res.mean()), 2),
                       bbox=[int(xs.min()) + x0, int(ys.min()) + y0, int(xs.max()) + x0, int(ys.max()) + y0] if len(xs) else None,
                       px=int(m.sum()))
        print(i, meta[i], flush=True)
    json.dump(meta, open(OUT / "layers.json", "w"), indent=1)


if __name__ == "__main__":
    main()
