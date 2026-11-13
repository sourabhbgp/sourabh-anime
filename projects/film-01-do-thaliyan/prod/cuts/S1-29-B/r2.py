"""S1-29-B round 2 (code only, no image): R1 leaf wood drawn down to the sill, R2 the leading foot planted.
R1: each leaf state's lower 260 px of wood is stretched straight down (planks are vertical) to a flat bottom on the sill,
    below her toes (D y 1008), so the wood itself hides her feet. No floor gap under the leaf any more.
R2: the leading foot of sA is cut out below the hem and put back, in sA and sB, behind the hem, with its toes exactly
    where the picture-left foot of the base stands at f64 (base scaled 1.03, 17 px down). One foot drawing, one place.
Run: prod/lib/py prod/cuts/S1-29-B/r2.py   (reads /tmp/s1lib/s29b/r1, writes /tmp/s1lib/s29b/r2)"""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from r1a import *
R = T + 'r1/'; R2 = T + 'r2/'; W_, H_ = FR[2] - FR[0], FR[3] - FR[1]
# ---------------- R1: leaf
DW, DH = DR[2] - DR[0], DR[3] - DR[1]; ED = L.load(T + 'empty-open.png')[DR[1]:DR[3], DR[0]:DR[2]]
ox0, ox1, oy0, oy1 = DOOR[0] - DR[0] + 6, DOOR[0] + DOOR[2] - DR[0] - 20, DOOR[1] - DR[1], DOOR[1] + DOOR[3] - DR[1] - 19
SILL = oy1 + 19; YB = {1: 1010, 2: 1010, 3: 1010, 4: 1010, 5: 1010, 6: 1010}; SPAN = 260; out = []
for i in range(1, 7):
    c = L.load(R + 'D%d.png' % i); d = np.abs(L.blur(c, 1.2) - L.blur(ED, 1.2)).max(2)
    k = d > 20; z = np.zeros_like(k); z[oy0:oy1, ox0:ox1 + 20] = True; k &= z
    k = ndi.binary_fill_holes(ndi.binary_closing(k, iterations=4)); k = ndi.binary_opening(k, iterations=2)
    lab, n = ndi.label(k); k = lab == 1 + int(np.argmax(ndi.sum(k, lab, range(1, n + 1))))
    col = k[150:900].mean(0); xe = int(np.where(col > 0.6)[0].min())
    old = np.load(R + 'leaf-L%d.npy' % i); a = old[..., 3] / 255; c2 = c.copy()
    cols = [x for x in range(xe, ox1 + 20) if k[:, x].sum() > 300]
    low = np.array([np.where(k[:, x])[0].max() for x in cols], np.float32); low = ndi.median_filter(low, 9, mode='nearest') - 3   # 3 px inside the wood
    for x, yb in zip(cols, low):
        ya = yb - SPAN; yy = np.arange(int(ya), YB[i]); src = ya + (yy - ya) * (yb - ya) / (YB[i] - ya)
        y0 = np.floor(src).astype(int); u = (src - y0)[:, None]; c2[yy, x] = c[y0, x] * (1 - u) + c[np.minimum(y0 + 1, DH - 1), x] * u
        a[int(ya):YB[i], x] = 1
    a[YB[i]:SILL, xe:ox1 + 20] = 0                       # below the wood: the open set's own sill, her toes cannot be there (wood ends below them)
    e = np.clip(ndi.gaussian_filter(a, 0.9), 0, 1); a[YB[i] - 3:YB[i] + 3] = e[YB[i] - 3:YB[i] + 3]; a[:, ox1 + 20:] = 0; a[SILL:] = 0
    print('L%d free edge x %d, wood bottom was y %d (free end) .. %d (hinge end), now flat y %d; stretch %.2f .. %.2f' % (i, xe, low[0], low[-1], YB[i], (YB[i] - low[0] + SPAN) / SPAN, (YB[i] - low[-1] + SPAN) / SPAN))
    np.save(R2 + 'leaf-L%d.npy' % i, np.dstack([c2, a * 255]).astype(np.float32))
    b = np.load(R + 'pose-base.npy'); fb = ED.copy(); fig = np.zeros((DH, DW), np.float32); dxF, dyF = FR[0] - DR[0], FR[1] - DR[1]
    fb[0:DH, dxF:dxF + W_] = b[-dyF:-dyF + DH, :, :3]; fig[0:DH, dxF:dxF + W_] = b[-dyF:-dyF + DH, :, 3] / 255
    out.append(L.paste(L.paste(ED, fb, fig), c2, a)[560:1040])
