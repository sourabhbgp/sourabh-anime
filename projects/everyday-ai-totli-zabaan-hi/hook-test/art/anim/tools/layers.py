"""Matte aligned cells (and keys) into RGBA layers over a plate, build a check strip and step stats.

usage: layers.py <name> <plate.png> <roi_mask.png> <thr> [--white white_roi.png] <items...>
items: key:<path>  (full frame; matte = any difference vs plate)
       cell:<n>    (work/<name>/al-NN.png; matte = skin (+ white handset/cord inside white_roi))
writes work/<name>/L-<i>.png (RGBA full frame), comp-<i>.png, strip.png, stats.json
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import *

args = sys.argv[1:]
white_p = None
if '--white' in args:
    k = args.index('--white')
    white_p = args[k + 1]
    del args[k:k + 2]
CROP_Y = (180, 1204)
if '--cropy' in args:
    k = args.index('--cropy')
    CROP_Y = tuple(int(x) for x in args[k + 1].split(','))
    del args[k:k + 2]
PREFIX = ('al-', 'valid-')
if '--prefix' in args:
    k = args.index('--prefix')
    PREFIX = (args[k + 1] + '-', args[k + 1] + '-valid-')
    del args[k:k + 2]
OUT = ''
if '--out' in args:
    k = args.index('--out')
    OUT = args[k + 1] + '-'
    del args[k:k + 2]
DIFF = False
if '--diff' in args:
    DIFF = True
    args.remove('--diff')
name, plate_p, roi_p, thr = args[:4]
items = args[4:]
d = os.path.join(ROOT, 'anim/work', name)
plate = load(plate_p)
roi = load(roi_p, 'L') > 127
white_roi = (load(white_p, 'L') > 127) if white_p else None
frames, alphas, labels = [], [], []
for i, it in enumerate(items):
    kind, v = it.split(':', 1)
    if kind == 'key':
        f = load(v)
        if DIFF:
            dd = ndi.gaussian_filter(np.abs(f - plate).sum(-1), 1.0)
            m = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_dilation(dd > 20, iterations=3), iterations=4))
            a = np.clip(ndi.gaussian_filter(m.astype(np.float32), 2) * 1.5, 0, 1)
        else:
            a = matte(f, plate, np.ones_like(roi), thr=45, min_area=2500)
        lab = os.path.basename(v)[:-4]
    else:
        outkey = None
        if '@' in v:
            v, outkey = v.split('@', 1)
        f = load(os.path.join(d, PREFIX[0] + '%02d.png' % int(v)))
        extra = None
        if white_roi is not None:
            dd = ndi.gaussian_filter(np.abs(f - plate).sum(-1), 1.0)
            wh = (f.min(-1) > 165) & ((f.max(-1) - f.min(-1)) < 75) & (dd > 35) & white_roi
            wh = ndi.binary_opening(wh, iterations=1)
            extra = ndi.binary_dilation(wh, iterations=2) & white_roi
        valid = load(os.path.join(d, PREFIX[1] + '%02d.png' % int(v)), 'L') > 127
        if DIFF:
            dd = ndi.gaussian_filter(np.abs(f - plate).sum(-1), 1.5)
            m = ndi.binary_opening((dd > float(thr)) & roi & valid, iterations=1)
            m = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_dilation(m, iterations=6), iterations=6)) & roi & valid
            a = np.clip(ndi.gaussian_filter(m.astype(np.float32), 4), 0, 1)
            a = np.where(m, np.maximum(a, 0.5), a) * (ndi.gaussian_filter((roi & valid).astype(np.float32), 4))
            a = np.clip(a * 1.6, 0, 1)
        else:
            a = matte_skin(f, plate, roi & valid, thr=float(thr), extra=extra)
        if outkey:
            # outside the sheet crop the cell has no drawing: take the nearest key's layer there, blended over 40 px
            kf = load(outkey)
            ka = matte(kf, plate, np.ones_like(roi), thr=45, min_area=2500)
            valid = load(os.path.join(d, PREFIX[1] + '%02d.png' % int(v)), 'L') > 127
            w = np.clip(1 - ndi.distance_transform_edt(valid) / 40.0, 0, 1).astype(np.float32)
            f = f * (1 - w[..., None]) + kf * w[..., None]
            a = a * (1 - w) + ka * w
        lab = 'cell' + v
    save(to_rgba(f, a), os.path.join(d, OUT + 'L-%02d.png' % i))
    c = comp(plate, [to_rgba(f, a)])
    save(c, os.path.join(d, OUT + 'comp-%02d.png' % i))
    frames.append(c); alphas.append(a); labels.append(lab)
stats = []
for i in range(1, len(frames)):
    cm, c90 = chamfer(alphas[i - 1], alphas[i])
    s = pair_stats(alphas[i - 1], alphas[i], frames[i - 1], frames[i])
    s.update(pair='%s->%s' % (labels[i - 1], labels[i]), chamfer_mean_pct=round(cm, 2), chamfer_p90_pct=round(c90, 2))
    stats.append(s)
    print(s['pair'], 'chamfer mean %.2f%% p90 %.2f%%  iou %.2f  area %.2f  changed %.1f%%' % (cm, c90, s['iou'], s['area_change'], s['changed_pct']))
json.dump(stats, open(os.path.join(d, OUT + 'stats.json'), 'w'), indent=1)
th = []
for f, a in zip(frames, alphas):
    edge = (a > 0.5) ^ ndi.binary_erosion(a > 0.5, iterations=2)
    g = f.copy(); g[edge] = [0, 255, 0]
    th.append(resize(g[150:1350], (240, 300)))
rowsz = 6
rows = [np.concatenate(th[k:k + rowsz] + [np.zeros_like(th[0])] * (rowsz - len(th[k:k + rowsz])), 1) for k in range(0, len(th), rowsz)]
save(np.concatenate(rows, 0), os.path.join(d, OUT + 'strip.png'))
