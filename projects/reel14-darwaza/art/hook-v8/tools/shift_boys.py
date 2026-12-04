"""H6c2: move the two near boys of H6c DX px sideways over a clean (boy-free) plate; everything else stays H6c.
usage: shift_boys.py H6C CLEAN OUT DX"""
import cv2, numpy as np, sys, os
b_p, c_p, out_p, dx = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
B = cv2.imread(b_p); Cl = cv2.imread(c_p); H, W = B.shape[:2]
if Cl.shape[:2] != (H, W): Cl = cv2.resize(Cl, (W, H), interpolation=cv2.INTER_LANCZOS4)
reg = np.zeros((H, W), np.uint8); reg[:760] = 255; reg[400:1040, 110:450] = 0      # sky, house, door; not the ringer
A = np.eye(2, 3, dtype=np.float32)
cc, A = cv2.findTransformECC(cv2.cvtColor(B, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255,
                             cv2.cvtColor(Cl, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, A, cv2.MOTION_AFFINE,
                             (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), reg, 5)
Cw = cv2.warpAffine(Cl, A, (W, H), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
d = cv2.GaussianBlur(np.abs(B.astype(int) - Cw.astype(int)).max(2).astype(np.uint8), (0, 0), 1.5)
R = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../refs/ringer_lock.npy")).astype(np.uint8)
m = (d > 22).astype(np.uint8); m[:770] = 0; m[R > 0] = 0                      # boys only (never the ringer)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
n, l, st, _ = cv2.connectedComponentsWithStats(m)
keep = [i for i in range(1, n) if st[i, 4] > 4000]; m = np.isin(l, keep).astype(np.uint8)
for cb in [c for c in os.environ.get('CUTS', '').split(';') if c]:   # stray background pieces (orig coords)
    x0, y0, x1, y1 = (int(v) for v in cb.split(',')); m[y0:y1, x0:x1] = 0
for ab in [c for c in os.environ.get('ADDS', '').split(';') if c]:   # holes inside a boy (orig coords)
    x0, y0, x1, y1 = (int(v) for v in ab.split(',')); m[y0:y1, x0:x1] = 1
ff = np.pad(m, 1).copy(); cv2.floodFill(ff, None, (0, 0), 1); m = m | (1 - ff[1:-1, 1:-1]).astype(np.uint8)
m = cv2.erode(m, np.ones((3, 3), np.uint8))
M = np.float32([[1, 0, dx], [0, 1, 0]])
ms = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_NEAREST); Bs = cv2.warpAffine(B, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
zone = cv2.dilate(m | ms, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
za = cv2.GaussianBlur(zone.astype(np.float32), (0, 0), 6) * zone                     # soft edge B -> clean plate
sb = np.zeros((H, W), np.float32); sb[990:1340, 360:740] = 1                          # revealed stair strip: all clean plate
sb = cv2.GaussianBlur(sb, (0, 0), 4); za = np.maximum(za, sb)
za[(R > 0) & (ms == 0)] = 0                                                          # the ringer stays H6c
base = (Cw * za[..., None] + B * (1 - za[..., None]))
ba = cv2.GaussianBlur(ms.astype(np.float32), (0, 0), 0.8) * cv2.dilate(ms, np.ones((3, 3), np.uint8))
ba[cv2.erode(ms, np.ones((5, 5), np.uint8)) > 0] = 1                                # boy interiors fully opaque
out = (Bs * ba[..., None] + base * (1 - ba[..., None])).round().astype(np.uint8)
if os.environ.get('MASKOUT'):
    ov = B.copy(); ov[m > 0] = (ov[m > 0] * 0.5 + np.array([0, 0, 255]) * 0.5).astype(np.uint8); cv2.imwrite(os.environ['MASKOUT'], ov)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p)
ys, xs = np.where(m); print("ecc", round(cc, 4), "boys x", xs.min(), xs.max(), "y", ys.min(), ys.max(),
      "max diff outside zone", int(np.abs(out.astype(int) - B.astype(int)).max(2)[zone == 0].max()))
