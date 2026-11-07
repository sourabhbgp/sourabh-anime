"""Draft 9 (QA-D8 item 4): R3-b-win9.png = R3-b.png with only the window glass repainted from I-v2 (trees and moon,
like shots 11 and 12 next to it), registered to R3-b on the window frame, colour-matched to R3-b's warmer sky, with
R3-b's own plant leaves and lamp shade (which overlap the bottom of the glass) kept on top. R3-b.png is untouched."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage, optimize

ART = Path(__file__).resolve().parents[2] / "media/art/v3"
r3 = np.asarray(Image.open(ART / "R3-b.png").convert("RGB")).astype(np.float32)
iv = np.asarray(Image.open(ART / "I-v2.png").convert("RGB")).astype(np.float32)
GX0, GY0, GX1, GY1 = 78, 500, 246, 732          # glass box (with a little margin), plate px
FX0, FY0, FX1, FY1 = 55, 470, 270, 770          # frame region for the fit

def shift(img, dx, dy):
    return np.stack([ndimage.shift(img[..., c], (dy, dx), order=1, mode="nearest") for c in range(3)], -1)

# fit: translation on the frame region, glass interior excluded (its content differs on purpose)
m = np.zeros(r3.shape[:2], bool); m[FY0:FY1, FX0:FX1] = True; m[GY0 + 8:GY1 - 8, GX0 + 8:GX1 - 8] = False
g3 = ndimage.gaussian_filter(r3.mean(2), 1.0)
def cost(p):
    s = ndimage.shift(ndimage.gaussian_filter(iv.mean(2), 1.0), (p[1], p[0]), order=1, mode="nearest")
    a, b = s[m], g3[m]
    a = (a - a.mean()) / (a.std() + 1e-6); b = (b - b.mean()) / (b.std() + 1e-6)   # tone-independent (R3-b is warmer)
    return np.mean(np.abs(a - b))
best = min((optimize.minimize(cost, p0, method="Powell", options={"xtol": 1e-2}) for p0 in ([0, 0], [0, -3], [2, -2])), key=lambda o: o.fun)
dx, dy = best.x
ivs = shift(iv, dx, dy)
# glass mask: inside the box, pixels that are window content in BOTH plates (dark or bluish, or small lit dots),
# i.e. not R3-b's plant / lamp shade / curtain / frame wood
def content(a):
    L = a.mean(2); blu = a[..., 2] > a[..., 0] + 5
    return (L < 70) | (blu & (L < 140))
# Third pass (the first two looked pasted: R3-b has 2 panes, I-v2 a 6-pane grid): take I-v2's whole window (frame,
# grid, glass) inside the frame box, keep R3-b's own foreground in front of it (lamp shade, plant), and paint I-v2's
# taller plant out of its glass (fill from the glass around it). Colour: matched on the frame wood and the sky.
box = np.zeros(r3.shape[:2], bool); box[494:742, 80:246] = True       # glass + inner frame; R3-b's curtains outside
yy, xx = np.mgrid[0:r3.shape[0], 0:r3.shape[1]]
L3 = r3.mean(2)
shade = (xx >= 170) & (yy >= 678) & (L3 > 120)                          # R3-b lamp shade (bright cream)
plant3 = (xx < 150) & (yy >= 698) & (r3[..., 1] > r3[..., 2] + 15) & (L3 > 50)
lab, n = ndimage.label(plant3); sz = ndimage.sum(plant3, lab, range(1, n + 1))
plant3 = lab == (np.argmax(sz) + 1)                                         # the plant only, not lit windows
lab, n = ndimage.label(shade); sz = ndimage.sum(shade, lab, range(1, n + 1)); shade = lab == (np.argmax(sz) + 1)
fg3 = ndimage.binary_closing(shade | plant3, iterations=2)
fg3 = ndimage.binary_dilation(ndimage.binary_fill_holes(fg3), iterations=1) & box   # grown 1 px: no halo at the shade
plantv = box & (xx < 160) & (yy >= 630) & (ivs[..., 1] > ivs[..., 2] + 8) & (ivs.mean(2) > 45)
plantv = ndimage.binary_dilation(ndimage.binary_closing(plantv, iterations=2), iterations=2)
replace = box & ~fg3
hole = replace & plantv
glass = replace
# colour: per-channel gain/offset matched over the replaced area excluding I-v2's plant, soft
sel = replace & ~plantv
src = ivs[sel]; dst = r3[sel]
gain = dst.std(0) / np.maximum(src.std(0), 1); off = dst.mean(0) - gain * src.mean(0)
gain = 1 + 0.85 * (gain - 1); off = 0.85 * off + 0.15 * (dst.mean(0) - src.mean(0))
ivs = np.stack([ndimage.gaussian_filter(ivs[..., c], 0.7) for c in range(3)], -1)   # R3-b's window is softer
ivc = np.clip(ivs * gain + off, 0, 255)
known = sel
for sgm in (10, 5, 2.5, 1.2):
    w = ndimage.gaussian_filter(known.astype(np.float32), sgm)
    for c in range(3):
        v = ndimage.gaussian_filter(np.where(known, ivc[..., c], 0), sgm) / np.maximum(w, 1e-4)
        ivc[..., c] = np.where(hole & (w > 0.05), v, ivc[..., c])
edge = np.ones_like(box, dtype=np.float32); edge[box] = 0
a = np.clip(ndimage.gaussian_filter(replace.astype(np.float32), 0.8), 0, 1)
a = (a * box * np.clip(ndimage.distance_transform_edt(box) / 3.0, 0, 1))[..., None]       # 3 px blend at the box edge
out = r3 * (1 - a) + ivc * a
Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(ART / "R3-b-win9.png")
print("shift dx %.2f dy %.2f cost %.3f; glass px %d (box %d), filled %d; gain %s off %s" % (dx, dy, best.fun, glass.sum(), box.sum(), hole.sum(),
      np.round(gain, 2), np.round(off, 1)))
print("diff outside the box:", float(np.abs(out - r3)[~box].max()))
