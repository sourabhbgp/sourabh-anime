"""H7: arm matte by GrabCut on the registered edit, seeded by the difference to the plate; paste onto the plate.
usage: comp_arm_gc.py PLATE WARPED_EDIT OUT ZONE(x0,y0,x1,y1) [FGSEED boxes x0,y0,x1,y1;...]"""
import cv2, numpy as np, sys, os
P = cv2.imread(sys.argv[1]); Wd = cv2.imread(sys.argv[2]); out_p = sys.argv[3]
zx0, zy0, zx1, zy1 = (int(v) for v in sys.argv[4].split(","))
seeds = [tuple(int(v) for v in s.split(",")) for s in (sys.argv[5] if len(sys.argv) > 5 else "").split(";") if s]
H, W = P.shape[:2]
d = cv2.GaussianBlur(np.abs(Wd.astype(int) - P.astype(int)).max(2).astype(np.uint8), (0, 0), 2)
m = np.full((H, W), cv2.GC_BGD, np.uint8)
m[zy0:zy1, zx0:zx1] = cv2.GC_PR_BGD
pf = (d > 30); pf[:zy0] = 0; pf[zy1:] = 0; pf[:, :zx0] = 0; pf[:, zx1:] = 0
m[pf] = cv2.GC_PR_FGD
for x0, y0, x1, y1 in seeds: m[y0:y1, x0:x1] = cv2.GC_FGD
bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
cv2.grabCut(Wd, m, None, bg, fg, 10, cv2.GC_INIT_WITH_MASK)
arm = np.isin(m, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
n, l, st, _ = cv2.connectedComponentsWithStats(arm)
arm = (l == max(range(1, n), key=lambda i: st[i, 4])).astype(np.uint8)
ff = np.pad(arm, 1); cv2.floodFill(ff, None, (0, 0), 1); arm = arm | (1 - ff[1:-1, 1:-1])
arm = cv2.dilate(arm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
alpha = cv2.GaussianBlur(arm.astype(np.float32), (0, 0), 1.2); alpha[arm == 0] = 0
out = (Wd * alpha[..., None] + P * (1 - alpha[..., None])).round().astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p); cv2.imwrite(out_p.replace(".png", "-mask.png"), arm * 255)
print("max diff outside matte", int(np.abs(out.astype(int) - P.astype(int)).max(2)[alpha == 0].max()), "matte %", round(100 * arm.mean(), 2))
ov = out.copy(); ov[arm > 0] = (ov[arm > 0] * 0.5 + np.array([0, 0, 255]) * 0.5).astype(np.uint8)
cv2.imwrite(os.environ.get("CHK", "/tmp/x.jpg"), np.hstack([out[550:1400, 0:640], ov[550:1400, 0:640]]))
