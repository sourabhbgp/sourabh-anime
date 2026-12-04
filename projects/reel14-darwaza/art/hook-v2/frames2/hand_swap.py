"""Swap only the hand of an arm frame: new hand = ink-bounded flood (seeds) in the Codex full-frame edit inside BOX;
old forearm = OLDMASK outside BOX, pixels from OLD. Pasted on PLATE with a wall shadow (x >= WALLX) from the edit.
usage: hand_swap.py PLATE OLD OLDMASK EDITFULL OUT BOX SEEDS WALLX"""
import cv2, numpy as np, sys, os
P, O, E = (cv2.imread(p) for p in (sys.argv[1], sys.argv[2], sys.argv[4])); om = cv2.imread(sys.argv[3], 0) > 0
out_p = sys.argv[5]; bx0, by0, bx1, by1 = (int(v) for v in sys.argv[6].split(","))
seeds = [tuple(int(v) for v in s.split(",")) for s in sys.argv[7].split(";")]; WALLX = int(sys.argv[8])
H, W = P.shape[:2]; inbox = np.zeros((H, W), bool); inbox[by0:by1, bx0:bx1] = True
if os.environ.get("LINE"):   # new side = beyond the wrist line through (wx,wy) along the arm direction (dx,dy)
    wx, wy, dx, dy = (float(v) for v in os.environ["LINE"].split(",")); yy, xx = np.mgrid[0:H, 0:W]
    inbox &= ((xx - wx) * dx + (yy - wy) * dy) > 0
L = cv2.cvtColor(E, cv2.COLOR_BGR2LAB)[..., 0]
wall = (L < 70) | ~inbox
img = cv2.bilateralFilter(E, 7, 30, 7); fill = np.zeros((H, W), np.uint8)
for (x, y) in seeds:
    msk = np.pad(wall.astype(np.uint8), 1)
    cv2.floodFill(img.copy(), msk, (x, y), (0, 0, 0), (12,) * 3, (12,) * 3, cv2.FLOODFILL_MASK_ONLY | (255 << 8) | 4)
    fill |= (msk[1:-1, 1:-1] == 255).astype(np.uint8)
fill = cv2.morphologyEx(fill, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
ff = np.pad(fill, 1); cv2.floodFill(ff, None, (0, 0), 1); fill = fill | (1 - ff[1:-1, 1:-1])
new = (cv2.dilate(fill, np.ones((9, 9), np.uint8)) > 0) & inbox
old = om & ~inbox
# where the two meet (the box edge), let the old forearm win just outside, the new hand inside
src = np.where(new[..., None], E, O)
m = (new | old).astype(np.float32)
a = cv2.GaussianBlur(m, (0, 0), 1.0); a[m == 0] = 0
out = src * a[..., None] + P * (1 - a[..., None])
# wall shadow of the new hand, from the edit's darkening vs the plate, wall only, outside the arm
ratio = np.clip(E.astype(np.float32).mean(2) / np.maximum(P.astype(np.float32).mean(2), 1), 0.4, 1.0)
sh = (ratio < 0.93) & inbox & (m == 0); sh[:, :WALLX] = False
r = np.where(sh, ratio, 1.0); r = cv2.GaussianBlur(r.astype(np.float32), (0, 0), 3)
out = out * r[..., None]
out = out.round().clip(0, 255).astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png")); cv2.imwrite(tmp, out); os.replace(tmp, out_p)
cv2.imwrite(out_p.replace(".png", "-mask.png"), ((m > 0) * 255).astype(np.uint8))
d = np.abs(out.astype(int) - P.astype(int)).max(2) > 0
print("new hand px", int(new.sum()), "matte %", round(100 * m.mean(), 2), "changed outside arm (shadow)", int((d & (m == 0)).sum()))
