"""S1-28 round 1, step d: repaint the sky left of the pivot bracket in plate-nohandle.png: the grey wedge (stub of the
old handle) on the collar's top-left, the smudge the checker saw. Every non-sky pixel in a small box outside the
hinge collar circle, filled by normalized convolution from the clean sky beside it, feathered 1.5 px.
(A big rectangle fill was tried first: it showed as a flat lighter patch at 3x contrast.) Input: the round 0 file kept at /tmp/s1lib/r28/plate-nohandle-r0.png."""
import sys, numpy as np, cv2; sys.path.insert(0, 'prod/lib'); import s1lib as L
from scipy import ndimage as ndi
E = L.load('/tmp/s1lib/r28/plate-nohandle-r0.png'); H, W = E.shape[:2]
R, G, B = E[..., 0], E[..., 1], E[..., 2]; lu = L.lum(E)
yy, xx = np.mgrid[0:H, 0:W]; collar = np.hypot(xx - 2807, yy - 902) <= 27      # the hinge collar (circle, measured at 4x)
m = np.zeros((H, W), bool); m[845:900, 2760:2808] = True; m &= ~collar          # everything else in the box: stub + its outline
m &= ~((B - R > 28) & (lu > 90)); m = ndi.binary_dilation(m, iterations=2) & ~collar
print('stub px', int(m.sum()))
w = np.zeros((H, W), np.float32); w[560:1000, 2380:2880] = 1
w[ndi.binary_dilation(m, iterations=3)] = 0; w[~((B - R > 28) & (lu > 90))] = 0                       # not the hole, not the bracket / pump
w[(np.hypot(*np.mgrid[0:H, 0:W][::-1] - np.array([2790, 590])[:, None, None]) < 40)] = 0   # not the bulb itself
F = L.blur(E * w[..., None], 8) / (L.blur(w, 8)[..., None] + 1e-6)
bx = np.zeros((H, W), bool); bx[830:900, 2745:2808] = True; bx[900:922, 2745:2778] = True                      # second pass: faint stub edges that pass as sky
m2 = bx & ~collar & (np.abs(E - F).sum(2) > 10); m = m | ndi.binary_dilation(m2, iterations=2) & ~collar; print('pass 2 px', int(m2.sum()))
w[ndi.binary_dilation(m, iterations=3)] = 0; F = L.blur(E * w[..., None], 8) / (L.blur(w, 8)[..., None] + 1e-6)
a = ndi.gaussian_filter(m.astype(np.float32), 1.5); a = np.maximum(a, m * 1.0)[..., None]
E2 = E * (1 - a) + F * a; L.save(E2, 'prod/cuts/S1-28/assets/plate-nohandle.png')
ring = ndi.binary_dilation(m, iterations=10) & ~ndi.binary_dilation(m, iterations=2) & (w > 0)
print('edge step (mean abs, ring): %.2f' % np.abs(E2 - E)[ring].mean())
c = E2[650:1000, 2500:2900]; c = (c - c.mean((0, 1))) * 3 + c.mean((0, 1)); L.save(np.clip(c, 0, 255), '/tmp/s1lib/r28/smudge2.png')
L.save(cv2.resize(E2[820:960, 2700:2880], None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST), '/tmp/s1lib/r28/collar.png')
