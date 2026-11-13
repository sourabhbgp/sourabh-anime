#!/usr/bin/env python3
"""S1-26 build (GIF approach, headless; 2 Codex sheets): sparrow layers from two 3x2 sheets of the P2-M crop (prep.py),
grain, mist, dust, warm grade, push 1.00 to 1.08. run: prod/lib/py prod/cuts/S1-26/build.py [layers] [render]
Own pieces (library lacked them): bria-rmbg mattes on 3x upscaled bird crops (isnet-anime found ~1% of the bird and the
difference matte lost brown wing over the brown mat), mist as two static noise layers cross-dissolving."""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-26')
import s1lib as L, s1comp
from prep import CROP, CW, CH
D = 'prod/cuts/S1-26'; A = D + '/assets'; T = '/tmp/s1lib/s126'; IW, IH = 3344, 1882; N = 84
cx0, cy0, cx1, cy1 = [v * 2 for v in CROP]
CELLS = {'stand': 's1c1', 'inA': 's1c2', 'inB': 's1c3', 'flare': 's1c4', 'outA': 's1c5', 'outB': 's1c6',
         'pdown': 's2c1', 'hop': 's2c3', 'crouch': 's2c4', 'alert': 's2c5'}
GROUND = ['stand', 'pdown', 'hop', 'crouch', 'alert']; FLY = ['inA', 'inB', 'flare', 'outA', 'outB']
CB = {'stand': (264, 222, 474, 372), 'inA': (199, 34, 414, 214), 'inB': (204, 129, 424, 309), 'flare': (219, 157, 484, 342),
      'outA': (164, 12, 359, 222), 'outB': (164, 82, 379, 247), 'pdown': (224, 199, 429, 369),
      'hop': (219, 159, 449, 349), 'crouch': (199, 132, 464, 362), 'alert': (259, 222, 474, 367)}   # bird in cell px (read off the sheets)
SX, SY = (cx1 - cx0) / CW, (cy1 - cy0) / CH
def pbox(name, pad):
    a, b, c, d = CB[name]
    return [int(max(cx0, cx0 + (a - pad) * SX)), int(max(cy0, cy0 + (b - pad) * SY)), int(min(cx1, cx0 + (c + pad) * SX)), int(min(cy1, cy0 + (d + pad) * SY))]
GSHIFT = (-100, -30)   # ground poses: whole-layer place so the body sits on the card box (master x 1250-1440, y 730-850)

def bria(name):
    from rembg import new_session, remove
    s = getattr(bria, 's', None) or new_session('bria-rmbg'); bria.s = s
    X = Image.open('%s/%s.png' % (D, CELLS[name])).convert('RGB'); a, b, c, d = CB[name]
    a0, b0, c0, d0 = max(0, a - 40), max(0, b - 40), min(CW, c + 40), min(CH, d + 40)
    crop = X.crop((a0, b0, c0, d0)).resize(((c0 - a0) * 3, (d0 - b0) * 3), Image.LANCZOS)
    m = np.asarray(remove(crop, session=s, only_mask=True).resize((c0 - a0, d0 - b0), Image.LANCZOS), np.float32) / 255
    M = np.zeros((CH, CW), np.float32); M[b0:d0, a0:c0] = m
    b = M > 0.5; gaps = ndi.binary_fill_holes(b) & ~b; lab, k = ndi.label(gaps)     # pinholes between feathers: closed
    if k: M[np.isin(lab, 1 + np.where(ndi.sum(gaps, lab, range(1, k + 1)) < 40)[0])] = 1.0
    return M

