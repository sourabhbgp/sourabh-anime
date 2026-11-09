"""fit the colour path plate render -> FINAL5 decode. Model: 2nd order polynomial in B, G, R (10 terms per channel), least squares on
aligned frames of N5-02, N5-03b and N5-08. Saved to colour.json; reports psnr before and after on held-out frames."""
import sys, json; sys.path.insert(0, __import__('os').path.dirname(__file__))
from walklib import *
def feats(x):
    x = x.reshape(-1, 3).astype(np.float32) / 255; b, g, r = x.T
    return np.stack([np.ones_like(b), b, g, r, b * b, g * g, r * r, b * g, b * r, g * r, b * b * b, g * g * g, r * r * r], 1)
SETS = json.load(open(os.path.join(HERE, 'fits.json')))
X, Y = [], []
rng = np.random.default_rng(0)
for s in SETS['train']:
    F = read_frames(s['n'], 1)[0]; R = render(s['p'], *s['crop'])
    m = np.zeros(F.shape[:2], bool); m[40:-40, 40:-40] = True; idx = rng.choice(np.flatnonzero(m), 60000, replace=False)
    X.append(feats(R.reshape(-1, 3)[idx])); Y.append(F.reshape(-1, 3)[idx].astype(np.float32) / 255)
X, Y = np.concatenate(X), np.concatenate(Y)
C = np.linalg.lstsq(X, Y, rcond=None)[0]
json.dump(C.tolist(), open(os.path.join(HERE, 'colour.json'), 'w'))
for s in SETS['test']:
    F = read_frames(s['n'], 1)[0]; R = render(s['p'], *s['crop'])
    G = np.clip(feats(R) @ C * 255, 0, 255).reshape(R.shape)
    print(s['p'], s['n'], 'psnr raw', round(psnr(R, F), 2), 'graded', round(psnr(G, F), 2))
