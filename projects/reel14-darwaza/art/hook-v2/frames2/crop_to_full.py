"""Register a Codex crop edit (CW x CH at X0,Y0, any size) to that crop of FRAME on the boxes REG (full coords,
inside the crop), downscale it and put it into a copy of FRAME. usage: crop_to_full.py FRAME X0,Y0,CW,CH EDIT OUT REG"""
import cv2, numpy as np, sys
F = cv2.imread(sys.argv[1]); X0, Y0, CW, CH = (int(v) for v in sys.argv[2].split(",")); E = cv2.imread(sys.argv[3])
S = 3; base = cv2.resize(F[Y0:Y0 + CH, X0:X0 + CW], (CW * S, CH * S), interpolation=cv2.INTER_LANCZOS4)
E = cv2.resize(E, (CW * S, CH * S), interpolation=cv2.INTER_AREA)
reg = np.zeros(base.shape[:2], np.uint8)
for b in sys.argv[5].split(";"):
    x0, y0, x1, y1 = (int(v) for v in b.split(",")); reg[(y0 - Y0) * S:(y1 - Y0) * S, (x0 - X0) * S:(x1 - X0) * S] = 255
g = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
A = np.eye(2, 3, dtype=np.float32)
cc, A = cv2.findTransformECC(g(base), g(E), A, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), reg, 5)
print("ecc", round(cc, 4), np.round(A, 3).tolist())
Wd = cv2.warpAffine(E, A, (CW * S, CH * S), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
O = F.copy(); O[Y0:Y0 + CH, X0:X0 + CW] = cv2.resize(Wd, (CW, CH), interpolation=cv2.INTER_AREA)
import os
if os.environ.get("PASTE"):   # only this box comes from the edit (feathered), the rest stays FRAME
    a = np.zeros(F.shape[:2], np.float32); x0, y0, x1, y1 = (int(v) for v in os.environ["PASTE"].split(",")); a[y0:y1, x0:x1] = 1
    a = cv2.GaussianBlur(a, (0, 0), 4); a[:Y0] = 0; a[Y0 + CH:] = 0; a[:, :X0] = 0; a[:, X0 + CW:] = 0
    O = (O * a[..., None] + F * (1 - a[..., None])).round().astype(np.uint8)
cv2.imwrite(sys.argv[4], O)
