"""Assemble one moving part: RGBA layers in chart order over the part's plate, timing.json, QA, strip.

usage: assemble.py <spec.json>
spec: {
  "part": "pull", "cut": "S1-04b", "plate": "<path>", "roi": "<mask path>", "white_roi": "<mask path or null>",
  "mode": "skin" | "diff", "thr": 30, "slow": true,
  "static_layers": [{"name": "handset-clip", "path": "...png RGBA", "on": ["01", "02"]}],
  "drawings": [{"id": "K1", "src": "key:<path>" | "cell:<work dir>/<prefix>", "n": 3, "outkey": "<key path>",
                "white": false, "frames": 2, "ease": "..."}],
  "chart": "K1 2, g2 2, ...", "notes": "..."
}
writes anim/<part>/NN.png (full-frame RGBA, NN = drawing order), plate.png copy path in timing.json,
anim/<part>/timing.json, qa.json, strip.png (9:16 crop, every drawing), preview-<NN>.png not written (comp on demand).
"""
import os, sys, json, shutil
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import *

spec = json.load(open(sys.argv[1]))
part = spec['part']
out = os.path.join(ROOT, 'anim', part)
os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
    if f[:2].isdigit() and f.endswith('.png'):
        os.remove(os.path.join(out, f))
plate = load(spec['plate'])
H, W = plate.shape[:2]
roi = load(spec['roi'], 'L') > 127
wroi = (load(spec['white_roi'], 'L') > 127) if spec.get('white_roi') else None
mode = spec.get('mode', 'skin')
thr = float(spec.get('thr', 30))


def key_matte(f):
    if mode in ('diff', 'skinunion'):
        dd = ndi.gaussian_filter(np.abs(f - plate).sum(-1), 1.0)
        m = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_dilation(dd > 20, iterations=3), iterations=4)) & roi
        return np.clip(ndi.gaussian_filter(m.astype(np.float32), 2) * 1.5, 0, 1)
    return matte(f, plate, np.ones((H, W), bool), thr=45, min_area=2500)


def cell_matte(f, valid, white):
    r = roi & valid
    if mode == 'diff':
        dd = ndi.gaussian_filter(np.abs(f - plate).sum(-1), 1.5)
        m = ndi.binary_opening((dd > thr) & r, iterations=1)
        m = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_dilation(m, iterations=6), iterations=6)) & r
        a = np.clip(ndi.gaussian_filter(m.astype(np.float32), 4) * 1.6, 0, 1)
        return a * np.clip(ndi.gaussian_filter(r.astype(np.float32), 4) * 2, 0, 1)
    if mode == 'skinunion':
        ps = ndi.binary_dilation(ndi.binary_opening(skin_like(plate), iterations=1), iterations=7)
        m = (skin_like(f) | ps) & r
        m = ndi.binary_opening(m, iterations=1)
        lab, n = ndi.label(m)
        if n:
            sz = ndi.sum(m, lab, range(1, n + 1))
            m = np.isin(lab, [i + 1 for i, s_ in enumerate(sz) if s_ > 600])
        m = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_dilation(m, iterations=4), iterations=3)) & r
        a = np.clip(ndi.gaussian_filter(m.astype(np.float32), 1.5) * 1.4, 0, 1)
        return a * np.clip(ndi.gaussian_filter(r.astype(np.float32), 3) * 2, 0, 1)
    extra = None
    if white and wroi is not None:
        dd = ndi.gaussian_filter(np.abs(f - plate).sum(-1), 1.0)
        wh = (f.min(-1) > 150) & ((f.max(-1) - f.min(-1)) < 75) & (dd > 35) & wroi
        wh = ndi.binary_opening(wh, iterations=1)
        # keep white blobs near skin (handset in a hand) or large (handset body)
        lab, n = ndi.label(wh)
        if n:
            sz = ndi.sum(wh, lab, range(1, n + 1))
            wh = np.isin(lab, [i + 1 for i, s in enumerate(sz) if s > 400])
        extra = ndi.binary_dilation(wh, iterations=2) & wroi
    return matte_skin(f, plate, r, thr=thr, extra=extra)


