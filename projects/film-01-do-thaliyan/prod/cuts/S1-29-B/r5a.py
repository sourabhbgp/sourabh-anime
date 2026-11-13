"""S1-29-B round 5 (smooth), step 1: new leaf states by warp, pre-fills, the 3x2 in-between sheet and the key strip.
Drawings on twos f14 to f30 (share of the opening): N1 12, N2 22, N3 32, A 41 (L3), c1 51 (L4), N5 62, c2 72 (L5),
N4 86 (L6, let go), N6 93 (L7, arm on its way down), open f31 (base, arms down).
New leaf states are our leaf drawings stretched row by row between the free edge and the hinge (hinge fixed).
Pre-fill = her base figure with the old hanging picture-left forearm painted out (c1 saree) + the leaf state; N6 also
carries c3's lowered arm (its nearest key). Cells = CR region of DR (616x924) at 416x624 (0.675 plate, 1.35x master).
Run: prod/lib/py prod/cuts/S1-29-B/r5a.py"""
import sys, os, json; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
from r1a import DR, T, D, A
R4 = T + 'r4/'; R5 = T + 'r5/'; os.makedirs(R5, exist_ok=True)
CR = [40, 6, 656, 930]; CW, CH = 416, 624; OFF = [(0, 3), (419, 3), (838, 3), (0, 627), (419, 627), (838, 627)]
SHUT, HINGE = 67.0, 625.0
def leaf(s): return np.asarray(Image.open(A + 'leaf-%s.png' % s), np.float32)
def edges(lf):
    a = lf[..., 3] > 128; e = np.full(a.shape[0], np.nan); hg = np.full(a.shape[0], np.nan)
    for y in range(a.shape[0]):
        xs = np.where(a[y])[0]
        if len(xs): e[y], hg[y] = xs.min(), xs.max()
    return e, hg
def warp(src, frac):
    """src leaf stretched per row so its free edge sits at SHUT + frac*(HINGE-SHUT) (row offsets of src kept)."""
    lf = leaf(src); e, hg = edges(lf); out = np.zeros_like(lf); new_e = SHUT + frac * (HINGE - SHUT); me = np.nanmedian(e)
    for y in range(lf.shape[0]):
        if np.isnan(e[y]): continue
        e2 = new_e + (e[y] - me); h = hg[y] + 1
        xs = np.arange(lf.shape[1], dtype=np.float32); sx = e[y] + (xs - e2) * (h - e[y]) / (h - e2)
        ok = (xs >= np.floor(e2) - 1) & (xs <= h)
        for c in range(4): out[y, ok, c] = np.interp(sx[ok], np.arange(lf.shape[1]), lf[y, :, c])
        out[y, ~ok, 3] = 0
    return out
NEW = {'N1': ('L2', 0.12), 'N3': ('L3', 0.32), 'N5': ('L5', 0.62), 'L7': ('L6', 0.93)}
for k, (s, f) in NEW.items():
    o = warp(s, f); Image.fromarray(np.clip(o, 0, 255).astype(np.uint8), 'RGBA').save(A + 'leaf-%s.png' % k)
    print(k, 'from', s, 'edge', SHUT + f * (HINGE - SHUT))
for i in range(1, 7): print('L%d' % i, 'median edge %.0f share %.2f' % (np.nanmedian(edges(leaf('L%d' % i))[0]), (np.nanmedian(edges(leaf('L%d' % i))[0]) - SHUT) / (HINGE - SHUT)))
# body0: the base figure with the old hanging forearm and hand replaced by c1's saree (as r4d did for cell A)
F = np.load(R4 + 'base-full.npy'); Fd = F[DR[1]:DR[3], DR[0]:DR[2]].copy()
Xc1 = L.load(R4 + 'X-c1.png'); preL4 = L.load(R4 + 'pre-L4.png')
d = np.abs(L.blur(Xc1, 4) - L.blur(preL4, 4)).max(2) > 38; d[:, :63] = d[:, 642:] = False; d[:18] = d[1003:] = False
d = ndi.binary_opening(ndi.binary_fill_holes(ndi.binary_closing(d, iterations=8)), iterations=3)
OLD = d.copy(); OLD[:560] = False; OLD[:, 290:] = False
f = np.clip(ndi.gaussian_filter(ndi.binary_dilation(OLD, iterations=10).astype(np.float32), 3), 0, 1)[..., None]
B0 = Fd * (1 - f) + Xc1 * f; L.save(B0, R5 + 'body0.png')
def over(dst, rgba):
    a = rgba[..., 3:] / 255.0; return dst * (1 - a) + rgba[..., :3] * a
p3 = np.load(R4 + 'patch-c3.npy')
CELLS = [('N1', 'N1', None), ('N2', 'L2', None), ('N3', 'N3', None), ('N5', 'N5', None), ('N4', 'L6', None), ('N6', 'L7', p3)]
S = Image.new('RGB', (1254, 1254), 'white'); meta = {}
for (k, st, arm), o in zip(CELLS, OFF):
    X = over(B0, leaf(st))
    if arm is not None: X = over(X, arm)
    L.save(X, R5 + 'pre-%s.png' % k); under = over(Fd, leaf(st)); L.save(under, R5 + 'under-%s.png' % k)
    c = Image.fromarray(np.clip(X[CR[1]:CR[3], CR[0]:CR[2]], 0, 255).astype(np.uint8)).resize((CW, CH), Image.LANCZOS); S.paste(c, o)
    meta[k] = {'leaf': st, 'off': o}
S.save(D + 'sheetR5-template.png'); json.dump({'CR': CR, 'CW': CW, 'CH': CH, 'cells': meta}, open(R5 + 'meta.json', 'w'))
# key strip: A, c1, c2, c3 as built in round 4 (comp files), same crop
ks = [Image.fromarray(np.clip(L.load(R4 + 'comp-%s.png' % k)[CR[1]:CR[3], CR[0]:CR[2]], 0, 255).astype(np.uint8)).resize((CW, CH), Image.LANCZOS) for k in ('A', 'c1', 'c2', 'c3')]
K = Image.new('RGB', (4 * CW + 3 * 4, CH), 'white')
for i, c in enumerate(ks): K.paste(c, (i * (CW + 4), 0))
K.save(D + 'refR5-keys.png'); print('done')
