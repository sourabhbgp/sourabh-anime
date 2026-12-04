"""H7c: add one motion smear behind the cut-out hand: the hand layer blurred along the swing path (it came from the
upper right), at low opacity, under the sharp hand. usage: smear.py PLATE HANDCOMP HANDMASK OUT DX DY"""
import cv2, numpy as np, sys, os
P = cv2.imread(sys.argv[1]).astype(np.float32); C = cv2.imread(sys.argv[2]).astype(np.float32)
M = (cv2.imread(sys.argv[3], 0) > 0).astype(np.float32); out_p = sys.argv[4]; dx, dy = float(sys.argv[5]), float(sys.argv[6])
H, W = M.shape
acc = np.zeros_like(C); aacc = np.zeros_like(M); N = int(os.environ.get("NSTEP", 24))
for i in range(1, N + 1):
    t = i / N; w = (1 - t) ** 1.5
    A = np.float32([[1, 0, dx * t], [0, 1, dy * t]])
    acc += cv2.warpAffine(C * M[..., None], A, (W, H)) * w
    aacc += cv2.warpAffine(M, A, (W, H)) * w
norm = sum((1 - i / N) ** 1.5 for i in range(1, N + 1))
col = acc / np.maximum(aacc[..., None], 1e-3)
a = np.clip(aacc / norm * 1.6, 0, 1) * float(os.environ.get("OPAC", 0.42))
a = cv2.GaussianBlur(a, (0, 0), 4)
base = col * a[..., None] + P * (1 - a[..., None])
am = cv2.GaussianBlur(M, (0, 0), 1.0); am[M == 0] = 0
out = (C * am[..., None] + base * (1 - am[..., None])).round().clip(0, 255).astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p)
print("changed px", int((np.abs(out.astype(int) - P.astype(int)).max(2) > 0).sum()))