layers, alphas, ids, comps = [], [], [], []
timing = []
files = {}
for k, dr in enumerate(spec['drawings'], 1):
    if 'same_as' in dr:
        j = dr['same_as']
        layers.append(layers[j]); alphas.append(alphas[j]); ids.append(dr['id']); comps.append(comps[j])
        timing.append(dict(file=timing[j]['file'], id=dr['id'], frames=dr['frames'], ease=dr.get('ease', ''), source='repeat of drawing %d' % (j + 1)))
        continue
    kind, v = dr['src'].split(':', 1)
    if kind == 'key':
        f = load(v)
        a = key_matte(f)
    else:
        d, prefix = os.path.split(v)
        n = int(dr['n'])
        wd = os.path.join(ROOT, 'anim/work', d)
        f = load(os.path.join(wd, 'al-%02d.png' % n))
        valid = load(os.path.join(wd, 'valid-%02d.png' % n), 'L') > 127
        fit = None
        if prefix != 'al':
            fit = json.load(open(os.path.join(wd, '%s-fit.json' % prefix)))['cells'][str(n)]
        if mode in ('skinunion', 'diff') and fit is not None:
            # background-free comparisons need the refit applied first
            sc, tx, ty = fit
            f = warp(f, sc, tx, ty, (H, W))
            valid = warp(valid.astype(np.float32), sc, tx, ty, (H, W), order=0) > 0.5
            f = np.where(valid[..., None], f, plate)
            fit = None
        if mode == 'skinunion':
            bg = ~(skin_like(f) | skin_like(plate)) & valid
            f = local_color_match(f, plate, ndi.binary_erosion(bg, iterations=3))
        a = cell_matte(f, valid, dr.get('white', False))
        if fit is not None:
            sc, tx, ty = fit
            f = warp(f, sc, tx, ty, (H, W))
            a = warp(a, sc, tx, ty, (H, W))
            valid = warp(valid.astype(np.float32), sc, tx, ty, (H, W), order=0) > 0.5
            a = a * valid
        if dr.get('outkey'):
            # outside the sheet crop the cell has no drawing: use the nearest key's arm there, slid sideways so it
            # meets the cell's arm at the crop edge, cross-faded over an 80 px band inside the crop
            kf = load(dr['outkey'])
            ka = key_matte(kf)
            rows = np.nonzero(valid.any(1))[0]
            top, bot = (rows.min(), rows.max()) if len(rows) else (0, H - 1)
            kf2, ka2 = kf.copy(), ka.copy()
            for name_, bands, sl in (('top', [(top + 10, top + 50), (top + 50, top + 140)], slice(0, top + 90)),
                                     ('bottom', [(bot - 50, bot - 10), (bot - 140, bot - 50)], slice(bot - 90, H))):
                done = False
                for r0, r1 in bands:
                    cs = skin_like(f[r0:r1]) & (a[r0:r1] > 0.5)
                    ks = skin_like(kf[r0:r1]) & (ka[r0:r1] > 0.5)
                    if cs.sum() > 200 and ks.sum() > 200:
                        dx = float(np.nonzero(cs)[1].mean() - np.nonzero(ks)[1].mean())
                        kf2[sl] = warp(kf, 1.0, dx, 0, (H, W))[sl]
                        ka2[sl] = warp(ka, 1.0, dx, 0, (H, W))[sl]
                        print('  %s %s key arm slid dx %.0f (rows %d-%d)' % (dr['id'], name_, dx, r0, r1))
                        done = True
                        break
                if not done:
                    ka2[sl] = 0
                    print('  %s %s: no cell arm at this edge, key arm not used' % (dr['id'], name_))
            band = float(dr.get('blend', 80))
            wgt = np.clip(1 - ndi.distance_transform_edt(valid) / band, 0, 1).astype(np.float32)
            f = f * (1 - wgt[..., None]) + kf2 * wgt[..., None]
            a = a * (1 - wgt) + ka2 * wgt
    L = to_rgba(f, a)
    nn = '%02d' % (len(set(t['file'] for t in timing)) + 1)
    save(L, os.path.join(out, nn + '.png'))
    statics = [load(s['path'], 'RGBA') for s in spec.get('static_layers', []) if nn in s.get('on', [])]
    c = comp(plate, statics + [L]) if statics else comp(plate, [L])
    layers.append(L); alphas.append(a); ids.append(dr['id']); comps.append(c)
    timing.append(dict(file=nn + '.png', id=dr['id'], frames=dr['frames'], ease=dr.get('ease', ''),
                       source=dr['src'] + (('#%s' % dr['n']) if 'n' in dr else '')))


def part_mask(c, a):
    m = a > 0.5
    return m


qa = []
for i in range(1, len(comps)):
    cm, c90 = chamfer(alphas[i - 1], alphas[i])
    ca = np.array(ndi.center_of_mass(alphas[i - 1] > 0.5)) if (alphas[i - 1] > 0.5).any() else np.zeros(2)
    cb = np.array(ndi.center_of_mass(alphas[i] > 0.5)) if (alphas[i] > 0.5).any() else np.zeros(2)
    crop = (slice(None), slice(80, 944))
    ch = float((np.abs(comps[i] - comps[i - 1]).sum(-1)[crop] > 40).mean() * 100)
    outside = (alphas[i - 1] < 0.02) & (alphas[i] < 0.02)
    leak = float(np.abs(comps[i] - comps[i - 1]).sum(-1)[outside].max()) if outside.any() else 0.0
    qa.append(dict(pair='%s->%s' % (ids[i - 1], ids[i]), outline_mean_pct=round(cm, 2), outline_p90_pct=round(c90, 2),
                   centroid_shift_pct=round(float(np.hypot(*(ca - cb))) / W * 100, 2),
                   area_change=round(float(abs((alphas[i] > .5).sum() - (alphas[i - 1] > .5).sum()) / max((alphas[i - 1] > .5).sum(), 1)), 3),
                   changed_pct_of_916=round(ch, 2), max_change_outside_layers=round(leak, 1)))
    print(qa[-1])
json.dump(qa, open(os.path.join(out, 'qa.json'), 'w'), indent=1)
json.dump(dict(part=part, cut=spec.get('cut'), fps=30, plate=os.path.relpath(spec['plate'], out),
               crop_916=spec.get('crop_916', [80, 0, 944, 1536]),
               static_layers=[dict(s, path=os.path.relpath(s['path'], out)) for s in spec.get('static_layers', [])],
               chart=spec.get('chart'), drawings=timing, total_frames=sum(t['frames'] or 0 for t in timing),
               notes=spec.get('notes', '')), open(os.path.join(out, 'timing.json'), 'w'), indent=1)
x0, y0, x1, y1 = spec.get('strip_box', [80, 0, 944, 1536])
th = []
for c, idd in zip(comps, ids):
    th.append(resize(c[y0:y1, x0:x1], (216, int(216 * (y1 - y0) / (x1 - x0)))))
rowsz = 6
blank = np.zeros_like(th[0])
rows = [np.concatenate(th[k:k + rowsz] + [blank] * (rowsz - len(th[k:k + rowsz])), 1) for k in range(0, len(th), rowsz)]
save(np.concatenate(rows, 0), os.path.join(out, 'strip.png'))
print('frames', sum(t['frames'] or 0 for t in timing))
