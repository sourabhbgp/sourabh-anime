"""Head registration by brute-force search (translation + scale) on blurred edge maps inside a head mask."""
import numpy as np, cv2

def edges(a):
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
    e = np.sqrt(gx * gx + gy * gy); e = cv2.GaussianBlur(e, (0, 0), 3)
    return e / (e.mean() + 1e-6)

def sim(s, dx, dy, c):
    """2x3 similarity: scale s about point c, then translate (dx, dy)"""
    return np.float32([[s, 0, (1 - s) * c[0] + dx], [0, s, (1 - s) * c[1] + dy]])

def search(src, ref, mask, c, rng=24, srange=(0.96, 1.04), sstep=0.01):
    """find (s, dx, dy) so warp(src) matches ref on mask; returns (M, err, (s,dx,dy))"""
    es, er = edges(src), edges(ref); w = (mask > 0).astype(np.float32); n = w.sum()
    best = None
    def err(s, dx, dy):
        M = sim(s, dx, dy, c); ws = cv2.warpAffine(es, M, es.shape[::-1], flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return float((np.abs(ws - er) * w).sum() / n)
    for s in np.arange(srange[0], srange[1] + 1e-9, sstep):
        for dy in range(-rng, rng + 1, 3):
            for dx in range(-rng, rng + 1, 3):
                e = err(s, dx, dy)
                if best is None or e < best[0]: best = (e, s, dx, dy)
    e, s, dx, dy = best
    # refine
    for step, ss in ((1.0, 0.004), (0.33, 0.0015)):
        imp = True
        while imp:
            imp = False
            for ds_, ddx, ddy in ((ss, 0, 0), (-ss, 0, 0), (0, step, 0), (0, -step, 0), (0, 0, step), (0, 0, -step)):
                e2 = err(s + ds_, dx + ddx, dy + ddy)
                if e2 < e - 1e-6: e, s, dx, dy = e2, s + ds_, dx + ddx, dy + ddy; imp = True
    return sim(s, dx, dy, c), e, (round(float(s), 4), round(float(dx), 2), round(float(dy), 2))
