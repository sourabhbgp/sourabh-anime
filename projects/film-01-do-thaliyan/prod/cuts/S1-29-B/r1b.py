"""S1-29-B round 1, step 2: cut both sheets, register every cell on the door frame (whole-cell scale + shift), tone,
figure mattes (rembg) of the four figure cells. Cell space: F = plate px offset FR[0], FR[1]; D = offset DR[0], DR[1]."""
import sys, os; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from r1a import *
R = T + 'r1/'
K = L.load(T + 'key-full.png'); E = L.load(T + 'empty-open.png')
def cells(name, S_, O, C_, RG_, ref):
    if not os.path.exists(R + name + '-x2.png'): L.up2(D + name + '-raw.png', R + name + '-x2.png')
    S = L.load(R + name + '-x2.png', (2 * S_[0], 2 * S_[1])); x0, y0, x1, y1 = RG_; KR = ref[y0:y1, x0:x1]
    ex = [[DOOR[0] - x0 - 4, DOOR[1] - y0 - 4, DOOR[0] + DOOR[2] - x0 + 4, DOOR[1] + DOOR[3] - y0 - 12]]
    for i, (cx, cy) in enumerate(O):
        c = cv2.resize(S[2 * cy:2 * cy + 2 * C_[1], 2 * cx:2 * cx + 2 * C_[0]], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
        X, r = L.register(c, KR, ex, scales=np.arange(0.94, 1.0601, 0.005))
        X, r = L.register(c, KR, ex, scales=np.arange(r['scale'] - 0.004, r['scale'] + 0.0041, 0.001))
        X = L.tone(X, KR, ex); L.save(X, R + '%s%d.png' % (name[-1], i + 1))
        d = np.abs(L.blur(X, 3) - L.blur(KR, 3)).max(2); zone = ~L.boxmask(KR.shape, ex)
        print('%s cell %d scale %.3f shift %.1f,%.1f err %.2f | frame diff mean %.1f p95 %.1f' % (name, i + 1, r['scale'], r['dx'], r['dy'], r['err'], d[zone].mean(), np.percentile(d[zone], 95)))
        if name[-1] == 'F':
            m = L.matte_rembg(X); L.save(np.repeat(m[..., None] * 255, 3, 2), R + 'm%d.png' % (i + 1)); ys, xs = np.where(m > 0.5)
            print('   figure x %d..%d y %d..%d: %d plate px tall = %.0f master px, %.3f of the opening; master head top y %.0f feet y %.0f' % (xs.min(), xs.max(), ys.min(), ys.max(), ys.max() - ys.min(), (ys.max() - ys.min()) / 2, (ys.max() - ys.min()) / 976, (y0 + ys.min()) / 2, (y0 + ys.max()) / 2))
cells('sheetF', FS, FO, FC, FR, K); cells('sheetD', DS, DO, DC, DR, E)
