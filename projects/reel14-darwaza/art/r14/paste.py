"""Register a Codex edit to the locked plate (ECC affine on everything outside the change box) and paste back only
the changed region with one feathered mask. Usage: paste.py plate edit out mask_out box(y0,y1,x0,x1)..."""
import sys, cv2, numpy as np, scipy.ndimage as nd
plate_p, edit_p, out_p, mask_p = sys.argv[1:5]
boxes = [tuple(map(int, b.split(','))) for b in sys.argv[5:]]
P = cv2.imread(plate_p); E = cv2.imread(edit_p)
g = lambda x: cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32)
keep = np.ones(P.shape[:2], np.uint8)
for y0, y1, x0, x1 in boxes: keep[y0:y1, x0:x1] = 0
W = np.eye(2, 3, dtype=np.float32)
_, W = cv2.findTransformECC(g(P), g(E), W, cv2.MOTION_AFFINE,
                            (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), keep, 5)
Er = cv2.warpAffine(E, W, (P.shape[1], P.shape[0]), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP,
                    borderMode=cv2.BORDER_REPLICATE)
# residual outside the boxes (registration quality)
yy, xx = np.mgrid[0:P.shape[0], 0:P.shape[1]]
pts = np.stack([xx, yy, np.ones_like(xx)], -1).astype(np.float32)
disp = np.linalg.norm(pts @ W.T - np.stack([xx, yy], -1), axis=-1)
print('affine', W.round(4).tolist(), 'max shift px', round(float(disp.max()), 2))
d = cv2.GaussianBlur(np.abs(P.astype(float) - Er.astype(float)).mean(2), (0, 0), 2) > 14
box = 1 - keep
d = d & (box > 0)
d = nd.binary_closing(d, iterations=8); d = nd.binary_fill_holes(d); d = nd.binary_dilation(d, iterations=10)
d = d & (nd.binary_erosion(box, iterations=2))
m = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 4)[..., None]
m[box[..., None] == 0] = 0
out = (P * (1 - m) + Er * m).round().clip(0, 255).astype(np.uint8)
cv2.imwrite(out_p, out); cv2.imwrite(mask_p, (m[..., 0] * 255).astype(np.uint8))
diff_out = np.abs(out.astype(int) - P.astype(int)).max(2)[keep > 0]
print('changed px outside boxes:', int((diff_out > 0).sum()), ' mask area px:', int((m > 0.01).sum()))
