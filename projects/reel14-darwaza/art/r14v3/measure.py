"""Shoe length along its sole line: mask of the shoe (white sneaker or black school shoe), laces removed by an opening,
axis = straight line fitted to the mask's bottom contour (the sole), length = mask extent along that axis.
usage: measure.py img kind(white|dark) x0,y0,x1,y1 [debug_out]"""
import sys, numpy as np, cv2, scipy.ndimage as nd
p, kind, box = sys.argv[1], sys.argv[2], list(map(int, sys.argv[3].split(',')))
I = cv2.imread(p).astype(int); b, g, r = I[..., 0], I[..., 1], I[..., 2]
if kind == 'white': m = ((b > 150) & (r - b < 70)) | ((b > 90) & (r - b < 40) & (g - b < 30))
else: m = (r < 95) & (g < 80)
x0, y0, x1, y1 = box; bm = np.zeros_like(m); bm[y0:y1, x0:x1] = True; m &= bm
m = nd.binary_closing(m, iterations=12); m = nd.binary_fill_holes(m); m = nd.binary_opening(m, iterations=9)
lab, n = nd.label(m); sizes = nd.sum(m, lab, range(1, n + 1)); m = lab == 1 + int(np.argmax(sizes))
ys, xs = np.nonzero(m)
cols = np.arange(xs.min(), xs.max() + 1); bot = np.array([ys[xs == x].max() for x in cols])
k = slice(int(len(cols) * .15), int(len(cols) * .85)); a, c0 = np.polyfit(cols[k], bot[k], 1)
ax = np.array([1, a]) / np.hypot(1, a); t = np.stack([xs, ys], 1) @ ax
L = t.max() - t.min()
e1 = np.array([xs[t.argmin()], ys[t.argmin()]]); e2 = np.array([xs[t.argmax()], ys[t.argmax()]])
print(f'{p}: length {L:.0f} px  ends {e1.tolist()} {e2.tolist()}  sole slope {np.degrees(np.arctan(a)):.1f} deg  contact y {bot.max()}')
if len(sys.argv) > 4:
    o = cv2.imread(p); o[m] = (o[m] * 0.6 + np.array([0, 0, 255]) * 0.4).astype(np.uint8)
    cv2.line(o, tuple(map(int, e1)), tuple(map(int, e1 + ax * L)), (0, 255, 0), 3); cv2.imwrite(sys.argv[4], o)
