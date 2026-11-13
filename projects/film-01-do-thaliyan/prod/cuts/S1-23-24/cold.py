"""Fix round 1 (check-G3 items 3 and 4): the food on this cut's plate is COLD (ledger: full, cold; as S1-15, S1-22).
HAND-cold.png = one in-place edit of the cut's plate (plate-cut.png at 1x): dull dal with a skin, greyed rice, dry
paler rotis. It is registered on plate-cut and ONLY the food region is pasted (one fixed feathered mask): plate-cold.png.
The arm drawings are not touched, except that the roti-coloured pixels they carry inside the food region (the pinched
roti edge, the roti under the hand's shadow) get the same hot-to-cold tone change, measured on the top roti.
Then the new masters: prod/masters/HAND-N.png = plate-cold at 1x (old one kept in prod/masters/old-r4/)."""
import os, sys, json, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np
from PIL import Image
from scipy import ndimage as ndi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P = T.load('plate-cut.png'); H, W = P.shape[:2]; P1 = T.load('plate-cut-1x.png')
import cv2
E1 = T.load('HAND-cold.png', (1672, 941))
zone = np.ones(P1.shape[:2], bool); zone[560:941, 880:1672] = False; zone[:8] = zone[-8:] = False; zone[:, :8] = zone[:, -8:] = False
(s, dx, dy, e), _ = T.fit_sim(P1, E1, zone)
T.esr('HAND-cold.png', 'HAND-cold-x2.png', 2); E2 = T.load('HAND-cold-x2.png', (W, H))
E2 = cv2.warpAffine(E2, np.float32([[s, 0, (1 - s) * W / 2 + 2 * dx], [0, s, (1 - s) * H / 2 + 2 * dy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
z2 = np.asarray(Image.fromarray(zone).resize((W, H), Image.NEAREST)); E2 = T.tone(E2, P, z2.astype(np.float32), sig=60)
print('cold edit: scale %.4f shift %.2f,%.2f, rgb err outside the plate box %.2f' % (s, dx, dy, np.abs(E2 - P)[z2].mean()))
yy, xx = np.mgrid[0:H, 0:W]
d = T.blur(np.abs(E2 - P), 3).max(2)
food = (d > 14) & (xx > 1840) & (yy > 1180) & (yy < 1700)
food = ndi.binary_opening(food, iterations=2); food = ndi.binary_closing(food, iterations=20); food = ndi.binary_fill_holes(food)
lab, k = ndi.label(food); sz = ndi.sum(food, lab, range(1, k + 1)); food = np.isin(lab, 1 + np.where(sz > 20000)[0])
food = ndi.binary_dilation(food, iterations=6); M = np.clip(ndi.gaussian_filter(food.astype(np.float32), 4), 0, 1)
C = E2 * M[..., None] + P * (1 - M[..., None]); T.save(C, 'plate-cold.png')
v = C.copy(); edge = food & ~ndi.binary_erosion(food, iterations=3); v[edge] = (0, 255, 0)
T.save(np.vstack([P[1000:1800, 1500:], v[1000:1800, 1500:]])[::2, ::2], 'chk-cold.jpg', 90)
# hot -> cold tone of the top roti (medians on its flat part), applied to roti-coloured pixels of the arm layers in the food region
rb = (slice(1330, 1500), slice(2000, 2500))
def rot(a): r = a[rb].reshape(-1, 3); l = T.lum(r[None])[0]; return np.median(r[l > np.percentile(l, 40)], 0)
gain = rot(C) / rot(P); print('roti hot -> cold gain', np.round(gain, 3))
B = json.load(open('out/box.json')); bx, by = B['x'], B['y']
os.makedirs('out-cold', exist_ok=True)
for n in ['K2T', 'IBA', 'DIP', 'IBB', 'K3', 'IBC', 'IBD', 'K4']:
    a = np.asarray(Image.open('out/arm-%s.png' % n), np.float32).copy(); rgb = a[..., :3]
    # what in this layer is NOT the hand: cel areas are closed by ink lines, so label the layer's non-ink areas; the
    # ones joined to the arm (they reach the left part of the layer) are skin and sleeve, a small area ringed by skin
    # is a nail; every other area inside the food region is roti or plate carried by the cut-out, and gets the cold tone.
    # (Colour alone cannot tell lit roti from lit skin here.)
    al = a[..., 3] > 40; ink = T.lum(rgb) < 62
    lab, k = ndi.label(al & ~ink)
    skin_ids = np.unique(lab[:, :1500 - bx]); skin = np.isin(lab, skin_ids[skin_ids > 0])
    fm = M[by:by + a.shape[0], bx:bx + a.shape[1]]
    other = np.zeros_like(al)
    for i in np.unique(lab[(fm > 0.5) & ~skin]):
        if i == 0: continue
        c = lab == i; ring = ndi.binary_dilation(c, iterations=7) & ~c & ~ink & al
        if ring.sum() and skin[ring].mean() > 0.6 and c.sum() < 12000: continue          # a nail
        other |= c
    other = ndi.binary_dilation(other, iterations=3) & al & ~ndi.binary_erosion(skin, iterations=2)
    w = ndi.gaussian_filter((other & (fm > 0.3)).astype(np.float32), 1.5)[..., None]
    a[..., :3] = rgb * (1 + (gain - 1) * w)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA').save('out-cold/arm-%s.png' % n)
    shutil.copy('out/sh-%s.png' % n, 'out-cold/sh-%s.png' % n); print(n, 'roti px regraded', int((w[..., 0] > 0.5).sum()))
shutil.copy('out/box.json', 'out-cold/box.json')
