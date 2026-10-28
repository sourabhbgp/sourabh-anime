"""Spot fixes found at 1:1 (2026-10-28): S1-02f white fringe along his shoulder; S1-02c grey ghost streaks on the back
leg under the shorts hem and the tone band across the front ankle. Our own pixels only, each fix inside its box.
Usage: spot_fix.py <graded3 dir>"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd

def nblur(img, keep, sy, sx):  # blur using only the 'keep' pixels (normalised)
    w = nd.gaussian_filter(keep.astype(float), (sy, sx)) + 1e-6
    return np.stack([nd.gaussian_filter(img[..., c] * keep, (sy, sx)) / w for c in range(3)], -1)

d = sys.argv[1]
# S1-02f: bright fringe pixels next to his navy shoulder -> her blouse grey around them
a = np.asarray(Image.open(f"{d}/S1-02f.png").convert("RGB")).astype(float)
y0, y1, x0, x1 = 690, 880, 540, 900
r = a[y0:y1, x0:x1]; L = r @ [0.3, 0.59, 0.11]
navy = (r[..., 2] - r[..., 0] > 25)
# the white sliver sits just right of her outline along his shoulder: per row, the bright run within 45 px of his
# edge takes the blouse grey that follows it (the dark outline stays)
fr = np.zeros(L.shape, bool)
for yy in range(r.shape[0]):
    nx = np.nonzero(navy[yy])[0]
    if not len(nx): continue
    e = nx.max()
    seg = np.nonzero(L[yy, e:e + 45] > 192)[0]
    if not len(seg) or seg[0] > 30: continue
    xe = e + seg.max()
    after = r[yy, xe + 3:xe + 15]
    if len(after) < 4: continue
    col = np.median(after, 0)
    for x in e + seg: r[yy, x] = col; fr[yy, x] = True
a[y0:y1, x0:x1] = r
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f"{d}/S1-02f.png"); print("f fringe px", int(fr.sum()))

c = np.asarray(Image.open(f"{d}/S1-02c.png").convert("RGB")).astype(float)
hsv = np.asarray(Image.fromarray(c.astype(np.uint8)).convert("HSV")).astype(float) / 255
# back leg: low-saturation grey streaks inside the skin -> skin
y0, y1, x0, x1 = 190, 330, 1035, 1175
r = c[y0:y1, x0:x1]; h = hsv[y0:y1, x0:x1]; L = r @ [0.3, 0.59, 0.11]
skin = (h[..., 1] > 0.3) & (L > 90)
g = (h[..., 1] < 0.25) & (L > 65) & (L < 170)  # the grey streaks (the wall beside the leg is much lighter, about 200)
g = nd.binary_dilation(g, iterations=2) & ~(L < 60) & ~(L > 185)
fill = nblur(r, skin & ~g, 8, 8)
r[g] = fill[g]; c[y0:y1, x0:x1] = r; print("c ghost px", int(g.sum()))
# front ankle: smooth the skin vertically so the band goes, keeping the left-right shading
y0, y1, x0, x1 = 500, 680, 770, 990
r = c[y0:y1, x0:x1]; h = hsv[y0:y1, x0:x1]; L = r @ [0.3, 0.59, 0.11]
skin = (h[..., 1] > 0.3) & (L > 100) & (h[..., 2] < 0.97)
skin = nd.binary_erosion(skin, iterations=4)
sm = nblur(r, skin, 45, 1.5)
wy = np.sin(np.linspace(0, np.pi, y1 - y0))[:, None]  # full in the middle, none at the box edges
m = nd.gaussian_filter(skin.astype(float), 2) * wy
r = r * (1 - m[..., None]) + sm * m[..., None]; c[y0:y1, x0:x1] = r
Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(f"{d}/S1-02c.png"); print("c ankle done")
