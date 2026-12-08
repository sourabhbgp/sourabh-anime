"""paste2 result + every denim pixel of plate or edit taken from the (registered) edit, so no old leg edge survives.
usage: paste_jeans.py plate edit paste2_mask out mask_out"""
import sys, cv2, numpy as np, scipy.ndimage as nd
P = cv2.imread(sys.argv[1]); E = cv2.imread(sys.argv[2]); M0 = cv2.imread(sys.argv[3], 0) / 255.
g = lambda x: cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32)
d0 = cv2.GaussianBlur(np.abs(g(P) - g(E)), (0, 0), 3) > 25
keep = (~nd.binary_dilation(d0, iterations=25)).astype(np.uint8)
W = np.eye(3, dtype=np.float32)
_, W = cv2.findTransformECC(g(P), g(E), W, cv2.MOTION_HOMOGRAPHY, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), keep, 5)
Er = cv2.warpPerspective(E, W, (P.shape[1], P.shape[0]), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def denim(x):
    x = x.astype(int); b, gg, r = x[..., 0], x[..., 1], x[..., 2]
    return (b > r + 8) & (b < 170) & (r < 100) | ((b < 60) & (gg < 60) & (r < 60))
j = nd.binary_dilation(denim(P) | denim(Er), iterations=8)
j = nd.binary_opening(j, iterations=3)
m = np.maximum(M0, cv2.GaussianBlur(j.astype(np.float32), (0, 0), 3))[..., None]
out = (P * (1 - m) + Er * m).round().clip(0, 255).astype(np.uint8)
cv2.imwrite(sys.argv[4], out); cv2.imwrite(sys.argv[5], (m[..., 0] * 255).astype(np.uint8))
print('mask px', int((m > .01).sum()))
