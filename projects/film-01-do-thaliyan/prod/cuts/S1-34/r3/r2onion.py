"""r3/r2onion: onion-skin check by code. Head top, shoulder line, hip (kurta hem) per drawing; bicycle change outside
the man; an overlay of all 8 drawings (upper body) and pairs in order."""
import numpy as np, scipy.ndimage as ndi
from PIL import Image, ImageDraw
T = '/tmp/s1lib/s34r3/'; N = [1, 2, 3, 4, 5, 6, 7, 8, 'look']
def load(n):
    a = np.asarray(Image.open(T + 'reg-%s.png' % n if n != 1 else 'prod/cuts/S1-34/r3/base.png').convert('RGBA'), np.float32); return a[..., :3], a[..., 3] / 255
D = {n: load(n) for n in N}; r1, a1 = D[1]
for n in N:
    r, a = D[n]; col = a[:, 600:800] > 0.5; ys = np.where(col.any(1))[0]
    lum = r.mean(2); hair = (a > .5) & (lum < 80); hy = np.where(hair[:, 600:800].any(1))[0]
    # hand on the grip: dark-skin centroid in the grip box
    g = a[380:470, 560:720] > .5; R, G, B = [r[380:470, 560:720, i] for i in range(3)]; sk = g & (R > 120) & (R - B > 40)
    cy, cx = ndi.center_of_mass(sk) if sk.sum() else (0, 0)
    out = np.ones(a.shape, bool); out[:, 560:930] = False
    bd = np.abs(r - r1).mean(2)[out & ((a > .5) | (a1 > .5))].mean()
    print('D%-4s head top y %d  hair top %d  hand at (%.0f, %.0f)  bicycle diff outside man %.1f' % (n, ys[0], hy[0], cx + 560, cy + 380, bd))
acc = np.zeros(r1.shape); w = 0
for n in N[:8]:
    r, a = D[n]; acc += (r * a[..., None] + 255 * (1 - a[..., None])); w += 1
Image.fromarray((acc / w).astype(np.uint8)).crop((300, 0, 1150, 941)).save(T + 'onion.jpg', quality=90)
