"""how far each sheet cell sits from its template cell (bg outside the figure): scale + shift in cell px."""
import sys, numpy as np; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-27'); import s1lib as L
from b2 import cells
from PIL import Image
for d, sh, tp, grid, ex in [('prod/cuts/S1-27/', 'neck-sheet-raw.png', 'neck-template.png', (3, 2, 508, 6), [[20, 20, 490, 508]]),
                            ('prod/cuts/S1-28/', 'stroke-sheet-raw.png', 'stroke-template.png', (2, 2, 625, 4), [[0, 0, 360, 625], [300, 0, 625, 330], [330, 400, 480, 625]])]:
    T = np.asarray(cells(d + tp, *grid)[0], np.float32)
    for i, c in enumerate(cells(d + sh, *grid)):
        X = np.asarray(c.resize(T.shape[1::-1], Image.LANCZOS), np.float32)
        _, r = L.register(X, T, ex, scales=np.arange(0.95, 1.051, 0.005)); print(d[-6:], i, 'scale %.3f dx %.1f dy %.1f err %.2f' % (r['scale'], r['dx'], r['dy'], r['err']))
