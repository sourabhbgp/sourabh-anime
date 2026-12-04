#!/usr/bin/env python3
"""H8: the boys cut out of the approved S1-H8 (mask = difference to the approved empty porch S0-porch-old, aligned by
ECC), a clean lane plate (boys and their shadows filled from the aligned porch plate), and the bright-afternoon
placeholder grade of the clean plate for the 1 s dissolve into scene 2 (placeholder until scene 2's real frame).
Writes drawings/H8-clean.png, drawings/H8-afternoon.png, drawings/H8-boys-mask.png (labels 1..3 = C, B, A)."""
from pathlib import Path
import cv2, numpy as np

HERE = Path(__file__).parent
BOARD = HERE.parents[1] / "board/frames"
OUT = HERE / "drawings"; OUT.mkdir(exist_ok=True)
a = cv2.imread(str(BOARD / "S1-H8.png")); b = cv2.imread(str(BOARD / "S0-porch-old.png"))
h, w = a.shape[:2]
ga, gb = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32) for x in (a, b))
m = np.ones((h, w), np.uint8); m[int(.45 * h):int(.85 * h), int(.1 * w):int(.95 * w)] = 0
wp = np.eye(2, 3, dtype=np.float32)
_, wp = cv2.findTransformECC(ga, gb, wp, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), m, 5)
bw = cv2.warpAffine(b, wp, (w, h), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
d = np.abs(a.astype(int) - bw.astype(int)).sum(2).astype(np.uint8)
y0, y1, x0, x1 = int(.45 * h), int(.88 * h), int(.05 * w), int(.98 * w)
mk = np.zeros((h, w), np.uint8)
mk[y0:y1, x0:x1] = (cv2.GaussianBlur(d[y0:y1, x0:x1], (0, 0), 2) > 45)
n, lab, st, _ = cv2.connectedComponentsWithStats(mk)
big = sorted([i for i in range(1, n) if st[i, 4] > 5000], key=lambda i: st[i, 0])   # left to right: C, B, A
labels = np.zeros((h, w), np.uint8)
for k, i in enumerate(big, 1):
    comp = (lab == i).astype(np.uint8)
    comp = cv2.morphologyEx(comp, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    # fill holes
    ff = comp.copy(); cv2.floodFill(ff, None, (0, 0), 1); comp = comp | (1 - ff)
    labels[cv2.dilate(comp, np.ones((5, 5), np.uint8)) > 0] = k
    print("boy", k, st[i])
cv2.imwrite(str(OUT / "H8-boys-mask.png"), labels)
fill = cv2.dilate((labels > 0).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
alpha = cv2.GaussianBlur(fill, (0, 0), 3)[..., None]
clean = (bw * alpha + a * (1 - alpha)).round().astype(np.uint8)
cv2.imwrite(str(OUT / "H8-clean.png"), clean)
# bright afternoon placeholder: lift, warm, less blue, a touch more saturation (one grade, whole frame)
f = clean.astype(np.float32) / 255
f = 1 - (1 - f) ** 2.6                       # lift the dusk into daylight
f[..., 0] *= 0.86; f[..., 1] *= 0.98; f[..., 2] *= 1.04      # BGR: less blue, warmer
hsv = cv2.cvtColor((np.clip(f, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
hsv[..., 1] *= 1.12
day = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)
cv2.imwrite(str(OUT / "H8-afternoon.png"), day)
S = "/private/tmp/claude-501/s/899174775384/scratchpad/h8clean.jpg"
cv2.imwrite(S, np.hstack([cv2.resize(x, (470, 836)) for x in (a, clean, day)]))

# ---- run cycle pose B (the PASSING pose, run/H8-run-pass.png, a Codex edit of S1-H8): aligned to H8, boys cut out by
# difference to the clean plate inside each boy's area (pose A box grown), labels 1..3 as pose A
p = cv2.imread(str(HERE / "run/H8-run-pass.png"))
gp = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY).astype(np.float32)
wq = np.eye(2, 3, dtype=np.float32)
_, wq = cv2.findTransformECC(ga, gp, wq, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), m, 5)
pa = cv2.warpAffine(p, wq, (w, h), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite(str(OUT / "H8-run-pass.png"), pa)
dp = cv2.GaussianBlur(np.abs(pa.astype(int) - clean.astype(int)).sum(2).astype(np.float32), (0, 0), 2)
lab_b = np.zeros((h, w), np.uint8)
for k in range(1, len(big) + 1):
    ys, xs = np.where(labels == k)
    bx0, bx1 = max(xs.min() - 60, 0), min(xs.max() + 60, w)
    by0, by1 = max(ys.min() - 40, 0), min(ys.max() + 50, h)
    sub = (dp[by0:by1, bx0:bx1] > 45).astype(np.uint8)
    sub = cv2.morphologyEx(sub, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n2, l2, s2, _ = cv2.connectedComponentsWithStats(sub)
    keep = [max(range(1, n2), key=lambda i: s2[i, 4])]          # the boy only (a regenerated gate patch is a second part)
    comp = np.isin(l2, keep).astype(np.uint8)
    ff = comp.copy(); cv2.floodFill(ff, None, (0, 0), 1); comp = comp | (1 - ff)
    comp = cv2.dilate(comp, np.ones((5, 5), np.uint8))
    lab_b[by0:by1, bx0:bx1][comp > 0] = k
    print("pass boy", k, "area", int(comp.sum()), "parts", len(keep))
cv2.imwrite(str(OUT / "H8-boys-mask-pass.png"), lab_b)
vis = pa.copy(); vis[lab_b > 0] = (0.5 * vis[lab_b > 0] + [0, 0, 127]).astype(np.uint8)
cv2.imwrite("/private/tmp/claude-501/s/899174775384/passmask.jpg", vis[int(.5 * h):int(.85 * h)])
