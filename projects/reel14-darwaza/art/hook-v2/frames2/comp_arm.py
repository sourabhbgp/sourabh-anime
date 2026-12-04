"""H7: paste only the boy's arm (skin + outline + sleeve box) and its shadow on the wall onto the locked H7 plate.
usage: comp_arm.py PLATE WARPED_EDIT OUT [sleeve x0,y0,x1,y1] [--shadow]   (WARPED_EDIT already registered)"""
import cv2, numpy as np, sys, os
P = cv2.imread(sys.argv[1]); Wd = cv2.imread(sys.argv[2]); out_p = sys.argv[3]
sl = [int(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[4] != "-" else None
H, W = P.shape[:2]
L, a, b = [c.astype(int) for c in cv2.split(cv2.cvtColor(Wd, cv2.COLOR_BGR2LAB))]
d = np.abs(Wd.astype(int) - P.astype(int)).max(2)
skin = (L > 150) & (b >= 168) & (b <= 194) & (a >= 135) & (d > 25)
skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, l, st, _ = cv2.connectedComponentsWithStats(skin)
keep = [i for i in range(1, n) if st[i, 4] > 2000]
arm = np.isin(l, keep).astype(np.uint8)
arm = cv2.morphologyEx(arm, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
ff = np.pad(arm, 1); cv2.floodFill(ff, None, (0, 0), 1); arm = arm | (1 - ff[1:-1, 1:-1])
arm = cv2.dilate(arm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))     # the ink outline
if sl:
    x0, y0, x1, y1 = sl; s = np.zeros_like(arm); s[y0:y1, x0:x1] = (d[y0:y1, x0:x1] > 30)
    s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); arm = arm | s
m = arm.copy()
if "--shadow" in sys.argv:
    dark = ((P.astype(int).sum(2) - Wd.astype(int).sum(2)) > 30).astype(np.uint8)
    wall = np.zeros_like(dark); wall[:, 300:] = 1
    near = cv2.dilate(arm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (121, 121)))
    sh = cv2.morphologyEx(dark & wall & near, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    sh = cv2.morphologyEx(sh, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    m = m | sh
alpha = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5); alpha[m == 0] = 0
out = (Wd * alpha[..., None] + P * (1 - alpha[..., None])).round().astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p); cv2.imwrite(out_p.replace(".png", "-mask.png"), m * 255)
print("max diff outside matte", int(np.abs(out.astype(int) - P.astype(int)).max(2)[alpha == 0].max()), "matte %", round(100 * m.mean(), 2))
