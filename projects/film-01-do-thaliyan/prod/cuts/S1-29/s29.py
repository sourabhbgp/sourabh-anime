"""S1-29 local helpers (not in s1lib): the base is drawn on a 1.5x crop of the master, so drawings live in CROP space
(crop of the master at 3x = Codex 1672x941 through up2) and layers are brought to plate px (2x master) at the end."""
import sys; sys.path.insert(0, 'prod/lib'); import s1lib as L, numpy as np, cv2, os
from scipy import ndimage as ndi
D = 'prod/cuts/S1-29/'; A = D + 'assets/'; T = '/tmp/s1lib/s29/'; os.makedirs(T, exist_ok=True)
CROP = (557, 150, 1672, 777)             # master px
CW, CH = 3344, 1882                      # crop space
K = CW / (CROP[2] - CROP[0])             # crop px per master px (3.0)
def c2(x, y): return ((x - CROP[0]) * K, (y - CROP[1]) * K)          # master px -> crop px
def cbox(x0, y0, x1, y1): return [int(round(v)) for v in (*c2(x0, y0), *c2(x1, y1))]
def cplate():
    """the closed-door plate seen in crop space (from the ONE plate file)."""
    P = L.load(A + 'plate.png'); x0, y0, x1, y1 = [2 * v for v in CROP]
    return cv2.resize(P[y0:y1, x0:x1], (CW, CH), interpolation=cv2.INTER_CUBIC)
def up(name):
    """Codex raw (1672x941) -> crop space file via Real-ESRGAN 2x (once)."""
    o = T + name + '-x2.png'
    if not os.path.exists(o): L.up2(D + name + '.png', o)
    return o
def rowfill(X, hole):
    """fill `hole` (bool) row by row from the valid pixels left and right of it (keeps level lines: sill, floor)."""
    o = X.copy(); xs = np.arange(X.shape[1])
    for y in np.where(hole.any(1))[0]:
        v = ~hole[y]
        for c in range(3): o[y, :, c] = np.interp(xs, xs[v], X[y, v, c])
    return o
def to_plate(X, m, box):
    """crop-space picture + matte, cut to crop box -> (rgb, alpha, [x, y, w, h] in plate px). 2/3 scale, whole image."""
    x0, y0, x1, y1 = box; s = 2 / K; w, h = int(round((x1 - x0) * s)), int(round((y1 - y0) * s))
    rgb = cv2.resize(X[y0:y1, x0:x1], (w, h), interpolation=cv2.INTER_AREA)
    a = None if m is None else cv2.resize(m[y0:y1, x0:x1], (w, h), interpolation=cv2.INTER_AREA)
    return rgb, a, [int(round(2 * CROP[0] + x0 * s)), int(round(2 * CROP[1] + y0 * s)), w, h]