L.save(np.hstack(out), R2 + 'chk-leaf.png')
# ---------------- R2: foot
P = {n: np.load(R + 'pose-%s.npy' % n) for n in ('base', 'sA', 'sB', 't1', 't2')}
m = P['base'][..., 3] / 255; ys, xs = np.where(m > 0.5); toes = int(np.percentile(ys, 99.7)); O = np.float32([xs[ys > toes - 40].mean(), toes])   # the layer origin of build
def lead(p):
    """the picture-left foot below the hem: mask, toe anchor (x centre of the lowest 25 rows, lowest y), toe width."""
    rgb, al = p[..., :3], p[..., 3] / 255; r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    lit = (r > 150) & (r - b > 80) & (g > 90) & (g < 0.82 * r); shade = (r > 90) & (r < 175) & (r - b > 45) & (g > 0.48 * r) & (g < 0.76 * r)
    sk = ndi.binary_opening((al > 0.5) & (lit | shade), iterations=1); sk[:950] = False        # skin of the feet, lit and in the hem's shade (not cream, not maroon, not ink)
    lab, n = ndi.label(sk); sz = ndi.sum(sk, lab, range(1, n + 1)); cx = np.array([c[1] for c in ndi.center_of_mass(sk, lab, range(1, n + 1))])
    big = [j for j in range(n) if sz[j] > 800]; j = min(big, key=lambda j: cx[j]); comp = ndi.binary_fill_holes(ndi.binary_closing(lab == j + 1, iterations=3))
    top = np.array([np.where(comp[:, x])[0].min() if comp[:, x].any() else H_ for x in range(W_)]); top = ndi.minimum_filter(top, 5)
    F = ndi.binary_dilation(comp, iterations=3) & (al > 0.02) & (np.arange(H_)[:, None] >= top[None, :]); hb2 = top
    ys, xs = np.where(F & (al > 0.5)); yb = ys.max(); tx = xs[ys > yb - 25]
    return F, np.float32([(tx.min() + tx.max()) / 2, yb]), float(tx.max() - tx.min()), hb2
Fb, ab, wb, _ = lead(P['base']); FA, aA, wA, hbA = lead(P['sA'])
print('origin', O, 'base left foot toes', ab, 'width', wb, '| sA leading foot toes', aA, 'width', wA)
tgt = O + (ab - O) * 1.03 + np.float32([0, 17])          # where that foot stands at f64, layer px
# the sA foot as a patch, ankle carried 18 px up (hidden behind the hem) so no gap can open
pa = P['sA'].copy(); pa[..., 3] *= FA
for x in range(W_):
    if FA[:, x].any():
        t = np.where(FA[:, x])[0].min()
        if pa[t + 2, x, 3] > 250: pa[t - 18:t + 2, x] = pa[t + 2, x]      # ankle columns only (the foot's top edge under the hem)
pre = pa.copy(); pre[..., :3] *= pre[..., 3:] / 255
for n, s, dy in (('sA', 1.0, 0.0), ('sB', 1.012, 4.0)):
    F, an, w, hb = lead(P[n]); q = O + (tgt - O - np.float32([0, dy])) / s; g = 1.03 * wb * 1.04 / (s * wA)
    M = np.float32([[g, 0, q[0] - g * aA[0]], [0, g, q[1] - g * aA[1]]]); fw = cv2.warpAffine(pre, M, (W_, H_), flags=cv2.INTER_CUBIC)
    fa = np.clip(fw[..., 3] / 255, 0, 1); frgb = np.clip(fw[..., :3] / np.maximum(fa, 1e-3)[..., None], 0, 255)
    X = P[n].copy(); ca = X[..., 3] / 255 * ~F; X[..., :3] = X[..., :3] * ca[..., None] + frgb * (1 - ca[..., None]); X[..., 3] = 255 * (ca + fa * (1 - ca)); P[n] = X
    print('%s: own leading toes were %s; foot patch scale %.3f, toes now %s (layer px) = plate-side %s at its frame' % (n, an, g, q, O + (q - O) * s + [0, dy]))
for n, p in P.items(): np.save(R2 + 'pose-%s.npy' % n, p.astype(np.float32))
EF = L.load(T + 'empty-open.png')[FR[1]:FR[3], FR[0]:FR[2]]
def at(n, s, dy):
    Mm = np.float32([[s, 0, O[0] * (1 - s)], [0, s, O[1] * (1 - s) + dy]]); w = cv2.warpAffine(P[n], Mm, (W_, H_), flags=cv2.INTER_CUBIC); return L.paste(EF, w[..., :3], np.clip(w[..., 3] / 255, 0, 1))[880:1112, 130:520]
L.save(np.hstack([at('sA', 1, 0), at('sB', 1.012, 4), at('base', 1.03, 17)]), R2 + 'chk-feet.png')
