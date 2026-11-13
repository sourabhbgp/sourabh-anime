#!/usr/bin/env python3
"""S1-31 / S1-41 CAM builds (shared code): plate = up2(master), code leaf-shadow multiply layer, glint (S1-31 only).
run: prod/lib/py prod/cuts/S1-31/build.py S1-31|S1-41"""
import json, math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, 'prod/lib')
import s1lib as L
import s1comp

cut = sys.argv[1]
D = 'prod/cuts/' + cut; A = D + '/assets'; os.makedirs(A, exist_ok=True)
CFG = {'S1-31': dict(master='TOP', frames=53, z1=1.10, drift=(70, 40), op=0.22, n=16, size=(520, 150), blur=26, seed=31, glint=True),
       'S1-41': dict(master='P2', frames=48, z1=1.05, drift=(40, 18), op=0.20, n=14, size=(480, 140), blur=30, seed=41, glint=False)}[cut]
IW, IH = 3344, 1882
plate = A + '/plate.png'
if not os.path.exists(plate): L.up2('prod/masters/%s-M.png' % CFG['master'], plate)
# leaf shadows: soft dark leaf ellipses, long axis falling from upper left to lower right (as the painted streaks)
PAD = 140; LW, LH = IW + 2 * PAD, IH + 2 * PAD
rnd = random.Random(CFG['seed']); im = Image.new('L', (LW, LH), 255); d = ImageDraw.Draw(im)
for _ in range(CFG['n']):
    cx, cy = rnd.uniform(0, LW), rnd.uniform(0, LH); w = rnd.uniform(*CFG['size']); h = w * rnd.uniform(0.22, 0.34)
    tile = Image.new('L', (int(w) + 4, int(w) + 4), 255); td = ImageDraw.Draw(tile)
    td.ellipse([2, (w - h) / 2 + 2, w + 2, (w + h) / 2 + 2], fill=95)
    tile = tile.rotate(rnd.uniform(-62, -38), expand=True, fillcolor=255, resample=Image.BICUBIC)
    im.paste(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)), Image.eval(tile, lambda v: 255 - v))
im = im.filter(ImageFilter.GaussianBlur(CFG['blur']))
a = np.asarray(im).astype(float) / 255; a = 1 - (1 - a) * CFG['op'] / 0.37
Image.fromarray(np.dstack([np.clip(a * 255, 0, 255)] * 3).astype(np.uint8)).save(A + '/leaf.png')
N = CFG['frames']
layers = [{'id': 'plate', 'src': 'plate.png'},
          {'id': 'leaf', 'src': 'leaf.png', 'box': [-PAD, -PAD, LW, LH], 'blend': 'multiply',
           'slide': [[0, 0, 0], [N, CFG['drift'][0], CFG['drift'][1]]]}]
if CFG['glint']:   # Round 1: the glint is CLIPPED to the plate's rim band and travels along the rim's own ellipse.
    # Rim measured on the plate (radial luminance edges, 12 angles): centre 1359.5,853, outer edge r 166 (x) / 0.89 r (y),
    # bright lip band r 158 to 166. Per drawn frame (on twos) one RGBA state: a soft spot along the rim tangent x ring mask.
    cx, cy, q = 1359.5, 853.0, 0.89; BX, BY, BW, BH = 1170, 680, 380, 200
    yy, xx = np.mgrid[BY:BY + BH, BX:BX + BW].astype(float); r = np.hypot(xx - cx, (yy - cy) / q); th = np.arctan2((yy - cy) / q, xx - cx)
    ring = np.clip((r - 156.5) / 2.0, 0, 1) * np.clip((166.5 - r) / 2.0, 0, 1)            # soft 1 px edges, nothing past the rim
    st, sched = {}, []
    for f in range(0, N, 2):
        u = f / (N - 1); t0 = math.radians(205 + 130 * u) - 2 * math.pi                      # upper left -> over the top -> upper right
        d = np.angle(np.exp(1j * (th - t0))) * 166                                           # arc distance (px) along the rim
        a = 0.85 * np.exp(-0.5 * (d / 16.0) ** 2) * ring * min(1, f / 8, (N - 1 - f) / 12)
        rgba = np.dstack([np.full_like(a, 255), np.full_like(a, 246), np.full_like(a, 226), np.clip(a * 255, 0, 255)]).astype(np.uint8)
        n = 'g%02d' % f; Image.fromarray(rgba, 'RGBA').save(A + '/glint-%s.png' % n); st[n] = 'glint-%s.png' % n; sched.append([f, n])
    layers.append({'id': 'glint', 'box': [BX, BY, BW, BH], 'states': st, 'sched': sched})
spec = {'cut': cut, 'frames': N, 'iw': IW, 'ih': IH,
        'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': N, 'z': CFG['z1'], 'cx': 0.5, 'cy': 0.5}], 'layers': layers}
json.dump(spec, open(D + '/spec.json', 'w'), indent=1)
proj = 'video/s1-prod/' + cut.lower()
s1comp.render(s1comp.build(spec, proj, A), 'render/cuts/%s.mp4' % cut)
