"""S1-27 rooster layers: key body everywhere, neck/head/tail from the sheet cells only where they differ (feathered region),
rembg matte cut at the toes, scaled 0.87 about the feet to the card's size, saved as one-box RGBA states."""
import sys, numpy as np; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-27'); import s1lib as L
from b2 import cells
from PIL import Image
from scipy import ndimage as ndi
import cv2
d = 'prod/cuts/S1-27/'; W = '/tmp/s1lib/b3/'; A = d + 'assets/'
K = L.load(d + 'rooster-key-raw.png')                       # crop space 1536x1024 = master (735,190)-(1185,490)
x0, y0, x1, y1 = 385, 120, 1165, 900
names = ['crow', 'crowT', 'rest', 'up1', 'up2', 'down1']
CR = [735, 190, 1185, 490]; P = L.load(A + 'plate.png'); k = 2.0
# key matte once (crop space): rembg inside the rooster box, largest part, cut below the toes
sys.path.insert(0, 'prod/lib')
def rmatte(X):
    m = L.matte_rembg(X)
    box = np.zeros(m.shape, bool); box[100:905, 380:1170] = True; m = m * box
    lab, n = ndi.label(m > 0.5); 
    if n > 1:
        big = np.argmax(ndi.sum(np.ones_like(m), lab, range(1, n + 1))) + 1; keep = ndi.binary_dilation(lab == big, iterations=6); m = m * keep
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]].astype(np.float32)
    ramp = np.clip((898 - yy) / 30, 0, 1); side = np.clip(np.minimum(xx - 585, 845 - xx) / 20, 0, 1)
    low = yy > 855; m = np.where(low, m * ramp * side, m)          # toes sink into the plate's straw: no key straw cap
    return ndi.gaussian_filter(m, 0.8)
states = {}
for n, c in zip(names, cells(d + 'neck-sheet-raw.png', 3, 2, 508, 6)):
    C = K.copy(); C[y0:y1, x0:x1] = np.asarray(c.resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32)
    # where does the cell differ from the key (neck, head, tail only)? feathered region R
    D = ndi.gaussian_filter(np.abs(C - K).sum(2), 3) > 60
    zone = np.zeros(D.shape, bool); zone[100:560, 380:800] = True; zone[300:860, 780:1170] = True   # neck+head, tail
    D = ndi.binary_closing(D & zone, iterations=8); D = ndi.binary_dilation(D, iterations=14) & zone
    R = ndi.gaussian_filter(D.astype(np.float32), 6) if n != 'crow' else np.zeros(D.shape, np.float32)
    S = K * (1 - R[..., None]) + C * R[..., None]
    states[n] = (S, R)
    L.save(S, W + '27-state-%s.png' % n)
# mattes, union box, scale about the feet, to plate px
SC = 0.87; ms = {n: rmatte(S) for n, (S, R) in states.items()}
ys, xs = np.where(ms['rest'] > 0.5); feet = (float(np.median(xs[ys > ys.max() - 15])), float(ys.max()))
print('feet crop px', feet)
s = (P.shape[1] / 1672) * (CR[2] - CR[0]) / K.shape[1]     # crop px -> plate px
fx, fy = CR[0] * k + feet[0] * s, CR[1] * k + feet[1] * s
M = np.float32([[s * SC, 0, fx - SC * s * feet[0]], [0, s * SC, fy - SC * s * feet[1]]])  # crop -> plate, scaled about the feet
layers = {}
for n, (S, R) in states.items():
    Xp = cv2.warpAffine(S, M, (P.shape[1], P.shape[0]), flags=cv2.INTER_AREA if SC * s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    mp = np.clip(cv2.warpAffine(ms[n], M, (P.shape[1], P.shape[0]), flags=cv2.INTER_LINEAR), 0, 1)
    Xp = L.tone(Xp, P, [[1600, 300, 2300, 1000]]) if False else Xp
    fg, mp = L.decontaminate(Xp, mp)
    layers[n] = (fg, mp)
U = np.maximum.reduce([m for f, m in layers.values()]); box = L.bbox(U)
for n, (fg, mp) in layers.items():
    b = L.save_rgba(fg, mp, box, A + 'rooster-%s.png' % n); np.save(W + '27-m-%s.npy' % n, mp)
    rep = L.matte_report(mp)
    print(n, 'box', b, 'matte', 'ok' if rep['ok'] else 'FAIL', {k2: rep[k2] for k2 in ('area', 'holes', 'straight', 'clipped')})
ys, xs = np.where(layers['crow'][1] > 0.5); print('crow master px x %d-%d y %d-%d' % (xs.min() / 2, xs.max() / 2, ys.min() / 2, ys.max() / 2))
ys, xs = np.where(layers['rest'][1] > 0.5); print('rest master px x %d-%d y %d-%d' % (xs.min() / 2, xs.max() / 2, ys.min() / 2, ys.max() / 2))
