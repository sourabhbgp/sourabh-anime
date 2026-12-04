"""Paste only the figure (+ its floor reflection and shadow) of a Codex in-place edit onto the -w plate.
Usage: paste_fig.py <raw.png> <dy> <plate.png> <plate-w.png> <out.png> <maskpreview.png>"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
L = lambda p: np.asarray(Image.open(p).convert('RGB'), np.float32)
raw, sh, pl, plw, out, prev = sys.argv[1], sys.argv[2], L(sys.argv[3]), L(sys.argv[4]), sys.argv[5], sys.argv[6]
dy, dx = (list(map(int, sh.split(','))) + [0])[:2]          # shift "dy" or "dy,dx"
r = L(raw); r = np.roll(r, (dy, dx), (0, 1))
if dy > 0: r[:dy] = r[dy:dy + 1]
if dx > 0: r[:, :dx] = r[:, dx:dx + 1]
d = nd.gaussian_filter(np.abs(r - pl).max(2), 2) > 18
lab, n = nd.label(d); sizes = nd.sum(d, lab, range(1, n + 1))
big = 1 + int(np.argmax(sizes)); ys, xs = np.where(lab == big); x0, x1 = xs.min(), xs.max()
ok = [i + 1 for i in range(n) if sizes[i] > 4000 and np.where(lab == i + 1)[1].min() < 470]   # figure side only: never the picture or plant
keep = np.isin(lab, ok)
if len(sys.argv) > 7:                       # x_max,y0,y1: left of x_max keep only rows y0..y1 (the hand on the door)
    v = list(map(int, sys.argv[7].split(','))); xm, y0, y1 = v[:3]
    if len(v) > 3: keep[:, v[3]:] = False   # nothing right of xclip (the figure and its reflection lie left of it)
    band = np.zeros_like(keep); band[:, :xm] = True; band[y0:y1, :xm] = False
    keep &= ~band
keep = nd.binary_closing(keep, iterations=10); keep = nd.binary_fill_holes(keep)
keep = nd.binary_dilation(keep, iterations=6)
m = nd.gaussian_filter(keep.astype(np.float32), 3)[..., None]
o = plw.copy(); P = plw.shape[1] - pl.shape[1]
o[:, P:] = plw[:, P:] * (1 - m) + r * m
Image.fromarray(np.clip(o + .5, 0, 255).astype(np.uint8)).save(out)
pv = (r * 0.35 + 165 * m).clip(0, 255); Image.fromarray(pv.astype(np.uint8)).resize((470, 836)).save(prev)
print(out, 'mask px', int(keep.sum()), 'components', int((sizes > 4000).sum()))
