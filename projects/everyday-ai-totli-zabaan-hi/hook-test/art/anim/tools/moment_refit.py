"""Closed-form refit of a part (no optimiser): scale from area ratio, translation from centroids.

usage: moment_refit.py <name> <part> <plate.png> <roi.png> <selector> <anchors> <cells> [src_prefix]
  selector: her | his | white | all   (her = skin far from the lower-left entry, his = skin far from top-right,
            white = handset blob, all = all skin in roi)
  anchors: "3:/path/keyA.png,8:/path/keyB.png"
Transform maps cell point p -> s*p + t (anim_lib.warp). Cells between anchors get interpolated (s, t).
writes work/<name>/<part>-NN.png, <part>-valid-NN.png, <part>-fit.json, <part>-anchors.png (outline check)
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import *

name, part, plate_p, roi_p, sel, anchors_s, cells_s = sys.argv[1:8]
src = sys.argv[8] if len(sys.argv) > 8 else 'al'
d = os.path.join(ROOT, 'anim/work', name)
NOPLATE = plate_p.endswith('S1-03a.png')
plate = load(plate_p)
roi = load(roi_p, 'L') > 127
H, W = plate.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]


def part_mask(img, valid=None):
    dd = ndi.gaussian_filter(np.abs(img - plate).sum(-1), 1.0)
    if NOPLATE:
        dd = np.full(dd.shape, 999.0)
    r = roi if valid is None else roi & valid
    if sel == 'white':
        r_, g_, b_ = img[..., 0], img[..., 1], img[..., 2]
        orange = (r_ > 190) & (g_ > 70) & (g_ < 160) & (b_ < 100) & r
        orange = ndi.binary_opening(orange, iterations=1)
        lab, n = ndi.label(orange)
        if not n:
            return np.zeros_like(r)
        sz = ndi.sum(orange, lab, range(1, n + 1)); btn = lab == (np.argmax(sz) + 1)
        wh = (img.min(-1) > 150) & ((img.max(-1) - img.min(-1)) < 70) & r
        body = ndi.binary_closing(wh | btn, iterations=2)
        lab, n = ndi.label(body)
        ids = np.unique(lab[ndi.binary_dilation(btn, iterations=3) & body])
        ids = ids[ids > 0]
        m = np.isin(lab, ids)
        # the handset only: within 1.6x button-distance radius cap
        cy, cx = ndi.center_of_mass(btn)
        m &= np.hypot(yy - cy, xx - cx) < 140
        return ndi.binary_fill_holes(m)
    m = skin_like(img) & (dd > 30) & r
    m = ndi.binary_opening(m, iterations=2)
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=3))
    lab, n = ndi.label(m)
    if not n:
        return m
    if sel in ('her', 'his'):
        zone = ((xx < 380) & (yy > 820)) if sel == 'her' else ((xx > 600) & (yy < 380))
        cnt = ndi.sum(zone, lab, range(1, n + 1))
        m = lab == (np.argmax(cnt) + 1)
        ey, ex = (1700, -300) if sel == 'her' else (-300, 1350)
        dist = np.hypot(yy - ey, xx - ex)
        thr = np.percentile(dist[m], 60)
        m = m & (dist >= thr)
    else:
        sz = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i, s in enumerate(sz) if s > 3000])
    return m


def moments(m):
    return float(m.sum()), np.array(ndi.center_of_mass(m))


anchors = {}
for a in anchors_s.split(','):
    i, p = a.split(':', 1)
    anchors[int(i)] = p
fits = {}
checks = []
for i, kp in anchors.items():
    cell = load(os.path.join(d, '%s-%02d.png' % (src, i)))
    valid = load(os.path.join(d, ('valid-%02d.png' if src == 'al' else src + '-valid-%02d.png') % i), 'L') > 127
    key = load(kp)
    mc = part_mask(cell, valid)
    mk = part_mask(key)
    Ac, cc = moments(mc)
    Ak, ck = moments(mk)
    s = float(np.sqrt(Ak / Ac))
    t = ck - s * cc
    fits[i] = (s, float(t[1]), float(t[0]))
    w = warp(cell, s, t[1], t[0], (H, W))
    mw = part_mask(w)
    cm, c90 = chamfer(mw.astype(float), mk.astype(float))
    print('anchor %d: s %.3f tx %.1f ty %.1f | part outline vs key after fit: mean %.2f%% p90 %.2f%% of width' % (i, s, t[1], t[0], cm, c90), flush=True)
    e1 = mw ^ ndi.binary_erosion(mw, iterations=2)
    e2 = mk ^ ndi.binary_erosion(mk, iterations=2)
    v = key * 0.5
    v[e1] = [255, 60, 60]; v[e2] = [60, 255, 60]
    checks.append(resize(v, (341, 512)))
save(np.concatenate(checks, 1), os.path.join(d, '%s-anchors.png' % part))
ks = sorted(fits)
cells = [int(c) for c in cells_s.split(',')]
out = {}
for c in cells:
    if c <= ks[0]:
        p = fits[ks[0]]
    elif c >= ks[-1]:
        p = fits[ks[-1]]
    else:
        lo = max(k for k in ks if k <= c); hi = min(k for k in ks if k >= c)
        tt = 0 if hi == lo else (c - lo) / (hi - lo)
        p = tuple(fits[lo][j] * (1 - tt) + fits[hi][j] * tt for j in range(3))
    s, tx, ty = p
    img = load(os.path.join(d, '%s-%02d.png' % (src, c)))
    valid = load(os.path.join(d, ('valid-%02d.png' if src == 'al' else src + '-valid-%02d.png') % c), 'L')
    w = warp(img, s, tx, ty, (H, W))
    v = warp(valid, s, tx, ty, (H, W), order=0) > 127
    w = np.where(v[..., None], w, plate)
    save(w, os.path.join(d, '%s-%02d.png' % (part, c)))
    save(v * 255, os.path.join(d, '%s-valid-%02d.png' % (part, c)))
    out[c] = [round(x, 4) for x in p]
json.dump(dict(selector=sel, anchors={k: [round(x, 4) for x in v] for k, v in fits.items()}, cells=out),
          open(os.path.join(d, '%s-fit.json' % part), 'w'), indent=1)
