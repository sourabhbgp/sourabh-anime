"""kvid fix 1: P2 and P3 are redrawn a little off P1's camera. Fit one similarity (scale about the origin + shift, 941 px)
per plate that puts its room on P1's room (gradient match, people/stove masked out) -> work/align.json"""
import json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.argv = ['x']; sys.path.insert(0, '.')
import kcomp as K
q = 4
def gm(a):
    g = nd.gaussian_filter(a.mean(2), 1.0); return np.hypot(nd.sobel(g, 0), nd.sobel(g, 1))
def small(a): return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((a.shape[1] // q, a.shape[0] // q), Image.BILINEAR), np.float32)
def warp2(a, s, tx, ty):
    return nd.affine_transform(a, np.diag([1 / s, 1 / s]), offset=(-ty / s, -tx / s), order=1, mode='nearest')
P1 = K.plate('P1'); H, W = P1.shape[:2]
keep = np.ones((H, W), bool)
for x0, y0, x1, y1 in K.ZONES: keep[y0:y1, x0:x1] = False
K1 = keep[::q, ::q][:H // q, :W // q]; K1 = nd.binary_erosion(K1, iterations=3)
G1 = gm(small(P1))
out = json.load(open('work/align.json'))
NAMES, SR, TXR, TYR = ['P2'], np.arange(0.85, 0.951, 0.005), np.arange(0, 30.1, 1.0), np.arange(-5, 30.1, 1.0)
for nm in NAMES:
    G = gm(small(K.plate(nm)))
    best = None
    for s in SR:
        for tx in TXR:
            for ty in TYR:
                e = np.abs(warp2(G, s, tx, ty) - G1)[K1].mean()
                if best is None or e < best[0]: best = (e, s, tx, ty)
    e, s, tx, ty = best
    out[nm] = dict(s=round(float(s), 4), tx=round(float(tx * q), 1), ty=round(float(ty * q), 1),
                   err=round(float(e), 2), err_identity=round(float(np.abs(G - G1)[K1].mean()), 2))
    print(nm, out[nm], flush=True)
open('work/align.json', 'w').write(json.dumps(out, indent=1))
