"""S1-29-B round 5, step 3: image 1's bottom row (N5 pull at 62%, N4 just let go at L6, N6 arm on its way down at L7)
-> arm patches. Cut each cell, 2x upscale, back to the CR region, register on its pre-fill (leaf, head, frame), tone, then
mask = strong change against what lies UNDER in the build (base figure with the hanging arm + leaf), kept inside the
arm zone so face and print stay the held base. Writes /tmp/s1lib/s29b/r5/patch-<cell>.npy (RGBA, DR region) + checks.
Image 1's top row (crack) is not used (gaps all 35 to 40%); see r5b.py. Run: prod/lib/py prod/cuts/S1-29-B/r5c.py"""
import sys, os; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from r1a import DR, T, D
from r5lib import R5
CR = [40, 6, 656, 930]; W, H = CR[2] - CR[0], CR[3] - CR[1]
if not os.path.exists(R5 + 'sheetR5-x2.png'): L.up2(D + 'sheetR5-raw.png', R5 + 'sheetR5-x2.png')
S = L.load(R5 + 'sheetR5-x2.png')
CELLS = {'N5': (0, 627), 'N4': (419, 627), 'N6': (838, 627)}
ZONE = [150, 400, 610, 930]                    # DR px: shoulder down, picture-left half to the ring (arm only)
chk = []
for k, (x, y) in CELLS.items():
    c = cv2.resize(S[2 * y:2 * (y + 624), 2 * x:2 * (x + 416)], (W, H), interpolation=cv2.INTER_AREA)
    pre = L.load(R5 + 'pre-%s.png' % k)[CR[1]:CR[3], CR[0]:CR[2]]; und = L.load(R5 + 'under-%s.png' % k)
    # register on HER (head, neck, shoulders, DR x 200..560 y 110..420): the model drew her about 20 px off the frame
    hx0, hy0, hx1, hy1 = 200 - CR[0], 110 - CR[1], 560 - CR[0], 420 - CR[1]
    ex = [[0, 0, W, hy0], [0, hy1, W, H], [0, 0, hx0, H], [hx1, 0, W, H]]
    X, r = L.register(c, pre, ex, scales=np.arange(0.96, 1.0401, 0.004))
    X, r = L.register(c, pre, ex, scales=np.arange(r['scale'] - 0.003, r['scale'] + 0.0031, 0.0005))
    X = L.tone(X, pre, ex); print(k, 'scale %.4f shift %.1f %.1f err %.2f' % (r['scale'], r['dx'], r['dy'], r['err']))
    full = und.copy(); full[CR[1]:CR[3], CR[0]:CR[2]] = X; L.save(full, R5 + 'X-%s.png' % k)
    d = np.abs(L.blur(full, 4) - L.blur(und, 4)).max(2) > 38
    z = np.zeros_like(d); z[ZONE[1]:ZONE[3], ZONE[0]:ZONE[2]] = True; d &= z
    d = ndi.binary_opening(ndi.binary_fill_holes(ndi.binary_closing(d, iterations=8)), iterations=3)
    lab, n = ndi.label(d); sz = ndi.sum(d, lab, range(1, n + 1)); d = np.isin(lab, 1 + np.where(sz > 1500)[0])
    m = np.clip(ndi.gaussian_filter(ndi.binary_dilation(d, iterations=12).astype(np.float32), 5), 0, 1) * z
    np.save(R5 + 'patch-%s.npy' % k, np.dstack([full, m * 255]).astype(np.float32))
    comp = und * (1 - m[..., None]) + full * m[..., None]; L.save(comp, R5 + 'comp-%s.png' % k)
    show = comp.copy(); e = (m > 0.05) & (m < 0.95); show[e] = [0, 255, 0]; chk.append(show)
    ys, xs = np.where(d); print(k, 'mask x %d..%d y %d..%d' % (xs.min(), xs.max(), ys.min(), ys.max()))
L.save(np.hstack(chk), R5 + 'chk-masks.png')
