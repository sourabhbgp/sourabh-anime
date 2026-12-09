"""item 6: the shoe pair behind her (scene 9, her close, plate S9-02a) = the door insert's child pair (door-day3a):
same drawing cut out, scaled to 0.27 of this door's leaf width (insert: pair 183 px on a 687 px leaf; here the leaf is
about 314 px, so 85 px), toned to this room's light and depth blur, a soft contact shadow; the old black pair removed
row by row (so the door's bottom edge stays straight). Writes video/r14o/art/s9feat/her-shoes.npz (x0, y0, rgb, alpha)
and her-shoes-preview.png."""
import numpy as np, cv2
import scipy.ndimage as nd
from PIL import Image
PRJ = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/"
her = np.asarray(Image.open(PRJ + "art/r14n-s9/ref/her-plate.png").convert("RGB"), np.float32)
door = np.asarray(Image.open(PRJ + "art/r14n-s9/up/door-day3a-hd.png").convert("RGB"), np.float32)
# --- 1. remove the old pair: its silhouette (GrabCut) and its floor reflection below; each row of that mask filled
# linearly between the floor just left and right of it (the door's bottom edge outside the mask is untouched)
X0, Y0, X1, Y1 = 160, 1160, 340, 1310
c0 = her[Y0:Y1, X0:X1].astype(np.uint8)
m0 = np.zeros(c0.shape[:2], np.uint8)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(cv2.cvtColor(c0, cv2.COLOR_RGB2BGR), m0, (8, 12, X1 - X0 - 16, 100), bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
o = (m0 == cv2.GC_FGD) | (m0 == cv2.GC_PR_FGD)
lab, k = nd.label(o); sz = nd.sum(o, lab, range(1, k + 1)); o = np.isin(lab, 1 + np.argsort(sz)[-2:])
o = nd.binary_dilation(nd.binary_fill_holes(o), iterations=10)      # incl. the heel shadow
ys, xs = np.where(o); print("old pair box", xs.min() + X0, xs.max() + X0, ys.min() + Y0, ys.max() + Y0)
refl = np.zeros_like(o); refl[ys.max() - 25:, max(xs.min() - 4, 0):xs.max() + 5] = True        # its reflection
o |= refl
old = np.zeros(her.shape[:2], bool); old[Y0:Y1, X0:X1] = o
g = cv2.GaussianBlur(her, (0, 0), 1.2)
pl = her.copy()
for y in range(Y0, Y1):
    row = old[y]
    if not row.any(): continue
    xx = np.where(row)[0]; a, b = xx.min(), xx.max()
    L, R = g[y, a - 4:a - 1].mean(0), g[y, b + 2:b + 5].mean(0)
    t = np.linspace(0, 1, b - a + 1)[:, None]
    pl[y, a:b + 1] = L * (1 - t) + R * t
pl = her * (1 - cv2.GaussianBlur(old.astype(np.float32), (0, 0), 1.5)[..., None]) + \
     cv2.GaussianBlur(pl, (0, 0), 1.2) * cv2.GaussianBlur(old.astype(np.float32), (0, 0), 1.5)[..., None]
# --- 2. cut the insert's pair (GrabCut in its box)
bx = (410, 1840, 620, 1980)
crop = door[bx[1]:bx[3], bx[0]:bx[2]].astype(np.uint8)
mask = np.zeros(crop.shape[:2], np.uint8); rect = (6, 6, crop.shape[1] - 12, crop.shape[0] - 10)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(cv2.cvtColor(crop, cv2.COLOR_RGB2BGR), mask, rect, bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
fg = (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD)
lab, k = nd.label(fg); sz = nd.sum(fg, lab, range(1, k + 1)); fg = np.isin(lab, 1 + np.argsort(sz)[-2:])   # the two shoes
fg = nd.binary_fill_holes(nd.binary_closing(fg, iterations=3))
ys, xs = np.where(fg); print("insert pair px box", xs.min() + bx[0], xs.max() + bx[0], ys.min() + bx[1], ys.max() + bx[1],
                            "width", xs.max() - xs.min() + 1)
sh = crop[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.float32)
al = cv2.GaussianBlur(fg[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.float32), (0, 0), 1.0)
# --- 3. scale to 0.27 of this door's leaf (leaf about 314 px wide: 85 px)
TW = 85
s = TW / sh.shape[1]; TH = int(round(sh.shape[0] * s))
sh = cv2.resize(sh, (TW, TH), interpolation=cv2.INTER_AREA); al = cv2.resize(al, (TW, TH), interpolation=cv2.INTER_AREA)
# --- 4. tone: the insert's floor next to the shoes vs this room's floor next to the old pair
fl_ins = door[1975:2000, 400:640].reshape(-1, 3).mean(0)
fl_her = her[1262:1285, 180:330].reshape(-1, 3).mean(0)
gain = fl_her / fl_ins
sh = sh * gain
sh = cv2.GaussianBlur(sh, (0, 0), 0.7)              # this background is a little soft (depth)
print("tone gain", gain.round(3), "pair", TW, "x", TH)
# --- 5. place: centred where the old pair stood, soles on the same floor line
cx, sole = 254, 1251
x0, y0 = cx - TW // 2, sole - TH
out = pl.copy()
# contact shadow
shd = np.zeros(her.shape[:2], np.float32)
cv2.ellipse(shd, (cx, sole - 2), (TW // 2 + 6, 7), 0, 0, 360, 1.0, -1)
shd = cv2.GaussianBlur(shd, (0, 0), 3.5) * 0.45
out *= (1 - shd)[..., None]
reg = out[y0:y0 + TH, x0:x0 + TW]
out[y0:y0 + TH, x0:x0 + TW] = reg * (1 - al[..., None]) + sh * al[..., None]
# patch = the changed box, alpha 1 inside (the whole box comes from here), feathered edge
PX0, PY0, PX1, PY1 = X0 - 4, Y0 - 4, X1 + 4, Y1 + 4
a = np.ones((PY1 - PY0, PX1 - PX0), np.float32)      # outside the fill and the new pair out equals the plate
np.savez_compressed(PRJ + "video/r14o/art/s9feat/her-shoes.npz", x0=PX0, y0=PY0, rgb=out[PY0:PY1, PX0:PX1], alpha=a)
prev = np.concatenate([her[1100:1320, 100:420], out[1100:1320, 100:420]], 1)
Image.fromarray(np.clip(prev, 0, 255).astype(np.uint8)).resize((1280, 440), Image.LANCZOS).save(PRJ + "video/r14o/art/s9feat/her-shoes-preview.png")
