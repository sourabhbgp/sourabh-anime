"""S1-29-B round 5, step 4: arm patches from image 1's bottom row. The model redrew the saree print under the arm, so a
difference mask took the whole body (r5c chk-masks). Here the patch = ONLY her picture-left arm (sleeve, upper arm,
forearm, bangles, hand), drawn as a polygon per cell from the 50 px grid (DR px), grown 6 and feathered 4, over body0
(the held base figure with the old hanging forearm painted out with c1's saree, as round 4 did for cell A).
So face, saree print and size stay the held base. Writes /tmp/s1lib/s29b/r5/patch-<cell>.npy + comp + chk.
Run after r5c.py: prod/lib/py prod/cuts/S1-29-B/r5d.py"""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from r1a import DR, T
from r5lib import R5, R4, leaf
O = (150, 380)
POLY = {'N5': [(92, 30), (158, 30), (163, 90), (240, 80), (300, 62), (352, 68), (354, 186), (250, 190), (150, 162), (94, 128), (84, 60)],
        'N4': [(90, 30), (158, 30), (152, 108), (230, 118), (300, 112), (378, 122), (382, 178), (300, 196), (200, 188), (120, 162), (94, 132), (84, 60)],
        'N6': [(64, 30), (140, 30), (142, 228), (168, 248), (178, 322), (152, 354), (98, 348), (78, 302), (63, 232), (58, 120)]}
# left of the new upper arm: the model's room, so the base's old upper arm (left of the new one) is covered
LEFT = {'N5': [(40, 20), (112, 20), (112, 172), (40, 172)], 'N4': [(40, 20), (112, 20), (112, 172), (40, 172)]}   # filled with OUR empty room
LEAF = {'N5': 'N5', 'N4': 'L6', 'N6': 'L7'}
F = np.load(R4 + 'base-full.npy'); Fd = F[DR[1]:DR[3], DR[0]:DR[2]]; B0 = L.load(R5 + 'body0.png')
E = L.load(T + 'empty-open.png')[DR[1]:DR[3], DR[0]:DR[2]]   # the empty open room, ours
old = np.abs(L.blur(B0, 2) - L.blur(Fd, 2)).max(2) > 6; old = ndi.binary_dilation(old, iterations=4)   # where body0 differs from base
chk = []
for k, poly in POLY.items():
    X = L.load(R5 + 'X-%s.png' % k); h, w = X.shape[:2]
    pm = np.zeros((h, w), np.uint8); cv2.fillPoly(pm, [np.int32([(x + O[0], y + O[1]) for x, y in poly])], 1)
    lm = np.zeros((h, w), np.uint8)
    if k in LEFT: cv2.fillPoly(lm, [np.int32([(x + O[0], y + O[1]) for x, y in LEFT[k]])], 1)
    lm = np.clip(ndi.gaussian_filter(lm.astype(np.float32), 4), 0, 1)   # room box
    lf = leaf(LEAF[k]); onleaf = lf[..., 3] > 128
    und0 = Fd * (1 - lf[..., 3:] / 255) + lf[..., :3] * lf[..., 3:] / 255
    warm = ndi.binary_dilation(np.abs(L.blur(X, 2) - L.blur(und0, 2)).max(2) > 40, iterations=2)   # on the leaf: only where the model differs strongly from OUR wood (fist, its ring, our ring under it)
    warm = ndi.binary_opening(warm, iterations=2)
    pm = (pm > 0) & ~(onleaf & ~warm)
    arm = np.clip(ndi.gaussian_filter((ndi.binary_dilation(pm, iterations=6) & ~(onleaf & ~ndi.binary_dilation(warm, iterations=3))).astype(np.float32), 3), 0, 1)
    ob = np.clip(ndi.gaussian_filter(old.astype(np.float32), 3), 0, 1)
    rgb = B0 * (1 - lm[..., None]) + E * lm[..., None]; rgb = rgb * (1 - arm[..., None]) + X * arm[..., None]; a = np.maximum(np.maximum(arm, ob), lm)
    np.save(R5 + 'patch-%s.npy' % k, np.dstack([rgb, a * 255]).astype(np.float32))
    und = Fd * (1 - lf[..., 3:] / 255) + lf[..., :3] * lf[..., 3:] / 255
    comp = und * (1 - a[..., None]) + rgb * a[..., None]; L.save(comp, R5 + 'comp-%s.png' % k)
    s = comp.copy(); e = (a > 0.05) & (a < 0.95); s[e] = s[e] * 0.5 + np.float32([0, 255, 0]) * 0.5; chk.append(s[300:960, 120:660])
L.save(np.hstack(chk), R5 + 'chk-arms.png'); print('ok')
