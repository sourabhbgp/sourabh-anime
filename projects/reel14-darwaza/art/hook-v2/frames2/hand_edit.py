"""Paste a hand edit drawn on a 3x crop back onto the full frame. usage:
hand_edit.py BASE_FULL X0,Y0 EDIT_CROP OUT ZONE(x0,y0,x1,y1 in 3x-crop coords) [THR]
The 3x crop of BASE at (X0,Y0) is the registration target; the edit is ECC-registered outside the zone; the matte =
difference inside the zone (closed, holes filled, grown), mapped back to full size; outside it BASE is untouched."""
import cv2, numpy as np, sys, os
B = cv2.imread(sys.argv[1]); X0, Y0 = (int(v) for v in sys.argv[2].split(",")); E = cv2.imread(sys.argv[3]); out_p = sys.argv[4]
zx0, zy0, zx1, zy1 = (int(v) for v in sys.argv[5].split(",")); thr = int(sys.argv[6]) if len(sys.argv) > 6 else 28
cw, ch, S = int(os.environ.get("CW", 420)), int(os.environ.get("CH", 280)), int(os.environ.get("S", 3))
crop = B[Y0:Y0 + ch, X0:X0 + cw]; base3 = cv2.resize(crop, (cw * S, ch * S), interpolation=cv2.INTER_LANCZOS4)
E = cv2.resize(E, (cw * S, ch * S), interpolation=cv2.INTER_AREA)
zone = np.zeros((ch * S, cw * S), np.uint8); zone[zy0:zy1, zx0:zx1] = 1
reg = (1 - zone).astype(np.uint8) * 255
A = np.eye(2, 3, dtype=np.float32)
g = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
cc, A = cv2.findTransformECC(g(base3), g(E), A, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), reg, 5)
print("ecc", round(cc, 4))
Wd = cv2.warpAffine(E, A, (cw * S, ch * S), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
d = cv2.GaussianBlur(np.abs(Wd.astype(int) - base3.astype(int)).max(2).astype(np.uint8), (0, 0), 3)
m = ((d > thr) & (zone > 0)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [i for i in range(1, n) if st[i, 4] > 2000]).astype(np.uint8)
ff = np.pad(m, 1); cv2.floodFill(ff, None, (0, 0), 1); m = m | (1 - ff[1:-1, 1:-1])
m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))) & zone
small = cv2.resize(Wd, (cw, ch), interpolation=cv2.INTER_AREA)
ms = cv2.resize(m.astype(np.float32), (cw, ch), interpolation=cv2.INTER_AREA)
a = cv2.GaussianBlur(ms, (0, 0), 1.2); a[cv2.resize(zone, (cw, ch), interpolation=cv2.INTER_NEAREST) == 0] = 0
full_a = np.zeros(B.shape[:2], np.float32); full_a[Y0:Y0 + ch, X0:X0 + cw] = a
full_e = B.copy(); full_e[Y0:Y0 + ch, X0:X0 + cw] = small
out = (full_e * full_a[..., None] + B * (1 - full_a[..., None])).round().astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p); cv2.imwrite(out_p.replace(".png", "-mask.png"), (full_a > 0).astype(np.uint8) * 255)
dd = np.abs(out.astype(int) - B.astype(int)).max(2)
ys, xs = np.where(full_a > 0); print("matte box", xs.min(), xs.max(), ys.min(), ys.max(), "max diff outside", int(dd[full_a == 0].max()))
