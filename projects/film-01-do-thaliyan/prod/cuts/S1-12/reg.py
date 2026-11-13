"""S1-12 DOG: register every dog drawing on the DOG-N plate (2x) and show where each differs from K0 and the plate."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = os.path.join(T.PROJ, 'prod/masters/DOG-N.png'); T.plate2x(M, 'plate.png'); os.makedirs('reg', exist_ok=True)
BOX = [(700, 400, 1200, 760)]
NAMES = ['K0', 'B1', 'B2', 'E1', 'S1', 'S2', 'S3']
R = {n: T.register_edit(M, 'DOG-%s.png' % n, BOX, 'reg/%s.png' % n) for n in NAMES if os.path.exists('DOG-%s.png' % n)}
x0, y0, x1, y1 = 1400, 800, 2400, 1520
rows = []
for n in R:
    d = np.abs(T.blur(R[n], 2) - T.blur(R['K0'], 2)).max(2)[y0:y1, x0:x1]
    rows.append(np.hstack([R[n][y0:y1, x0:x1], np.dstack([np.clip(d * 5, 0, 255)] * 3)]))
T.save(np.vstack(rows)[::2, ::2], 'chk-diff-vs-K0.jpg', 88)
