"""S1-29-B step 2: cut the sheet, register every cell on the key frame's door frame (whole-cell scale + shift), tone."""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2, os
from b1 import *
if not os.path.exists(T + 'sheet-x2.png'): L.up2(D + 'sheet-raw.png', T + 'sheet-x2.png')
S = L.load(T + 'sheet-x2.png'); K = L.load(T + 'key-full.png'); x0, y0, x1, y1 = RG; KR = K[y0:y1, x0:x1]
ex = [[DOOR[0] - x0 - 4, DOOR[1] - y0 - 4, DOOR[0] + DOOR[2] - x0 + 4, DOOR[1] + DOOR[3] - y0 - 12]]   # the opening (sill kept for the fit)
chk = []
for i in range(10):
    cx, cy = cellxy(i); c = cv2.resize(S[2 * cy:2 * cy + 2 * CH, 2 * cx:2 * cx + 2 * CW], (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
    X, r = L.register(c, KR, ex, scales=np.arange(0.94, 1.0601, 0.005))
    X, r = L.register(c, KR, ex, scales=np.arange(r['scale'] - 0.004, r['scale'] + 0.0041, 0.001))
    X = L.tone(X, KR, ex); L.save(X, T + 'cell%d.png' % (i + 1))
    d = np.abs(L.blur(X, 3) - L.blur(KR, 3)).max(2); zone = ~L.boxmask(KR.shape, ex)
    print('cell %d scale %.3f shift %.1f,%.1f err %.2f | frame diff mean %.1f p95 %.1f' % (i + 1, r['scale'], r['dx'], r['dy'], r['err'], d[zone].mean(), np.percentile(d[zone], 95)))
    chk.append(np.hstack([X, np.repeat(np.clip(d * 3, 0, 255)[..., None], 3, 2)])[::2, ::2])
L.save(np.vstack([np.hstack(chk[:5]), np.hstack(chk[5:])]), T + 'chk-cells.jpg', q=88)
