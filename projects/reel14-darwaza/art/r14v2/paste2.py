"""Register a Codex edit to the locked plate (ECC affine, homography fallback) and paste back only the changed
object (largest diff components), feathered, never clipped to a box (no straight seams).
Usage: paste2.py plate edit out mask_out thr dil feather [exclude y0,y1,x0,x1 ...]"""
import sys, cv2, numpy as np, scipy.ndimage as nd
plate_p, edit_p, out_p, mask_p = sys.argv[1:5]
thr, dil, fe = float(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7])
ex = [tuple(map(int, b.split(','))) for b in sys.argv[8:]]
P = cv2.imread(plate_p); E = cv2.imread(edit_p)
g = lambda x: cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32)
# first pass: rough diff to exclude the object from registration
d0 = cv2.GaussianBlur(np.abs(g(P) - g(E)), (0, 0), 3) > 25
keep = (~nd.binary_dilation(d0, iterations=25)).astype(np.uint8)
W = np.eye(3, dtype=np.float32)
_, W = cv2.findTransformECC(g(P), g(E), W, cv2.MOTION_HOMOGRAPHY,
                            (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), keep, 5)
Er = cv2.warpPerspective(E, W, (P.shape[1], P.shape[0]), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_REPLICATE)
yy, xx = np.mgrid[0:P.shape[0], 0:P.shape[1]].astype(np.float32)
pts = np.stack([xx, yy, np.ones_like(xx)], -1) @ W.T
disp = np.linalg.norm(pts[..., :2] / pts[..., 2:] - np.stack([xx, yy], -1), axis=-1)
res = np.abs(g(P) - g(Er))[keep > 0]
print('max shift px', round(float(disp.max()), 2), ' median residual outside object', round(float(np.median(res)), 2))
d = cv2.GaussianBlur(np.abs(P.astype(float) - Er.astype(float)).mean(2), (0, 0), 2) > thr
for y0, y1, x0, x1 in ex: d[y0:y1, x0:x1] = False
d = nd.binary_opening(d, iterations=2)
lab, n = nd.label(d)
if n:
    sizes = nd.sum(d, lab, range(1, n + 1))
    d = np.isin(lab, 1 + np.where(sizes > 0.02 * sizes.max())[0])
d = nd.binary_closing(d, iterations=10); d = nd.binary_fill_holes(d); d = nd.binary_dilation(d, iterations=dil)
m = cv2.GaussianBlur(d.astype(np.float32), (0, 0), fe)[..., None]
out = (P * (1 - m) + Er * m).round().clip(0, 255).astype(np.uint8)
cv2.imwrite(out_p, out); cv2.imwrite(mask_p, (m[..., 0] * 255).astype(np.uint8))
print('mask area px:', int((m > 0.01).sum()))
