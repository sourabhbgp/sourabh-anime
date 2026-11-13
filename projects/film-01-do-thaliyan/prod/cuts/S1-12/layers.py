"""S1-12 DOG layers. One base drawing (K0): the body, hind legs and tail of every state are K0's; a state replaces it
only inside ONE fixed feathered FRONT region (head, neck, chest, front legs). Each composed drawing is cut from the
plate by difference (cel dog + its soft contact shadow) and graded to the night (the cel came back day-bright)."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np
from scipy import ndimage as ndi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P = T.load('plate.png'); H, W = P.shape[:2]
NAMES = ['K0', 'B1', 'B2', 'E1', 'S1', 'S2', 'S3']
BX0, BY0, BX1, BY1 = 1380, 780, 2420, 1540                 # the dog's box (2x px); nothing outside it is ever pasted
yy, xx = np.mgrid[0:H, 0:W]
FRONT = np.clip(ndi.gaussian_filter((xx < 1985).astype(np.float32), 10), 0, 1)
inbox = (xx >= BX0) & (xx < BX1) & (yy >= BY0) & (yy < BY1)
GRADE = np.array([0.50, 0.58, 0.74], np.float32)
K0 = T.load('reg/K0.png'); os.makedirs('out', exist_ok=True); prev = []
for n in NAMES:
    X = K0 if n == 'K0' else K0 * (1 - FRONT[..., None]) + T.load('reg/%s.png' % n) * FRONT[..., None]
    d = T.blur(np.abs(X - P), 1.5).max(2)
    hard = (d > 24) & inbox
    hard = ndi.binary_closing(hard, iterations=3); lab, k = ndi.label(hard); sz = ndi.sum(hard, lab, range(1, k + 1))
    hard = np.isin(lab, 1 + np.where(sz > 4000)[0]); hard = ndi.binary_fill_holes(hard); hard = ndi.binary_opening(hard, iterations=2)
    a_dog = np.clip(ndi.gaussian_filter(ndi.binary_dilation(hard, iterations=2).astype(np.float32), 1.3), 0, 1)
    near = ndi.binary_dilation(hard, iterations=40) & inbox
    soft = np.clip((ndi.gaussian_filter(d, 5) - 7) / 16, 0, 1) * near * 0.9
    soft = ndi.gaussian_filter(soft, 3)
    alpha = np.maximum(a_dog, soft)
    g = np.clip(ndi.gaussian_filter(hard.astype(np.float32), 1.0), 0, 1)[..., None]        # grade only the dog, not the ground shadow
    Xg = X * (1 - g) + X * GRADE * g
    T.save_rgba(Xg[BY0:BY1, BX0:BX1], alpha[BY0:BY1, BX0:BX1], 'out/dog-%s.png' % n)
    comp = Xg * alpha[..., None] + P * (1 - alpha[..., None]); prev.append(comp[BY0 - 60:BY1 + 20, BX0 - 60:BX1 + 60][::2, ::2])
    print(n, 'dog px', int(hard.sum()))
json.dump({'x': BX0, 'y': BY0, 'w': BX1 - BX0, 'h': BY1 - BY0}, open('out/box.json', 'w'))
T.save(np.vstack([np.hstack(prev[:4]), np.hstack(prev[4:] + [prev[0]])]), 'chk-states.jpg', 90)
