"""r3/r3mask: the ONE union mask (where any drawing differs from the base, filled, dilated, feathered) and the 8 drawings
pasted through it on the base. --shift applies a whole-drawing vertical shift per drawing (bob amplitude cut to 45%)."""
import sys, numpy as np, scipy.ndimage as ndi
from PIL import Image, ImageDraw
T = '/tmp/s1lib/s34r3/'; R = 'prod/cuts/S1-34/r3/'; N = [1, 2, 3, 4, 5, 6, 7, 8, 'look']
HEAD = {1: 44, 2: 54, 3: 20, 4: 21, 5: 46, 6: 51, 7: 23, 8: 25, 'look': 31}
def load(n):
    a = np.asarray(Image.open(T + 'reg-%s.png' % n if n != 1 else R + 'base.png').convert('RGBA'), np.float32); return a[..., :3], a[..., 3] / 255
D = {n: load(n) for n in N}; r1, a1 = D[1]
K = float(sys.argv[sys.argv.index('--k') + 1]) if '--k' in sys.argv else 1.0
mean = np.mean([HEAD[n] for n in range(1, 9)])
SH = {n: int(round((mean + K * (HEAD[n] - mean)) - HEAD[n])) for n in N}; SH['look'] = SH[1]
def shifted(n):
    r, a = D[n]; s = SH[n]; return np.roll(r, s, 0), np.roll(a, s, 0)
ch = np.zeros(a1.shape, bool)
for n in N:
    r, a = shifted(n); ch |= (np.abs(a - a1) > .3) | ((np.abs(r - r1).max(2) > 40) & (np.maximum(a, a1) > .5))
ch = ndi.binary_opening(ch, iterations=2); lab, k = ndi.label(ch); sz = ndi.sum(ch, lab, range(1, k + 1))
ch = np.isin(lab, 1 + np.where(sz > 400)[0])
m = ndi.binary_fill_holes(ndi.binary_dilation(ndi.binary_closing(ch, iterations=8), iterations=6))
M = np.clip(ndi.gaussian_filter(m.astype(np.float32), 3), 0, 1); np.save(T + 'umask.npy', M)
print('shifts', SH, 'mask px', int(m.sum()))
for n in N:
    r, a = shifted(n); R2 = r1 * (1 - M[..., None]) + r * M[..., None]; A2 = a1 * (1 - M) + a * M
    Image.fromarray(np.dstack([np.clip(R2, 0, 255), np.clip(A2, 0, 1) * 255]).astype(np.uint8), 'RGBA').save(T + 'cyc-%s.png' % n)
v = (np.dstack([r1 * a1[..., None] + 255 * (1 - a1[..., None])]) * 0.6 + np.array([255, 0, 0.]) * 0.4 * M[..., None] + 0.6 * 0 ).astype(np.uint8)
Image.fromarray(v).crop((300, 0, 1150, 941)).save(T + 'umask.jpg', quality=88)
