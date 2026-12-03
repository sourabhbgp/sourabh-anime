#!/usr/bin/env python3
"""Ep 02 v8: the stuck cut hair every face shares = treatment B (final/hairtest/CHECK.md: the fine two-tone coat that
read "hair clippings" in 7 of 7 blind reads), lifted as a layer (final/v8/layer/lift_b.py).

Same API as final/v6/hair.py, so every v6/v7 face script runs unchanged with this module on its path:
    A = hair.affine([...])      plate landmarks -> this face (unchanged)
    hair.render(img, hairs, M)  vector hairs (unchanged): the falling hairs and the nose tuft
    hair.draw(img, A, ...)      NEW LOOK: B's coat warped through A, masked to THIS face's own skin (open mouths, eyes,
                                brows, tears, outlines and the head hair stay clear), plus the 6 tuft hairs unless
                                skip has "tuft". level < 1 (the small wide faces) fades the coat a little.
    hair.coat(img, M, alpha_mask=None)  the coat alone through a plate->image map M (the opening's build-up uses
                                alpha_mask, a plate-space 0..1 map of where hair has landed so far).
"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "v6"))
import importlib.util
_spec = importlib.util.spec_from_file_location("hair6", HERE.parent / "v6/hair.py")
hair6 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(hair6)
affine, pts, render, select, auto_skin = hair6.affine, hair6.pts, hair6.render, hair6.select, hair6.auto_skin
_MAP8 = None


def load(path=None):
    """v6's hair map, with the nose tuft redrawn as a small curved LOCK: v6's 6 tuft hairs fanned over about 114 deg and
    crossed at one point, which a blind read called "a small black spider on his nose" (v8 check). Same centre, lengths,
    width and order; the hairs now lie side by side (spread +-0.12 rad around the mean, 3.5 px apart across the lock) with
    one shared bend, so it reads as a pinch of cut hair."""
    global _MAP8
    if path is not None:
        return hair6.load(path)
    if _MAP8 is None:
        import copy
        hm = copy.deepcopy(hair6.load())
        T = [h for h in hm["hairs"] if h.get("name") == "tuft"]
        c = np.mean([h["c"] for h in T], 0); a0 = -0.35
        n = np.array([-np.sin(a0), np.cos(a0)])
        for i, h in enumerate(T):
            u = (i - (len(T) - 1) / 2) / ((len(T) - 1) / 2)
            h["c"] = list(c + n * 3.5 * u * (len(T) - 1) / 2)
            h["ang"] = a0 + 0.12 * u
            h["bend"] = 0.10
            h["L"] = 0.85 * h["L"]
        _MAP8 = hm
    return _MAP8

_L = cv2.imread(str(HERE / "layer/layer.png"), cv2.IMREAD_UNCHANGED).astype(np.float32)
LCOL, LA = _L[..., :3], _L[..., 3] / 255.0
B2P = np.array(json.load(open(HERE / "layer/layer.json"))["B2plate"], np.float64)
T3 = lambda M: np.vstack([np.asarray(M, np.float64), [0, 0, 1]])


def face_skin(img, M, tol=70):
    """0..1 mask of the face's own skin in img: colour near the skin sampled at the mapped skin probes, the dark line
    art and features dilated out, the largest region with its holes filled (hairs/blush), feathered."""
    hm = load()
    M = np.asarray(M, np.float64)
    cols = []
    for p in hm["skin_probes"]:
        x, y = (M[:, :2] @ np.array(p) + M[:, 2]).astype(int)
        if 3 <= x < img.shape[1] - 3 and 3 <= y < img.shape[0] - 3:
            cols.append(np.median(img[y - 3:y + 4, x - 3:x + 4].reshape(-1, 3), 0))
    c = np.median(np.array(cols), 0)
    dist = np.abs(img - c).sum(2)
    sc = float(np.sqrt(abs(np.linalg.det(M[:, :2]))))
    sk = ndi.binary_opening(dist < tol, iterations=1)
    lab, nl = ndi.label(sk)
    if nl == 0:
        return np.zeros(img.shape[:2], np.float32)
    # the region under the mapped face centre (between the eyes and the mouth)
    cx, cy = (M[:, :2] @ np.array([475.0, 1040.0]) + M[:, 2]).astype(int)
    sizes = ndi.sum(sk, lab, range(1, nl + 1))
    lid = lab[min(max(cy, 0), img.shape[0] - 1), min(max(cx, 0), img.shape[1] - 1)] or (1 + int(np.argmax(sizes)))
    sk = ndi.binary_fill_holes(lab == lid) & (dist < tol + 50)
    g = cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    k = max(1, int(round(1.6 * sc)))
    sk &= ~ndi.binary_dilation(g < 110, iterations=k)
    sk = ndi.binary_erosion(sk, iterations=max(1, int(round(sc))))
    return cv2.GaussianBlur(sk.astype(np.float32), (0, 0), 0.6 + 0.3 * sc)


def coat(img, M, alpha_mask=None, level=1.0, skin=None):
    """B's coat through the plate->img map M. alpha_mask: plate-space 0..1 map (opening build-up). skin: 0..1 mask in img."""
    Hh, Ww = img.shape[:2]
    MB = (T3(M) @ T3(B2P))[:2]
    a = cv2.warpAffine(LA.astype(np.float32), MB, (Ww, Hh), flags=cv2.INTER_AREA if np.sqrt(abs(np.linalg.det(MB[:, :2]))) < 1 else cv2.INTER_CUBIC, borderValue=0)
    if float(np.sqrt(abs(np.linalg.det(MB[:, :2])))) < 0.9:      # shrinking: area-average so fine strands stay as soft lines
        a = cv2.warpAffine(cv2.GaussianBlur(LA.astype(np.float32), (0, 0), 0.5 / max(np.sqrt(abs(np.linalg.det(MB[:, :2]))), 0.2)), MB, (Ww, Hh), flags=cv2.INTER_LINEAR, borderValue=0)
    col = cv2.warpAffine(LCOL, MB, (Ww, Hh), flags=cv2.INTER_LINEAR, borderValue=(45, 45, 45))
    a = np.clip(a, 0, 1)
    if alpha_mask is not None:
        a *= cv2.warpAffine(alpha_mask.astype(np.float32), np.asarray(M, np.float64), (Ww, Hh), flags=cv2.INTER_LINEAR, borderValue=0)
    if skin is None:
        skin = face_skin(img, M)
    a *= skin * (0.6 + 0.4 * level)
    a = a[..., None]
    return img * (1 - a) + col * a


def draw(img, A, level=1.0, skip=(), groups=None, skin=None, hm=None, ss=3):
    """All the stuck hair on one face (B coat + the nose tuft). `skin` (a bool mask from auto_skin) is ignored: the coat is
    always masked to the face's own skin. `groups`, other skip names: not used by the coat."""
    hm = hm or load()
    out = coat(img, A, level=level)
    if "tuft" not in set(skip):
        out = render(out, [h for h in hm["hairs"] if h.get("name") == "tuft"], A, ss=ss)
    return out
