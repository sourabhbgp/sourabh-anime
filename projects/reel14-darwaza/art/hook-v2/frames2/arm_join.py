"""New arm part (NEWMASK, pixels EDIT) joined to the old arm (OLDMASK, pixels OLD) across a line through W along the
arm axis D (new side = beyond), cross-faded over FADE px; pasted on PLATE; wall shadow from EDIT (x >= WALLX, new side).
usage: arm_join.py PLATE OLD OLDMASK EDIT NEWMASK OUT wx,wy dx,dy FADE WALLX"""
import cv2, numpy as np, sys, os
P, O, E = (cv2.imread(p).astype(np.float32) for p in (sys.argv[1], sys.argv[2], sys.argv[4]))
om = cv2.imread(sys.argv[3], 0) > 0; nm = cv2.imread(sys.argv[5], 0) > 0; out_p = sys.argv[6]
wx, wy = (float(v) for v in sys.argv[7].split(",")); dx, dy = (float(v) for v in sys.argv[8].split(","))
nrm = np.hypot(dx, dy); dx, dy = dx / nrm, dy / nrm; fade = float(sys.argv[9]); WALLX = int(sys.argv[10])
H, W = om.shape; yy, xx = np.mgrid[0:H, 0:W]; t = (xx - wx) * dx + (yy - wy) * dy
wn = np.clip(t / fade + 0.5, 0, 1)
newp = nm & (wn > 0); oldp = om & (wn < 1)
wsel = np.where(newp & oldp, wn, np.where(newp, 1.0, 0.0)).astype(np.float32)
src = E * wsel[..., None] + O * (1 - wsel[..., None])
m = (newp | oldp).astype(np.float32); a = cv2.GaussianBlur(m, (0, 0), 1.0); a[m == 0] = 0
out = src * a[..., None] + P * (1 - a[..., None])
ratio = np.clip(E.mean(2) / np.maximum(P.mean(2), 1), 0.4, 1.0)
sh = (ratio < 0.93) & (m == 0) & (t > 0) & (xx >= WALLX)
r = cv2.GaussianBlur(np.where(sh, ratio, 1.0).astype(np.float32), (0, 0), 3); out = out * r[..., None]
out = out.round().clip(0, 255).astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png")); cv2.imwrite(tmp, out); os.replace(tmp, out_p)
cv2.imwrite(out_p.replace(".png", "-mask.png"), (m * 255).astype(np.uint8))
d = np.abs(out.astype(int) - P.astype(int)).max(2) > 0
print("matte %", round(100 * m.mean(), 2), "changed outside arm (shadow)", int((d & (m == 0)).sum()))
