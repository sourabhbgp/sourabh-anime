"""measure the 8 leg drawings (legsA/B-raw cells): feet (toe, heel, sole y), top width, alpha at the cell top."""
import numpy as np, json
from PIL import Image
from scipy import ndimage as ndi
CELLS = [(0, 0), (772, 0), (0, 516), (772, 516)]; CW, CH = 764, 508
def cells(p):
    a = np.asarray(Image.open(p).convert('RGBA'), np.float32); return [a[y:y + CH, x:x + CW] for x, y in CELLS]
def feet(c):
    al = c[..., 3] > 128; R, G, B = c[..., 0], c[..., 1], c[..., 2]
    dark = al & (c[..., :3].max(2) < 110)                 # chappal soles / straps
    lab, k = ndi.label(ndi.binary_closing(dark, iterations=3)); out = []
    for i in range(1, k + 1):
        ys, xs = np.where(lab == i)
        if len(xs) < 800 or ys.mean() < 250: continue
        yl = ys.max(); bot = xs[ys >= yl - 5]
        out.append(dict(toe=int(xs.min()), heel=int(xs.max()), sole_y=int(yl), bot=(int(bot.min()), int(bot.max())), n=len(xs)))
    return sorted(out, key=lambda d: d['toe'])
if __name__ == '__main__':
    M = {}
    for s in 'AB':
        for k, c in enumerate(cells('prod/cuts/S1-35/legs%s-raw.png' % s)):
            al = c[..., 3] > 128; top = np.where(al[2])[0]; ys = np.where(al.any(1))[0]
            f = feet(c); M['%s%d' % (s, k + 1)] = dict(feet=f, top=(int(top.min()), int(top.max())) if len(top) else None, ybot=int(ys.max()))
            print(s, k + 1, 'top', M['%s%d' % (s, k + 1)]['top'], 'ybot', ys.max(), f)
    json.dump(M, open('prod/cuts/S1-35/meas.json', 'w'), indent=1)