def layers():
    plate = L.load(A + '/plate.png'); R = {}
    for name in GROUND + FLY:
        full, m, info = L.pose('%s/%s.png' % (D, CELLS[name]), base=plate, plate=plate, exclude=[pbox(name, 20)],
                               inbox=pbox(name, 60), crop=list(CROP), matte=bria(name))
        S = L.shadow(info['fg'], plate, m) if name in GROUND + ['flare'] else None
        ys, xs = np.where(m > 0.5)
        R[name] = dict(m=m, fg=info['fg'], S=S, cx=float(xs.mean()), cy=float(ys.mean()), ok=info['ok'],
                       bb=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())])
    meta = {}
    for grp, names in (('bird', GROUND), ('fly', FLY)):
        u = np.max([R[n]['m'] for n in names], 0); box = L.bbox(u, pad=16)
        for n in names: meta[n] = dict(box=L.save_rgba(R[n]['fg'], R[n]['m'], box, '%s/%s-%s.png' % (A, grp, n)), cx=R[n]['cx'], cy=R[n]['cy'], bb=R[n]['bb'], ok=R[n]['ok'])
    sh = [n for n in GROUND + ['flare'] if R[n]['S'] is not None]
    u = np.max([1 - R[n]['S'] for n in sh], 0); box = L.bbox((u > 0.01).astype(np.float32), pad=8)
    for n in sh: meta[n]['sbox'] = L.save_shadow(R[n]['S'], box, '%s/shadow-%s.png' % (A, n))
    json.dump(meta, open(D + '/layers.json', 'w'), indent=1)
    for n in meta: print(n, meta[n]['bb'], 'master', [round(v / 2) for v in meta[n]['bb']], 'ok' if meta[n]['ok'] else 'MATTE FAIL')

