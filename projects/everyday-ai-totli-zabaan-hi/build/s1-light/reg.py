"""Registration helpers (S1L-v1). Run with an OpenCV python (~/Desktop/blender-experiments/.venv/bin/python)."""
import numpy as np, cv2

def sift_sim(src, dst, mask_src=None, mask_dst=None, full_affine=False, ratio=0.75):
    """similarity (or affine) 2x3 mapping src px -> dst px from SIFT matches on the masked background"""
    s = cv2.SIFT_create(8000)
    g1 = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY); g2 = cv2.cvtColor(dst, cv2.COLOR_BGR2GRAY)
    k1, d1 = s.detectAndCompute(g1, mask_src); k2, d2 = s.detectAndCompute(g2, mask_dst)
    m = cv2.BFMatcher().knnMatch(d1, d2, k=2)
    good = [a for a, b in m if a.distance < ratio * b.distance]
    p1 = np.float32([k1[a.queryIdx].pt for a in good]); p2 = np.float32([k2[a.trainIdx].pt for a in good])
    f = cv2.estimateAffine2D if full_affine else cv2.estimateAffinePartial2D
    M, inl = f(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=2.0, maxIters=20000, confidence=0.999)
    inl = inl.ravel().astype(bool)
    res = np.linalg.norm((p1[inl] @ M[:, :2].T + M[:, 2]) - p2[inl], axis=1)
    return M, int(inl.sum()), float(np.median(res)) if len(res) else 99.0

def ecc_refine(src, dst, M, mask_dst, affine=False, iters=200):
    """refine M (src->dst) with ECC on the dst background mask; returns M"""
    g1 = cv2.GaussianBlur(cv2.cvtColor(src, cv2.COLOR_BGR2GRAY), (0, 0), 1.2).astype(np.float32)
    g2 = cv2.GaussianBlur(cv2.cvtColor(dst, cv2.COLOR_BGR2GRAY), (0, 0), 1.2).astype(np.float32)
    # ECC finds warp W with dst(x) ~ src(W x) i.e. W maps dst -> src : invert
    Wi = cv2.invertAffineTransform(M.astype(np.float32)).astype(np.float32)
    mode = cv2.MOTION_AFFINE if affine else cv2.MOTION_AFFINE
    try:
        _, Wi = cv2.findTransformECC(g2, g1, Wi, mode, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, iters, 1e-6), mask_dst, 3)
    except cv2.error:
        return M
    return cv2.invertAffineTransform(Wi)

def warp(src, M, size, border=cv2.BORDER_REPLICATE):
    return cv2.warpAffine(src, M, size, flags=cv2.INTER_LANCZOS4, borderMode=border)

def bg_diff(a, b, mask):
    """mean abs diff (0..255) of two BGR images over mask>0, after a light blur (ignores redraw texture noise)"""
    a = cv2.GaussianBlur(a, (0, 0), 2).astype(np.float32); b = cv2.GaussianBlur(b, (0, 0), 2).astype(np.float32)
    d = np.abs(a - b).mean(2); return float(d[mask > 0].mean())

def colour_match(src, dst, mask):
    """per-channel gain/offset on mask so src's colours match dst"""
    out = src.astype(np.float32).copy(); m = mask > 0
    for c in range(3):
        s = src[..., c][m].astype(np.float32); d = dst[..., c][m].astype(np.float32)
        g = d.std() / max(s.std(), 1e-3); g = float(np.clip(g, 0.85, 1.15)); o = d.mean() - g * s.mean()
        out[..., c] = out[..., c] * g + o
    return np.clip(out, 0, 255).astype(np.uint8)
