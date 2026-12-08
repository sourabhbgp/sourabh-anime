"""Register an edit (raw) to its locked base, then paste back only a feathered region.
usage: ../../.venv-parler/bin/python art/s5/paste.py base raw out x0 y0 x1 y1 [feather] [ellipse]
Registration: similarity (ECC, MOTION_AFFINE) on the area OUTSIDE the box, so the pasted part sits where the base is."""
import sys, os, cv2, numpy as np
base, raw, out = sys.argv[1:4]
x0, y0, x1, y1 = map(int, sys.argv[4:8])
f = int(sys.argv[8]) if len(sys.argv) > 8 else 24
ell = len(sys.argv) > 9 and sys.argv[9] == "ellipse"
B = cv2.imread(base); R = cv2.imread(raw)
R = cv2.resize(R, (B.shape[1], B.shape[0]), interpolation=cv2.INTER_LANCZOS4)
s = 0.5
gb = cv2.resize(cv2.cvtColor(B, cv2.COLOR_BGR2GRAY), None, fx=s, fy=s).astype(np.float32)
gr = cv2.resize(cv2.cvtColor(R, cv2.COLOR_BGR2GRAY), None, fx=s, fy=s).astype(np.float32)
mask = np.full(gb.shape, 255, np.uint8); mask[int(y0*s):int(y1*s), int(x0*s):int(x1*s)] = 0
W = np.eye(2, 3, dtype=np.float32)
try:
    _, W = cv2.findTransformECC(gb, gr, W, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mask, 5)
except cv2.error as e:
    print("ECC failed, identity:", e)
W[:, 2] /= s
Ra = cv2.warpAffine(R, W, (B.shape[1], B.shape[0]), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
m = np.zeros(B.shape[:2], np.float32)
if ell: cv2.ellipse(m, ((x0+x1)//2, (y0+y1)//2), ((x1-x0)//2 - f, (y1-y0)//2 - f), 0, 0, 360, 1, -1)
else: m[y0+f:y1-f, x0+f:x1-f] = 1
m = cv2.GaussianBlur(m, (0, 0), f/2)[..., None]
o = (Ra * m + B * (1 - m)).astype(np.uint8)
d, n = os.path.dirname(out) or ".", os.path.basename(out)
tmp = os.path.join(d, "." + n[:-4] + ".tmp.png"); cv2.imwrite(tmp, o); os.replace(tmp, out)
outside = (1 - m[..., 0]) > 0.99
print("ok", out, "shift", W[:, 2].round(1).tolist(), "scale", round(float(np.hypot(W[0,0], W[1,0])), 4),
      "resid outside box", round(float(np.abs(Ra.astype(int) - B.astype(int))[outside].mean()), 2))
