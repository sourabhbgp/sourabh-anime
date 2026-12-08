"""Registration helpers for r8 scene 3 art (ECC on static regions, residual check, masked paste).

Run with the repo's .venv-parler python (cv2 + numpy).
"""
import cv2
import numpy as np
from PIL import Image


def load(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(np.float32)


def save(a, p):
    import os
    d, b = os.path.split(os.path.abspath(p))
    tmp = os.path.join(d, "." + b[:-4] + ".tmp.png")
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(tmp)
    import os
    os.replace(tmp, p)


def gray(a, s):
    g = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
    g = cv2.resize(g, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    return cv2.GaussianBlur(g, (5, 5), 0)


def boxes_mask(shape, boxes):
    m = np.zeros(shape[:2], np.uint8)
    for x0, y0, x1, y1 in boxes:
        m[y0:y1, x0:x1] = 255
    return m


def ecc(src, ref, mask, mode=cv2.MOTION_AFFINE, scales=(0.25, 0.5, 1.0)):
    """Warp matrix (2x3) mapping src onto ref, coarse to fine, using only mask pixels."""
    W = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    prev = None
    for s in scales:
        if prev is not None:
            W[:, 2] *= s / prev
        a, b = gray(ref, s), gray(src, s)
        m = cv2.resize(mask, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_NEAREST)
        _, W = cv2.findTransformECC(a, b, W, mode, crit, m, 5)
        prev = s
    return W


def warp(src, W, shape):
    return cv2.warpAffine(src, W, (shape[1], shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP,
                          borderMode=cv2.BORDER_REPLICATE)


def residual(a, ref, mask):
    """Residual translation (px, full res) between two already-aligned images on the mask, via ECC translation."""
    W = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    _, W = cv2.findTransformECC(gray(ref, 1.0), gray(a, 1.0), W, cv2.MOTION_TRANSLATION, crit, mask, 5)
    return float(np.hypot(W[0, 2], W[1, 2]))


def feather(mask, r):
    m = mask.astype(np.float32) / 255.0
    if r > 0:
        m = cv2.GaussianBlur(m, (0, 0), r)
    return m[..., None]


def paste(base, top, mask, r=6):
    m = feather(mask, r)
    return base * (1 - m) + top * m


def gain_match(top, base, mask):
    """Per-channel gain so top matches base on mask pixels (exposure drift between renders)."""
    sel = mask > 0
    g = (base[sel].mean(0) + 1e-3) / (top[sel].mean(0) + 1e-3)
    return top * g, g


def sift_align(src, ref, mask_src, mask_ref, model="similarity", ratio=0.75):
    """Similarity/affine from SIFT+RANSAC on masked regions. Returns (W 2x3 forward src->ref, n_inliers, med_err px)."""
    s = cv2.SIFT_create(8000)
    g1 = cv2.cvtColor(src.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    g2 = cv2.cvtColor(ref.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    k1, d1 = s.detectAndCompute(g1, mask_src)
    k2, d2 = s.detectAndCompute(g2, mask_ref)
    mt = cv2.BFMatcher().knnMatch(d1, d2, k=2)
    good = [m for m, n in mt if m.distance < ratio * n.distance]
    p1 = np.float32([k1[m.queryIdx].pt for m in good])
    p2 = np.float32([k2[m.trainIdx].pt for m in good])
    f = cv2.estimateAffinePartial2D if model == "similarity" else cv2.estimateAffine2D
    W, inl = f(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=2.0, maxIters=20000, confidence=0.999)
    inl = inl.ravel().astype(bool)
    pr = (W[:, :2] @ p1[inl].T).T + W[:, 2]
    err = np.linalg.norm(pr - p2[inl], axis=1)
    return W, int(inl.sum()), float(np.median(err)), p1[inl], p2[inl]


def warp_fwd(src, W, shape):
    return cv2.warpAffine(src, W, (shape[1], shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def check_pts(a, ref, mask, ratio=0.75):
    """After alignment: median and 90th pct displacement of SIFT matches on mask (identity expected)."""
    s = cv2.SIFT_create(8000)
    g1 = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    g2 = cv2.cvtColor(ref.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    k1, d1 = s.detectAndCompute(g1, mask)
    k2, d2 = s.detectAndCompute(g2, mask)
    mt = cv2.BFMatcher().knnMatch(d1, d2, k=2)
    good = [m for m, n in mt if m.distance < ratio * n.distance]
    d = np.array([np.hypot(k1[m.queryIdx].pt[0] - k2[m.trainIdx].pt[0], k1[m.queryIdx].pt[1] - k2[m.trainIdx].pt[1]) for m in good])
    d = d[d < 15]  # drop false matches
    return len(d), float(np.median(d)) if len(d) else -1, float(np.percentile(d, 90)) if len(d) else -1
