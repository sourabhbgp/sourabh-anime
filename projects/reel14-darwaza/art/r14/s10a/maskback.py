"""align new to old (ECC affine), keep new only inside a feathered box (her), old pixels elsewhere"""
import sys, cv2, numpy as np
old_p, new_p, out_p, x0, y0, x1, y1 = sys.argv[1:8]
x0, y0, x1, y1 = map(int, (x0, y0, x1, y1))
old = cv2.imread(old_p); new = cv2.imread(new_p)
if new.shape != old.shape:
    new = cv2.resize(new, (old.shape[1], old.shape[0]), interpolation=cv2.INTER_LANCZOS4)
g0 = cv2.cvtColor(old, cv2.COLOR_BGR2GRAY).astype(np.float32); g1 = cv2.cvtColor(new, cv2.COLOR_BGR2GRAY).astype(np.float32)
m = np.ones_like(g0, np.uint8); m[y0:y1, x0:x1] = 0          # align on everything except her
W = np.eye(2, 3, dtype=np.float32)
cc, W = cv2.findTransformECC(g0, g1, W, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), m, 5)
al = cv2.warpAffine(new, W, (old.shape[1], old.shape[0]), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
print("ecc", round(cc, 4), "shift", W[:, 2].round(2), "scale", W[0, 0].round(4), W[1, 1].round(4))
a = np.zeros(g0.shape, np.float32); a[y0:y1, x0:x1] = 1
a = cv2.GaussianBlur(a, (0, 0), float(sys.argv[8]) if len(sys.argv) > 8 else 6)[..., None]
out = (al * a + old * (1 - a)).astype(np.uint8)
cv2.imwrite(out_p, out)
d = np.abs(out.astype(int) - old.astype(int)).sum(2)
ys, xs = np.where(d > 8); print("changed box", xs.min(), ys.min(), xs.max(), ys.max())
