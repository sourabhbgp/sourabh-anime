"""FACE-N character layer: the clean base (FN-base-clean.png) registered on the FACE-N master, cut from it by
difference (sharp lit cel against the soft dark plate; thin hair strands kept by a sharp pass), edge feathered.
Writes CHAR.png (RGBA, 3344x1882, in plate px) and plate.png. Only the character is ever pasted on the master."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np
from scipy import ndimage as ndi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = os.path.join(T.PROJ, 'prod/masters/FACE-N.png'); T.plate2x(M, 'plate.png')
P = T.load('plate.png'); H, W = P.shape[:2]
# no registration: the patches are fitted to FN-base-x2 as it is, so the base keeps its own pixels (the plate is soft,
# a sub-pixel offset between the edit's background and the master cannot show)
B = T.load('FN-base-x2.png', (W, H))
def dm(a, b, s): return np.abs(T.blur(a, s) - T.blur(b, s)).max(2)
d = dm(B, P, 2.0); sharp = np.abs(B - T.blur(B, 3)).max(2)
c = (d > 26) | (sharp > 16)
c = ndi.binary_closing(c, iterations=3); lab, k = ndi.label(c); sz = ndi.sum(c, lab, range(1, k + 1)); c = np.isin(lab, 1 + np.where(sz > 3000)[0])
body = ndi.binary_fill_holes(ndi.binary_closing(c, iterations=14))
body = ndi.binary_opening(body, iterations=2) | c
al = np.clip(ndi.gaussian_filter(ndi.binary_dilation(body, iterations=5).astype(np.float32), 3.0), 0, 1)
T.save_rgba(B, al, 'CHAR.png')
mg = np.zeros_like(B); mg[..., 0] = 255; mg[..., 2] = 255
T.save((B * al[..., None] + mg * (1 - al[..., None]))[::3, ::3], 'chk/char-on-magenta.jpg', 88)
comp = B * al[..., None] + P * (1 - al[..., None])
T.save(np.hstack([comp, B])[::4, ::4], 'chk/char-on-plate.jpg', 88)
print('char frac %.3f; bg diff edit vs master outside char: mean %.2f max(blur) %.1f' % (body.mean(), d[~ndi.binary_dilation(body, iterations=30)].mean(), d[~ndi.binary_dilation(body, iterations=30)].max()))