def kit_assets(meta):
    rng = np.random.default_rng(26)
    # grain: one cooked rice grain on the weave at the beak tip of the peck-down drawing (after the ground shift)
    g = Image.new('RGBA', (40, 24), (0, 0, 0, 0)); a = np.zeros((24, 40), np.float32); yy, xx = np.mgrid[0:24, 0:40]
    a[((xx - 20) / 9.0) ** 2 + ((yy - 12) / 4.2) ** 2 <= 1] = 1; a = ndi.gaussian_filter(a, 0.8)
    rgb = np.dstack([np.full((24, 40), v, np.float32) for v in (246, 240, 226)]); rgb[yy > 13] *= 0.86
    Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8), 'RGBA').save(A + '/grain.png')
    # mist: two soft noise fields, far yard only (master y < 440, x < 1050), clear of the post (x 590-670) and the verandah
    def field(seed):
        r = np.random.default_rng(seed); n = sum(ndi.gaussian_filter(r.random((IH // 8, IW // 8)), s) * w for s, w in ((10, 1.0), (4, 0.5)))
        n = (n - n.min()) / (n.max() - n.min()); return np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((IW, IH), Image.BICUBIC), np.float32) / 255
    reg = np.zeros((IH, IW), np.float32); reg[:880, :2100] = 1; reg[:, 1170:1350] = 0
    reg = ndi.gaussian_filter(reg, 30); reg *= np.clip(np.linspace(1.4, 0.2, IH), 0, 1)[:, None]   # thicker low, near the ground
    for k, seed in enumerate((1, 2)):
        al = np.clip(field(seed) * 1.3 - 0.15, 0, 1) * reg * 0.30
        Image.fromarray(np.dstack([np.full((IH, IW), v, np.uint8) for v in (238, 228, 216)] + [(al * 255).astype(np.uint8)]), 'RGBA').save('%s/mist%d.png' % (A, k))
    # warm grade: 3% warmer at the end (multiply)
    Image.new('RGB', (16, 9), (255, 251, 243)).save(A + '/warm.png')

def spec(meta):
    def C(n): return meta[n]['cx'], meta[n]['cy']
    sx, sy = C('stand'); sx += GSHIFT[0]; sy += GSHIFT[1]
    # flight targets (plate px, bird centre). In from upper left over the lota; out back the same way.
    fx, fy = C('flare')
    tgt = {36: ('inA', 200, 640), 37: ('inA', 760, 760), 38: ('inB', 1330, 890), 39: ('inB', 1920, 1110),
           40: ('flare', fx + GSHIFT[0], fy + GSHIFT[1] - 20), 41: ('flare', fx + GSHIFT[0], fy + GSHIFT[1] - 10),
           67: ('outA', 2400, 1060), 68: ('outA', 1820, 880), 69: ('outB', 1250, 760), 70: ('outB', 520, 560)}
    fsched, fslide = [[0, None]], [[0, 0, 0]]
    for f in range(36, 72):
        if f in tgt:
            n, x, y = tgt[f]; fsched.append([f, n]); fslide.append([f, round(x - C(n)[0], 1), round(y - C(n)[1], 1)])
        elif f in (42, 71): fsched.append([f, None])
    # hold flight offsets on held frames: slide keys only at tgt frames; between 41 and 67 it is off
    fslide = [[0, fslide[1][1], fslide[1][2]]] + fslide[1:]
    fslide.insert(fslide.index(next(k for k in fslide if k[0] == 67)), [66, fslide[next(i for i, k in enumerate(fslide) if k[0] == 67)][1], fslide[next(i for i, k in enumerate(fslide) if k[0] == 67)][2]])
    for k in fslide: pass
    gs = [[0, None], [42, 'stand'], [44, 'pdown'], [46, 'stand'], [48, 'pdown'], [51, 'stand'], [53, 'alert'], [56, 'hop'],
          [58, 'pdown'], [60, 'stand'], [62, 'pdown'], [64, 'stand'], [65, 'crouch'], [67, None]]
    shs = [[f, n] for f, n in gs] ; shs.insert(1, [40, 'flare']); shs.sort(key=lambda r: r[0])
    shs = [[f, n] for f, n in shs if not (f == 42 and False)]
    B = meta['stand']['box']; FB = meta['fly']['box'] if 'fly' in meta else meta['inA']['box']
    layers = [{'id': 'plate', 'src': 'plate.png'},
              {'id': 'mist0', 'src': 'mist0.png', 'op': [[0, 0.9], [N, 0.45, 'smooth']]},
              {'id': 'mist1', 'src': 'mist1.png', 'op': [[0, 0.35], [N, 0.85, 'smooth']]},
              {'id': 'grain', 'src': 'grain.png', 'box': [round(meta['grain'][0] - 20), round(meta['grain'][1] - 12)],
               'op': [[61, 1], [62, 0]]},
              {'id': 'shadow', 'states': {n: 'shadow-%s.png' % n for n in GROUND + ['flare']}, 'sched': shs,
               'box': meta['stand']['sbox'], 'blend': 'multiply',
               'slide': [[0, GSHIFT[0], GSHIFT[1]]]},
              {'id': 'bird', 'states': {n: 'bird-%s.png' % n for n in GROUND}, 'sched': gs, 'box': B, 'figure': True, 'free': True,
               'slide': [[0, GSHIFT[0], GSHIFT[1]]]},
              {'id': 'fly', 'states': {n: 'fly-%s.png' % n for n in FLY}, 'sched': fsched, 'box': meta['inA']['box'],
               'figure': True, 'free': True, 'slide': fslide},
              {'id': 'warm', 'src': 'warm.png', 'box': [0, 0, IW, IH], 'blend': 'multiply', 'op': [[0, 0], [N, 1]]}]
    return {'cut': 'S1-26', 'frames': N, 'iw': IW, 'ih': IH,
            'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': N, 'z': 1.08, 'cx': 0.5, 'cy': 0.5}],
            'layers': layers, 'kit': {'dust': [700, 250, 2300, 1250, 8, 0.45]}}

if __name__ == '__main__':
    if 'layers' in sys.argv: layers()
    if 'render' in sys.argv:
        meta = json.load(open(D + '/layers.json'))
        # grain at the peck-down beak tip: leftmost-lowest matte point of the peck-down drawing, in plate px, plus the ground shift
        m = np.asarray(Image.open(A + '/bird-pdown.png'))[..., 3] > 128; x0, y0 = meta['pdown']['box'][:2]
        ys, xs = np.where(m); sel = xs < xs.min() + 14; i = np.argmax(np.where(sel, ys, -1)); tip = (x0 + xs[i] + GSHIFT[0] + 6, y0 + ys[i] + GSHIFT[1] - 3)   # beak tip = lowest px of the leftmost 14 px
        meta['grain'] = tip; print('grain at plate', tip, 'master', (tip[0] / 2, tip[1] / 2))
        kit_assets(meta); S = spec(meta); json.dump(S, open(D + '/spec.json', 'w'), indent=1)
        proj = 'video/s1-prod/s1-26'
        s1comp.render(s1comp.build(S, proj, A), 'render/cuts/S1-26.mp4')
