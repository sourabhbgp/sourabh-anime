"""measure FINAL5's own camera on N5-03 (2686..2736) and N5-08 (2884..2921) by ECC per frame, and the 03b -> 03a crossfade weight.
Writes paths.json: {shot: [[frame, x, y, w, cc], ...]}, 'alpha03': [[frame, a], ...]"""
import sys, json; sys.path.insert(0, __import__('os').path.dirname(__file__))
from walklib import *
U = 2.0
C = np.array(json.load(open(os.path.join(HERE, 'colour.json'))), np.float64)
def G(R):
    x = R.reshape(-1, 3).astype(np.float64) / 255; b, g, r = x.T
    X = np.stack([np.ones_like(b), b, g, r, b * b, g * g, r * r, b * g, b * r, g * r, b ** 3, g ** 3, r ** 3], 1)
    return np.clip(X @ C * 255, 0, 255).reshape(R.shape)
def fit(p, F, x, y, w):
    g1 = cv2.cvtColor(F, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g2 = cv2.cvtColor(plate(p).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    k = U * w / 1080; M = np.float32([[k, 0, U * x], [0, k, U * y]])
    try:
        cc, M = cv2.findTransformECC(g1, g2, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-6), None, 5)
    except cv2.error: return None
    k = (M[0, 0] + M[1, 1]) / 2
    return (M[0, 2] - 0.5 * k + 0.5) / U, (M[1, 2] - 0.5 * k + 0.5) / U, k * 1080 / U, float(cc)
out = {'N5-03': [], 'N5-08': [], 'alpha03': []}
fr = read_frames(2686, 51); g = (23.0, 0.0, 864.0)
for i, F in enumerate(fr):
    n = 2686 + i; p = 'N5-03b' if n < 2705 else 'N5-03a'
    r = fit(p, F, *g)
    if r: out['N5-03'].append([n, *map(lambda v: round(float(v), 3), r)]); g = (r[0] + (r[0] - g[0]) * 0.8, r[1], r[2])
    if 2696 <= n <= 2714 and r:
        Rb, Ra = render('N5-03b', *r[:3]), render('N5-03a', *r[:3])
        Gb, Ga = G(Rb), G(Ra); d = (Ga - Gb).ravel(); e = (F.astype(np.float64) - Gb).ravel()
        out['alpha03'].append([n, round(float(np.clip(d @ e / (d @ d), 0, 1)), 3)])
fr = read_frames(2884, 38); g = (106.0, 35.0, 829.0)
for i, F in enumerate(fr):
    n = 2884 + i; r = fit('N5-08', F, *g)
    if r: out['N5-08'].append([n, *map(lambda v: round(float(v), 3), r)]); g = r[:3]
json.dump(out, open(os.path.join(HERE, 'paths.json'), 'w'))
for k in out:
    for row in out[k][::3]: print(k, row)
