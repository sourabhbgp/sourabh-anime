"""S1-29-B round 4, step 4: arm patches. For each cell: mask = where the cell differs strongly from its pre-fill (a big
colour change: the new arm and hand, the old hanging arm gone), cleaned, grown, feathered. In A (image 2) the old hanging hand
was left in: that area takes its pixels from c1, where it is already saree.
Writes /tmp/s1lib/s29b/r4/patch-<cell>.npy (RGBA, DR region) and a check picture. Run: prod/lib/py prod/cuts/S1-29-B/r4d.py"""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np
from scipy import ndimage as ndi
from r1a import DR, T
R4 = T + 'r4/'; ST = {'A': 'L3', 'c1': 'L4', 'c2': 'L5', 'c3': 'L6'}   # cell C (L6, still gripping) dropped: the model kept the old hanging arm too, no clean source for it
def strong(X, pre, thr=38):
    d = np.abs(L.blur(X, 4) - L.blur(pre, 4)).max(2) > thr
    d[:, :63] = d[:, 642:] = False; d[:18] = d[1003:] = False
    d = ndi.binary_opening(ndi.binary_fill_holes(ndi.binary_closing(d, iterations=8)), iterations=3)
    lab, n = ndi.label(d); sz = ndi.sum(d, lab, range(1, n + 1)); return np.isin(lab, 1 + np.where(sz > 1500)[0])
X = {k: L.load(R4 + 'X-%s.png' % k) for k in ST}; PRE = {k: L.load(R4 + 'pre-%s.png' % ST[k]) for k in ST}
M = {k: strong(X[k], PRE[k]) for k in ST}
# the old hanging forearm and hand of the base = what c1 removed below the ring (c1 drew saree there)
OLD = M['c1'].copy(); OLD[:560] = False; OLD[:, 290:] = False
for k, src in (('A', 'c1'),):
    o = ndi.binary_dilation(OLD, iterations=10); f = np.clip(ndi.gaussian_filter(o.astype(np.float32), 3), 0, 1)[..., None]
    X[k] = X[k] * (1 - f) + X[src] * f; M[k] = strong(X[k], PRE[k])
    print(k, 'old hand area from', src, int(OLD.sum()), 'px')
chk = []
for k in ('A', 'c1', 'c2', 'c3'):
    m = np.clip(ndi.gaussian_filter(ndi.binary_dilation(M[k], iterations=12).astype(np.float32), 5), 0, 1)
    np.save(R4 + 'patch-%s.npy' % k, np.dstack([X[k], m * 255]).astype(np.float32))
    comp = PRE[k] * (1 - m[..., None]) + X[k] * m[..., None]; L.save(comp, R4 + 'comp-%s.png' % k)
    show = comp.copy(); edge = (m > 0.05) & (m < 0.95); show[edge] = [0, 255, 0]; chk.append(show)
    ys, xs = np.where(M[k]); print(k, 'mask x %d..%d y %d..%d, %d px' % (xs.min(), xs.max(), ys.min(), ys.max(), M[k].sum()))
L.save(np.hstack(chk), R4 + 'chk-masks.png')
