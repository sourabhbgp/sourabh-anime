"""register2.py <cell> <out> : fit a sheet cell to the FACE-LOW base crop (x0 800, y0 200, size 540 in 1672 px; 2x = 1080)
by SIFT matches on the parts that must not move (forehead, bindi, nose, ear, jaw line, hair at the sides), excluding the
features (brows, eyes, cheeks, mouth). Model = uniform scale + shift only (RANSAC), never a warp or turn.
Writes the cell resampled into base space (1080 square, RGB, colour matched on the fit zone) and prints the fit."""
import sys, os
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
X0, Y0, S = 800, 200, 540; N = S * 2
base = np.asarray(Image.open(os.path.join(HERE, 'LOW-base-reg.png')).convert('RGB').crop((X0*2, Y0*2, X0*2+N, Y0*2+N)), np.float32)
cell = Image.open(sys.argv[1]).convert('RGB'); cw, ch = cell.size
cellN = np.asarray(cell.resize((N, int(round(ch * N / cw))), Image.LANCZOS), np.float32)   # pre-scale to about base size
k0 = N / cw
FEAT = [(60, 85, 460, 260), (110, 260, 460, 480)]   # crop px (540): brows+eyes, cheeks+mouth+chin (changes)
def g(a): return cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
def allowed(pts):
    ok = np.ones(len(pts), bool)
    for x0, y0, x1, y1 in FEAT:
        ok &= ~((pts[:, 0] > x0*2) & (pts[:, 0] < x1*2) & (pts[:, 1] > y0*2) & (pts[:, 1] < y1*2))
    # keep the nose (it never changes)
    nose = (pts[:, 0] > 330) & (pts[:, 0] < 600) & (pts[:, 1] > 400) & (pts[:, 1] < 640)
    return ok | nose
sift = cv2.SIFT_create(6000)
kb, db = sift.detectAndCompute(g(base), None); kc, dc = sift.detectAndCompute(g(cellN), None)
m = cv2.BFMatcher().knnMatch(dc, db, k=2); good = [a for a, b in m if a.distance < 0.75 * b.distance]
pc = np.float32([kc[a.queryIdx].pt for a in good]); pb = np.float32([kb[a.trainIdx].pt for a in good])
sel = allowed(pb); pc, pb = pc[sel], pb[sel]
rng = np.random.default_rng(0); best = None
for _ in range(3000):
    i, j = rng.choice(len(pc), 2, replace=False); d1 = np.linalg.norm(pc[i]-pc[j])
    if d1 < 40: continue
    s = np.linalg.norm(pb[i]-pb[j]) / d1; t = pb[i] - s * pc[i]
    if not 0.8 < s < 1.25: continue   # round 1: a cluster of repeated keypoints gave a degenerate fit (scale 0)
    r = np.linalg.norm(pc * s + t - pb, axis=1); inl = r < 3
    if best is None or inl.sum() > best[0]: best = (inl.sum(), inl)
inl = best[1]; A = np.c_[np.r_[pc[inl, 0], pc[inl, 1]], np.r_[np.ones(inl.sum()), np.zeros(inl.sum())], np.r_[np.zeros(inl.sum()), np.ones(inl.sum())]]
sol = np.linalg.lstsq(A, np.r_[pb[inl, 0], pb[inl, 1]], rcond=None)[0]; s, tx, ty = sol
res = np.linalg.norm(pc[inl] * s + [tx, ty] - pb[inl], axis=1)
M = np.float32([[s, 0, tx], [0, s, ty]])
W = cv2.warpAffine(cellN, M, (N, N), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
zone = np.zeros((N, N), bool); zone[60:-60, 60:-60] = True
for x0, y0, x1, y1 in FEAT: zone[y0*2:y1*2, x0*2:x1*2] = False
for c in range(3):
    gg, o = np.polyfit(W[..., c][zone][::7], base[..., c][zone][::7], 1); gg = min(max(gg, 0.9), 1.1)
    W[..., c] = W[..., c] * gg + (base[..., c][zone].mean() - (W[..., c][zone] * gg).mean())
W = np.clip(W, 0, 255); Image.fromarray(W.astype(np.uint8)).save(sys.argv[2])
print('%-14s scale %.4f (of cell px %.4f) shift %.1f,%.1f inliers %d/%d resid %.2f px  zone-err %.2f' % (
    os.path.basename(sys.argv[1]), s, s*k0, tx, ty, inl.sum(), len(pc), res.mean(), np.abs(W - base).mean(2)[zone].mean()))
