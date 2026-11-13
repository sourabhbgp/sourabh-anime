"""a1: base drawing -> registered on the plate (BG-VFACE), figure matte, layer file CHAR-base.png."""
from f7 import *
L.up2(D + 'VF-base.png', T + 'VF-base-x2.png')
P = L.load(A + 'BG-VFACE.png')
full, m, info = L.pose(T + 'VF-base-x2.png', base=P, plate=P, exclude=[[100, 60, 2180, 1882]], inbox=None, decon=False)
b = m > 0.5; g = ndi.binary_fill_holes(b) & ~b; lab, k = ndi.label(g)
if k:
    g = np.isin(lab, 1 + np.where(ndi.sum(g, lab, range(1, k + 1)) < 150)[0]); m = np.clip(np.maximum(m, g.astype(np.float32)), 0, 1)
full = L.paste(P, info['fg'], m)
print('after fill:', L.matte_report(m, None, info['fg'], P))
L.save(full, D + 'VF-base-reg.png'); L.save(info['fg'], T + 'fg.png'); np.save(T + 'm.npy', m)
box = L.save_rgba(info['fg'], m, L.bbox(m), A + 'CHAR-base.png'); print('box', box)
ys, xs = np.where(m > 0.5); print('figure x %d..%d y %d..%d' % (xs.min(), xs.max(), ys.min(), ys.max()))
c = full.copy(); c[m < 0.5] = c[m < 0.5] * 0.3 + np.array([255, 0, 255]) * 0.7
L.save(c[::4, ::4], T + 'matte-check.png')
X = L.load(T + 'VF-base-x2.png'); d = np.abs(X - P).mean(2); print('drawn bg vs plate outside matte: mean %.1f p95 %.1f' % (d[m < 0.02].mean(), np.percentile(d[m < 0.02], 95)))
