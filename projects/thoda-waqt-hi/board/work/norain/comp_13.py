"""S2-13a1/a2: keep S2-13a's own pixels left of a min-difference seam (inside x 520..655, left of the old door edge at
about x 660); the new door + revealed side right of it, from the Codex in-between."""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
A = np.asarray(Image.open("frames/S2-13a.png").convert("RGB")).astype(np.float32)
H, W = A.shape[:2]
X0, X1 = 520, 655
for k in ["S2-13a1", "S2-13a2"]:
    R = np.asarray(Image.open("work/%s-raw.png" % k).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
    best = None
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            Rs = ndi.shift(R, (dy, dx, 0), order=0, mode="nearest")
            c = np.abs(Rs[:, 300:640] - A[:, 300:640]).mean()
            if best is None or c < best[0]:
                best = (c, dx, dy)
    c, dx, dy = best
    R = ndi.shift(R, (dy, dx, 0), order=0, mode="nearest")
    cost = ndi.gaussian_filter(np.abs(R - A).sum(axis=2), 1.5)[:, X0:X1]
    # dynamic programming vertical seam
    n = X1 - X0
    acc = cost.copy(); back = np.zeros((H, n), np.int64)
    for y in range(1, H):
        prev = acc[y - 1]
        cand = np.stack([np.r_[np.inf, prev[:-1]], prev, np.r_[prev[1:], np.inf]])
        j = cand.argmin(axis=0)
        back[y] = j - 1
        acc[y] += cand[j, np.arange(n)]
    seam = np.zeros(H, np.int64); seam[-1] = acc[-1].argmin()
    for y in range(H - 1, 0, -1):
        seam[y - 1] = seam[y] + back[y, seam[y]]
    m = np.zeros((H, W), np.uint8)
    for y in range(H):
        m[y, X0 + seam[y]:] = 255
    a = np.asarray(Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)[..., None] / 255
    out = A * (1 - a) + R * a
    Image.fromarray(out.round().clip(0, 255).astype(np.uint8)).save("work/%s.png" % k)
    print(k, "shift", dx, dy, "seam mean cost %.1f" % (cost[np.arange(H), seam].mean() / 3), "seam x range", X0 + seam.min(), X0 + seam.max())
