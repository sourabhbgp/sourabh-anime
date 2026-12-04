"""Register EDIT to BASE (ECC affine on REG boxes), save the warped edit. usage: reg.py BASE EDIT OUT "x0,y0,x1,y1;..." """
import cv2, numpy as np, sys
B = cv2.imread(sys.argv[1]); E = cv2.imread(sys.argv[2]); H, W = B.shape[:2]
if E.shape[:2] != (H, W): E = cv2.resize(E, (W, H), interpolation=cv2.INTER_LANCZOS4)
reg = np.zeros((H, W), np.uint8)
for b in sys.argv[4].split(";"):
    x0, y0, x1, y1 = (int(v) for v in b.split(",")); reg[y0:y1, x0:x1] = 255
A = np.eye(2, 3, dtype=np.float32)
cc, A = cv2.findTransformECC(cv2.cvtColor(B, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255,
                             cv2.cvtColor(E, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, A, cv2.MOTION_AFFINE,
                             (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), reg, 5)
print("ecc", round(cc, 4), np.round(A, 4).tolist())
cv2.imwrite(sys.argv[3], cv2.warpAffine(E, A, (W, H), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE))
