"""register the 'u' mouth drawing (Codex edit of the 800 px crop at (250, 520) of the his plate) and keep only the lips"""
import numpy as np, cv2
import scipy.ndimage as nd
from PIL import Image
A = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/art/"
P = np.asarray(Image.open(A + "r14n-s9/ref/his-plate.png").convert("RGB"), np.float32); H, W = P.shape[:2]
ox, oy, n = 250, 520, 800
im = np.asarray(Image.open(A + "r14n-s9/raw/b04c-mouth-u.png").convert("RGB").resize((n, n), Image.LANCZOS), np.float32)
big = P.copy(); big[oy:oy + n, ox:ox + n] = im
mm = np.asarray(Image.open(A + "r14m-s9/feat/b04d-mouth-mask.png").convert("L"), np.float32) / 255
ys, xs = np.where(mm > 0.05); print("old mouth mask bbox x", xs.min(), xs.max(), "y", ys.min(), ys.max())
g0 = cv2.cvtColor(P.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
g1 = cv2.cvtColor(big.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
m = np.zeros((H, W), np.uint8); m[oy:oy + n, ox:ox + n] = 1
m[ys.min() - 40:ys.max() + 40, xs.min() - 40:xs.max() + 40] = 0
w = np.eye(2, 3, dtype=np.float32)
cc, w = cv2.findTransformECC(g0, g1, w, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), m, 5)
R = cv2.warpAffine(big, w, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
print("cc %.4f" % cc, np.round(w, 3).tolist())
d = cv2.GaussianBlur(np.abs(R - P).mean(2), (0, 0), 1.5)
B = np.zeros((H, W), bool); B[ys.min() - 30:ys.max() + 30, xs.min() - 30:xs.max() + 30] = True
k = (d > 14) & B
lab, nl = nd.label(k); sz = nd.sum(k, lab, range(1, nl + 1)); k = np.isin(lab, 1 + np.where(sz > 80)[0])
k = nd.binary_fill_holes(nd.binary_closing(k, iterations=4)); k = nd.binary_dilation(k, iterations=5)
f = cv2.GaussianBlur(k.astype(np.float32), (0, 0), 2.5)
out = P * (1 - f[..., None]) + R * f[..., None]
Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(A + "r14n-s9/feat/b04c-mouth-u.png")
Image.fromarray((f * 255).astype(np.uint8)).save(A + "r14n-s9/feat/b04c-mouth-u-mask.png")
y0, y1, x0, x1 = ys.min() - 60, ys.max() + 60, xs.min() - 80, xs.max() + 80
row = np.concatenate([P[y0:y1, x0:x1], out[y0:y1, x0:x1]], 1)
Image.fromarray(np.clip(row, 0, 255).astype(np.uint8)).resize(((x1 - x0) * 4, (y1 - y0) * 2)).save(
    "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14n/parts/n9/work/mouth-u.png")
print("mask px", int(k.sum()))
