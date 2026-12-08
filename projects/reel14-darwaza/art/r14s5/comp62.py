import cv2, numpy as np, scipy.ndimage as nd, sys
A = cv2.imread('raw/S5-06-A.png'); B = cv2.imread('raw/S5-06-62B.png')
B = cv2.resize(B, (A.shape[1], A.shape[0]), interpolation=cv2.INTER_LANCZOS4)
W_ID = True
g = lambda x: cv2.GaussianBlur(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32), (0,0), 1.2)
room = np.zeros(A.shape[:2], np.uint8); room[:, :330] = 1; room[:140, :] = 1; room[1380:, 330:520] = 0
W = np.eye(2, 3, dtype=np.float32)
_, W = cv2.findTransformECC(g(A), g(B), W, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), room, 5)
h, w = A.shape[:2]
pts = np.array([[0,0],[w,0],[0,h],[w,h]], np.float32)
print('room shift px', np.abs(pts @ W[:, :2].T + W[:, 2] - pts).max().round(2))
Br = B.copy() if W_ID else cv2.warpAffine(B, W, (w, h), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
d = cv2.GaussianBlur(np.abs(A.astype(float) - Br.astype(float)).mean(2), (0,0), 2) > 12
d = nd.binary_opening(d, iterations=2)
lab, n = nd.label(d); sizes = nd.sum(d, lab, range(1, n+1))
d = np.isin(lab, 1 + np.where(sizes > 3000)[0])
d = nd.binary_closing(d, iterations=12); d = nd.binary_fill_holes(d); d = nd.binary_dilation(d, iterations=12)
d[1180:, 640:] = False; d[1390:, 490:] = False   # tumbler, photo and stool stay the 55b plate pixels
def cream(x):
    hsv = cv2.cvtColor(x, cv2.COLOR_BGR2HSV)
    return (hsv[..., 2] > 150) & (hsv[..., 1] < 95)
ch = cream(A) | cream(B)                       # the white plastic chair (either drawing): keep the 55b plate's chair
ch = nd.binary_opening(ch, iterations=3); ch = nd.binary_dilation(ch, iterations=2)
yy = np.arange(A.shape[0])[:, None]
ch &= (yy > 900)                               # the chair only (below her shoulders; no face or hair highlights)
d = d & ~ch
d = nd.binary_opening(d, iterations=3)
m = cv2.GaussianBlur(d.astype(np.float32), (0,0), 2)[..., None]
out = (A * (1 - m) + Br * m).round().clip(0, 255).astype(np.uint8)
cv2.imwrite('S5-06-62-comp.png', out); cv2.imwrite('S5-06-62-mask.png', (m[..., 0]*255).astype(np.uint8))
ys, xs = np.where(m[..., 0] > 0.01); print('mask bbox', xs.min(), ys.min(), xs.max(), ys.max(), 'area', len(xs))
outside = m[..., 0] < 0.001
print('changed px outside mask', int((np.abs(out.astype(int) - A.astype(int)).max(2)[outside] > 0).sum()))
