"""Refit a moving part drawn by ChatGPT onto our keys (the method's "part scale or position drift: refit between the keys").

The grid cells are first aligned on the static background (process_grid.py). ChatGPT redraws the moving part a little
bigger, smaller or shifted. Cells that the prompt asked to be "exactly keyframe N" are anchors: fit a similarity
(scale + translation) from the anchor cell's part to the key's part, inside the part's region. Other cells get the
transform interpolated by their position between anchors (held at the ends).

usage: refit.py <name> <part> <part_roi.png> <anchors> <cells>
  anchors: "1:/path/key1.png,8:/path/key2.png"   cells: "1,2,3,4,5,6,7,8"
writes work/<name>/<part>-NN.png and <part>-valid-NN.png, <part>-fit.json
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import *

name, part, roi_p, anchors_s, cells_s = sys.argv[1:6]
d = os.path.join(ROOT, 'anim/work', name)
roi = load(roi_p, 'L') > 127
anchors = {}
for a in anchors_s.split(','):
    i, p = a.split(':', 1)
    anchors[int(i)] = p
cells = [int(c) for c in cells_s.split(',')]
fits = {}
for i, kp in anchors.items():
    cell = load(os.path.join(d, 'al-%02d.png' % i))
    valid = load(os.path.join(d, 'valid-%02d.png' % i), 'L') > 127
    key = load(kp)
    s, tx, ty, res = register(cell, key, roi & valid, s0=1.0, step=4)
    fits[i] = (s, tx, ty)
    print('anchor', i, 'scale %.4f tx %.1f ty %.1f res %.2f' % (s, tx, ty, res), flush=True)
ks = sorted(fits)
out = {}
for c in cells:
    if c <= ks[0]:
        p = fits[ks[0]]
    elif c >= ks[-1]:
        p = fits[ks[-1]]
    else:
        lo = max(k for k in ks if k <= c)
        hi = min(k for k in ks if k >= c)
        t = 0 if hi == lo else (c - lo) / (hi - lo)
        p = tuple(fits[lo][j] * (1 - t) + fits[hi][j] * t for j in range(3))
    s, tx, ty = p
    img = load(os.path.join(d, 'al-%02d.png' % c))
    valid = load(os.path.join(d, 'valid-%02d.png' % c), 'L')
    w = warp(img, s, tx, ty, img.shape[:2])
    v = warp(valid, s, tx, ty, img.shape[:2], order=0) > 127
    save(w, os.path.join(d, '%s-%02d.png' % (part, c)))
    save(v * 255, os.path.join(d, '%s-valid-%02d.png' % (part, c)))
    out[c] = [round(x, 4) for x in p]
json.dump(dict(anchors={k: [round(x, 4) for x in v] for k, v in fits.items()}, cells=out),
          open(os.path.join(d, '%s-fit.json' % part), 'w'), indent=1)
print(out)
