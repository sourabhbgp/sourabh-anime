"""r14l (FIX-R14L-S5-FACE-BRIEF.md): rebuild scene 5's talking mouth drawings on the locked base.

Fault: the r14d mouth pastes (box y640-800 x320-468 at 941 px) carried Codex's redrawn jaw and chin, so the jaw outline
stepped 5 to 19 px (1440 px plate) at the box edge on every swap. Here only the mouth (lips, teeth, chin shadow) is taken
from each drawing and laid on the base, inside a mask that stays above the BASE jaw line, so the head, jaw and outline are
the base's own pixels in every drawing.
Only the diff components that hold a seed (mouth centre; for the laugh also each eye) are taken, clipped to an ellipse
around each seed, so stray old seams, the cheek line and the smile fold stay the base's.
Usage: remouth_r14l.py <base-hd> <drawing-hd> <out-hd> <out-mask> cx,cy,ax,ay [cx,cy,ax,ay ...] [--below N] [--nojaw] [--lips]
       (ellipses at 1440 px plate size; N = px kept clear above the base jaw line, default 22)
"""
import sys
import numpy as np
import cv2
import scipy.ndimage as nd

b_p, d_p, o_p, m_p = sys.argv[1:5]
below = int(sys.argv[sys.argv.index("--below") + 1]) if "--below" in sys.argv else 22
ells = [tuple(map(int, a.split(","))) for a in sys.argv[5:] if a.count(",") == 3]
B = cv2.imread(b_p).astype(np.float32)
D = cv2.imread(d_p).astype(np.float32)
if D.shape != B.shape:
    D = cv2.resize(D, (B.shape[1], B.shape[0]), interpolation=cv2.INTER_LANCZOS4)
H, W = B.shape[:2]
g = cv2.cvtColor(B.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
diff = cv2.GaussianBlur(np.abs(D - B).max(2), (0, 0), 1.5) > 10
ys, xs = np.nonzero(diff)
x0, x1 = xs.min(), xs.max()
# base jaw outline: per column, the darkest pixel in the band under the mouth (lowest ink line of the face)
jaw = np.full(W, H, np.int32)
gb = cv2.GaussianBlur(g, (0, 0), 1)
xr = range(max(0, x0 - 10), min(W, x1 + 11))
for x in ([] if "--nojaw" in sys.argv else xr):
    col = gb[1120:1330, x]
    jaw[x] = 1120 + int(col.argmin())
jaw = nd.median_filter(jaw, 9)
allow = np.zeros((H, W), bool)
for x in xr:
    allow[: max(0, jaw[x] - below), x] = True
if "--nojaw" in sys.argv:                       # the ellipses alone bound it (plates whose jaw is not in the band)
    allow[:] = True
yy0, xx0 = np.mgrid[0:H, 0:W]
ell = np.zeros((H, W), bool)
for cx, cy, ax, ay in ells:
    ell |= ((xx0 - cx) / ax) ** 2 + ((yy0 - cy) / ay) ** 2 <= 1
m = nd.binary_closing(diff, iterations=6)
m = nd.binary_fill_holes(m)
lab, _ = nd.label(m & ell)
keep = np.zeros_like(m)
for cx, cy, ax, ay in ells:
    ids = set(np.unique(lab[cy - 12:cy + 13, cx - 12:cx + 13])) - {0}
    for i in ids:
        keep |= lab == i
m = nd.binary_fill_holes(keep)
if "--lips" in sys.argv:
    # lip-shaped mask (an open base under a closed drawing): the mouth of the base OR of the drawing, found by colour
    # distance from the cheek skin around it, thin lines (folds) opened away, the blob(s) at the seed only
    ring = ell & ~nd.binary_erosion(ell, iterations=12)
    def mouthmask(X):
        skin = np.median(X[ring], 0)
        dist = np.abs(X - skin).max(2)
        mm = nd.binary_opening((dist > 26) & ell, iterations=3)
        lab2, _ = nd.label(mm)
        cx, cy = ells[0][0], ells[0][1]
        ids = set(np.unique(lab2[cy - 30:cy + 31, cx - 40:cx + 41])) - {0}
        out_ = np.zeros_like(mm)
        for i in ids:
            out_ |= lab2 == i
        return nd.binary_fill_holes(nd.binary_closing(out_, iterations=4))
    m = mouthmask(B) | mouthmask(D)
    pts = np.argwhere(m)[:, ::-1].astype(np.int32)
    hull = np.zeros((H, W), np.uint8)
    cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)
    m = nd.binary_dilation(hull > 0, iterations=4)
m = nd.binary_dilation(m, iterations=6) & allow & ell
m = nd.binary_erosion(m, iterations=3)
mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)
mf[~nd.binary_dilation(m, iterations=6)] = 0
mf = np.minimum(mf, allow.astype(np.float32))
out = B * (1 - mf[..., None]) + D * mf[..., None]
cv2.imwrite(o_p, out.round().clip(0, 255).astype(np.uint8))
cv2.imwrite(m_p, (mf * 255).astype(np.uint8))
ch = np.abs(out - B).max(2) > 0
yy, xx = np.nonzero(ch)
print(o_p.split('/')[-1], "changed px", int(ch.sum()), "bbox", (int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())))
