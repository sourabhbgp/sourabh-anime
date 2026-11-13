"""S1-32 (HAND-M whole, 36 f): the drop. Run: prod/lib/py prod/cuts/S1-32/build.py [--render]
plate = HAND-M 2x (the painted drop = state 1). drop = ONE fixed feathered mask (card box 770,590,100,130 master),
states 2..4 = cells of the one drop sheet, registered on the plate outside the drop and tone matched.
Kit (code): leaf shadows drifting (multiply map from the plate's own sun patches, as S1-29), one glint on the plate rim."""
import sys, json, numpy as np; sys.path.insert(0, 'prod/lib'); import s1lib as L
from PIL import Image
from scipy import ndimage as ndi
D = 'prod/cuts/S1-32/'; A = D + 'assets/'; F = 36
P = L.load(A + 'plate.png')
CB = [1440, 1120, 1840, 1520]                       # sheet cell = master (720,560)-(920,760) in plate px
MB = [1540, 1180, 1740, 1440]                       # the card's fixed mask box, plate px
S = Image.open(D + 'drop-sheet-raw.png').convert('RGB'); k = S.size[0] / 1254
cells = [S.crop((round(c * 629 * k), round(r * 629 * k), round((c * 629 + 625) * k), round((r * 629 + 625) * k))) for r in range(2) for c in range(2)]
Pc = P[CB[1]:CB[3], CB[0]:CB[2]]
yy, xx = np.mgrid[0:400, 0:400].astype(np.float32); x0, y0, x1, y1 = [v - o for v, o in zip(MB, CB[:2] * 2)]
fe = 14; mask = np.clip(np.minimum.reduce([xx - x0, x1 - xx, yy - y0, y1 - yy]) / fe, 0, 1); mask = mask * mask * (3 - 2 * mask)
ex = [[x0, y0, x1, y1]]
for i, n in ((1, 's2'), (2, 's3'), (3, 's4')):
    X = np.asarray(cells[i].resize((400, 400), Image.LANCZOS), np.float32)
    Xr, r = L.register(X, Pc, ex, scales=np.arange(0.98, 1.0201, 0.0025)); Xt = L.tone(Xr, Pc, ex)
    out = Pc * (1 - mask[..., None]) + Xt * mask[..., None]
    a = mask[y0 - 0:y1, x0:x1]
    Image.fromarray(np.dstack([np.clip(Xt[y0:y1, x0:x1], 0, 255), a * 255]).astype(np.uint8), 'RGBA').save(A + 'drop-%s.png' % n)
    print(n, 'scale %.4f dx %.2f dy %.2f err %.2f' % (r['scale'], r['dx'], r['dy'], r['err']))
# leaf shadows: the plate's sun patches on the floor and wall, a soft multiply copy that drifts (as S1-29 dapple.py)
BOX = [1860, 60, 3344, 1200]; bx0, by0, bx1, by1 = BOX; l = L.lum(P[by0:by1, bx0:bx1]); band = ndi.gaussian_filter(l, 14) - ndi.gaussian_filter(l, 90)
p = np.clip((band - np.percentile(band, 20)) / (np.percentile(band, 95) - np.percentile(band, 20)), 0, 1); Sm = 1 - 0.08 * p
f = 110; ry = np.clip(np.minimum(np.arange(Sm.shape[0]), Sm.shape[0] - 1 - np.arange(Sm.shape[0])) / f, 0, 1); rx = np.clip(np.minimum(np.arange(Sm.shape[1]), Sm.shape[1] - 1 - np.arange(Sm.shape[1])) / f, 0, 1)
w = np.outer(ry * ry * (3 - 2 * ry), rx * rx * (3 - 2 * rx)); Sm = 1 - (1 - Sm) * w; L.save_shadow(Sm, [0, 0, Sm.shape[1], Sm.shape[0]], A + 'dapple.png')
# glint: a small soft star on the plate's near rim highlight (master about 1235, 805)
g = 64; yy, xx = np.mgrid[-g:g, -g:g].astype(np.float32); rr = np.hypot(xx, yy)
star = np.clip(np.exp(-(rr / 7) ** 2) + 0.55 * np.exp(-(np.abs(yy) / 1.6) ** 2 - (np.abs(xx) / 44) ** 2) + 0.4 * np.exp(-(np.abs(xx) / 1.6) ** 2 - (np.abs(yy) / 28) ** 2), 0, 1)
Image.fromarray(np.dstack([np.full((2 * g, 2 * g), 255, np.uint8), np.full((2 * g, 2 * g), 250, np.uint8), np.full((2 * g, 2 * g), 236, np.uint8), (star * 230).astype(np.uint8)]), 'RGBA').save(A + 'glint.png')
lip = (815 / 1672, 640 / 941); z1 = 1.06
Sp = {'cut': 'S1-32', 'frames': F, 'iw': 3344, 'ih': 1882,
      'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': F, 'z': z1, 'cx': lip[0] + (0.5 - lip[0]) / z1, 'cy': lip[1] + (0.5 - lip[1]) / z1, 'ease': 'lin'}],
      'layers': [{'id': 'plate', 'src': 'plate.png'},
                 {'id': 'dapple', 'src': 'dapple.png', 'blend': 'multiply', 'box': BOX[:2], 'slide': [[0, 0, 0], [F, 12, 5]]},
                 {'id': 'drop', 'box': [MB[0], MB[1]], 'states': {'s2': 'drop-s2.png', 's3': 'drop-s3.png', 's4': 'drop-s4.png'},
                  'sched': [[0, None], [14, 's2'], [18, 's3'], [21, 's4']]},
                 {'id': 'glint', 'src': 'glint.png', 'box': [2470 - g, 1610 - g], 'op': [[0, 0], [6, 0], [12, 0.9, 'smooth'], [20, 0, 'smooth']]}]}
json.dump(Sp, open(D + 'spec.json', 'w'), indent=1)
if '--render' in sys.argv:
    import s1comp; s1comp.render(s1comp.build(D + 'spec.json', 'video/s1-prod/s1-32', A), 'render/cuts/S1-32.mp4')
