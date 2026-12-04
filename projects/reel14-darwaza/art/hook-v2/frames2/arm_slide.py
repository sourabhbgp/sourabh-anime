"""Slide the whole arm layer of FRAME (mask MASK, wall shadow = FRAME/PLATE outside the mask) by (DX,DY) onto PLATE.
usage: arm_slide.py PLATE FRAME MASK OUT DX DY"""
import cv2, numpy as np, sys, os
P = cv2.imread(sys.argv[1]).astype(np.float32); F = cv2.imread(sys.argv[2]).astype(np.float32); m = cv2.imread(sys.argv[3], 0).astype(np.float32) / 255
out_p = sys.argv[4]; dx, dy = float(sys.argv[5]), float(sys.argv[6]); H, W = m.shape
A = np.float32([[1, 0, dx], [0, 1, dy]])
r = np.where(m > 0, 1.0, np.clip(F.mean(2) / np.maximum(P.mean(2), 1), 0.4, 1.0)).astype(np.float32)
r2 = cv2.warpAffine(r, A, (W, H), flags=cv2.INTER_LINEAR, borderValue=1.0); r2 = cv2.GaussianBlur(cv2.erode(r2, np.ones((7, 7), np.uint8)), (0, 0), 6); r2 = np.minimum(1.0, r2 + 0.0)
lay = cv2.warpAffine(F * m[..., None], A, (W, H), flags=cv2.INTER_LANCZOS4); a = cv2.warpAffine(m, A, (W, H), flags=cv2.INTER_LINEAR)
# the arm entered at the left edge: extend it by replicating the edge column under the shifted layer
lay_e = cv2.warpAffine(F * m[..., None], A, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
a_e = cv2.warpAffine(m, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
lay, a = lay_e, np.clip(a_e, 0, 1)
out = lay + P * r2[..., None] * (1 - a[..., None])
out = out.round().clip(0, 255).astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png")); cv2.imwrite(tmp, out); os.replace(tmp, out_p)
cv2.imwrite(out_p.replace(".png", "-mask.png"), ((a > 0.01) * 255).astype(np.uint8))
print("tip", 472 + dx, 722 + dy)
