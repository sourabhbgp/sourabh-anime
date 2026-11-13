"""a1: base drawing -> registered on the plate (BG-LOW), figure matte, layer file CHAR-base.png."""
from f4 import *
L.up2(D + 'LOW-base.png', T + 'LOW-base-x2.png')
P = L.load(A + 'BG-LOW.png')
full, m, info = L.pose(T + 'LOW-base-x2.png', base=P, plate=P, exclude=[[1380, 40, 3344, 1882]], inbox=None, decon=False)  # drawn room = plate room: un-mixing the soft strand edges made grey smoke
# pinholes: rembg left 1-3 px gaps between hair strands that are drawn hair, not room: fill holes under 150 px
b = m > 0.5; g = ndi.binary_fill_holes(b) & ~b; lab, k = ndi.label(g)
g = np.isin(lab, 1 + np.where(ndi.sum(g, lab, range(1, k + 1)) < 150)[0])
m = np.maximum(m, ndi.gaussian_filter(g.astype(np.float32), 0.6) * g + g)
m = np.clip(m, 0, 1); full = L.paste(P, info['fg'], m)
r = L.matte_report(m, None, info['fg'], P); print('after fill:', r)
L.save(full, D + 'LOW-base-reg.png'); L.save(info['fg'], T + 'fg.png')
np.save(T + 'm.npy', m)
box = L.save_rgba(info['fg'], m, L.bbox(m), A + 'CHAR-base.png'); print('box', box)
ys, xs = np.where(m > 0.5); print('figure x %d..%d (%.0f..%.0f%%) y %d..%d' % (xs.min(), xs.max(), 100*xs.min()/3344, 100*xs.max()/3344, ys.min(), ys.max()))
c = full.copy(); c[m < 0.5] = c[m < 0.5] * 0.3 + np.array([255, 0, 255]) * 0.7
L.save(c[::2, ::2], T + 'matte-check.png')
