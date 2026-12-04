"""Move the boys layer along the lane: scale the pasted boys (label mask) about the lane's vanishing point.
usage: scale_layer_vp.py PLATE COMP MASK S OUT   (VP = 0.935 W, 0.495 H as the v6 builder)"""
import cv2, numpy as np, sys, os
P = cv2.imread(sys.argv[1]); C = cv2.imread(sys.argv[2]); M = cv2.imread(sys.argv[3], 0); s = float(sys.argv[4]); out_p = sys.argv[5]
H, W = P.shape[:2]; vx, vy = 0.935 * W, 0.495 * H
A = np.float32([[s, 0, vx * (1 - s)], [0, s, vy * (1 - s)]])
a = cv2.GaussianBlur((M > 0).astype(np.float32), (0, 0), 1.5); a[M == 0] = 0
lay = cv2.warpAffine(C.astype(np.float32) * a[..., None], A, (W, H), flags=cv2.INTER_AREA)
aw = cv2.warpAffine(a, A, (W, H), flags=cv2.INTER_AREA)
Mw = cv2.warpAffine(M, A, (W, H), flags=cv2.INTER_NEAREST)
out = (lay + P * (1 - aw[..., None])).round().clip(0, 255).astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p); cv2.imwrite(out_p.replace(".png", "-mask.png"), Mw)
for k in range(1, Mw.max() + 1):
    yy, xx = np.where(Mw == k); print("boy", k, "x", xx.min(), xx.max(), "y", yy.min(), yy.max())
print("max diff outside", int(np.abs(out.astype(int) - P.astype(int)).max(2)[aw == 0].max()))
