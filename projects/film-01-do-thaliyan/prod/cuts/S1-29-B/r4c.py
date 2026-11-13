"""S1-29-B round 4, step 3: cut the five cells (image 1: c1 L4, c2 L5, c3 L6; image 2: A L3, C L6), 2x upscale, back to
the DR region (692x1040 plate px), register each on its pre-fill on the door frame (whole-cell scale + shift), tone.
Writes /tmp/s1lib/s29b/r4/X-<cell>.png and a diff picture. Run: prod/lib/py prod/cuts/S1-29-B/r4c.py"""
import sys, os; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from r1a import DR, T, D
R4 = T + 'r4/'; W, H = DR[2] - DR[0], DR[3] - DR[1]
for n in ('sheetR4', 'sheetR4b'):
    if not os.path.exists(R4 + n + '-x2.png'): L.up2(D + n + '-raw.png', R4 + n + '-x2.png')
S1 = L.load(R4 + 'sheetR4-x2.png'); S2 = L.load(R4 + 'sheetR4b-x2.png')
CELLS = {'c1': (S1, 0, 51, 557, 838, 'L4'), 'c2': (S1, 558, 51, 557, 838, 'L5'), 'c3': (S1, 1115, 51, 557, 838, 'L6'),
         'A': (S2, 140, 46, 620, 932, 'L3'), 'C': (S2, 776, 46, 620, 932, 'L6')}
ex = [[63, 18, 642, 1003]]
for k, (S, x, y, w, h, st) in CELLS.items():
    c = cv2.resize(S[2 * y:2 * (y + h), 2 * x:2 * (x + w)], (W, H), interpolation=cv2.INTER_AREA); pre = L.load(R4 + 'pre-%s.png' % st)
    X, r = L.register(c, pre, ex, scales=np.arange(0.96, 1.0401, 0.004))
    X, r = L.register(c, pre, ex, scales=np.arange(r['scale'] - 0.003, r['scale'] + 0.0031, 0.0005))
    X = L.tone(X, pre, ex); L.save(X, R4 + 'X-%s.png' % k)
    d = np.abs(L.blur(X, 1.5) - L.blur(pre, 1.5)).max(2); L.save(np.dstack([np.clip(d * 3, 0, 255)] * 3), R4 + 'd-%s.png' % k)
    print(k, st, 'scale %.4f shift %.1f %.1f err %.2f' % (r['scale'], r['dx'], r['dy'], r['err']))
