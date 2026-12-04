"""Arm matte from the drawing itself: flood fills from seed points inside the arm, bounded by its ink outline and
colour edges; holes filled; grown 4 px to take the outline. Then pasted onto the plate.
usage: arm_flood.py PLATE WARPED_EDIT OUT "x,y;x,y;..." [TOL]"""
import cv2, numpy as np, sys, os
P = cv2.imread(sys.argv[1]); Wd = cv2.imread(sys.argv[2]); out_p = sys.argv[3]
seeds = [tuple(int(v) for v in s.split(",")) for s in sys.argv[4].split(";") if s]
tol = int(sys.argv[5]) if len(sys.argv) > 5 else 10
H, W = P.shape[:2]
img = cv2.bilateralFilter(Wd, 7, 30, 7)
L = cv2.cvtColor(Wd, cv2.COLOR_BGR2LAB)[..., 0]
ink = (L < 70).astype(np.uint8)
if os.environ.get("BOX"):
    bx0, by0, bx1, by1 = (int(v) for v in os.environ["BOX"].split(","))
    wall = np.ones_like(ink); wall[by0:by1, bx0:bx1] = 0; ink = ink | wall
arm = np.zeros((H, W), np.uint8)
for (x, y) in seeds:
    ff = np.zeros((H + 2, W + 2), np.uint8); ff[1:-1, 1:-1] = ink        # the outline is a wall
    cv2.floodFill(img.copy(), ff, (x, y), 0, (tol,) * 3, (tol,) * 3, cv2.FLOODFILL_MASK_ONLY | (255 << 8) | 4)
    arm |= (ff[1:-1, 1:-1] == 255).astype(np.uint8)
arm = cv2.morphologyEx(arm, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
ff = np.pad(arm, 1); cv2.floodFill(ff, None, (0, 0), 1); arm = arm | (1 - ff[1:-1, 1:-1])
arm = cv2.dilate(arm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
alpha = cv2.GaussianBlur(arm.astype(np.float32), (0, 0), 1.0); alpha[arm == 0] = 0
base = P.astype(np.float32)
wx = int(os.environ.get("WALLX", 0))
if wx:   # the hand's shadow on the plain wall only (x >= WALLX): darken the plate by the edit's darkening
    ratio = np.clip((Wd.astype(np.float32).sum(2) + 1) / (P.astype(np.float32).sum(2) + 1), 0.45, 1.0)
    near = cv2.dilate(arm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (141, 141))).astype(bool)
    sh = np.where(near & (ratio < 0.93), ratio, 1.0); sh[:, :wx] = 1.0
    sh = cv2.GaussianBlur(sh.astype(np.float32), (0, 0), 6)
    sh[:, :wx] = 1.0
    ramp = np.clip((np.arange(W) - wx) / 12.0, 0, 1)[None, :]
    sh = 1 - (1 - sh) * ramp
    base = base * sh[..., None]
    print("shadow px", int((sh < 0.97).sum()))
out = (Wd * alpha[..., None] + base * (1 - alpha[..., None])).round().clip(0, 255).astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p); cv2.imwrite(out_p.replace(".png", "-mask.png"), arm * 255)
chg = np.abs(out.astype(int) - P.astype(int)).max(2) > 0
print("changed px outside arm matte (shadow only)", int((chg & (alpha == 0)).sum()), "matte %", round(100 * arm.mean(), 2))
ov = out.copy(); ov[arm > 0] = (ov[arm > 0] * 0.5 + np.array([0, 0, 255]) * 0.5).astype(np.uint8)
y0 = int(os.environ.get("CY", 550)); cv2.imwrite(os.environ.get("CHK", "/tmp/x.jpg"), np.hstack([out[y0:y0 + 850, 0:640], ov[y0:y0 + 850, 0:640]]))
