"""S1-29-B round 1, step 3: poses from the FIGURE sheet and leaf layers from the DOOR sheet.
base = F cell 1 (rembg matte). sA, sB = F cells 2, 3 below the hands (hem and feet) after a whole-cell fit on the torso.
t2 = F cell 4 above the neck (the drawn head tip); t1 = that head turned 4 deg back as a whole about the neck.
L1..L6 = D cells: the leaf (with the four fingers drawn on its free edge in L2..L4) and the room floor under it, cut by
the difference from the empty set. No separate hand patch: the fingers are part of the leaf drawing."""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from r1a import *
R = T + 'r1/'; W_, H_ = FR[2] - FR[0], FR[3] - FR[1]
C = {i: L.load(R + 'F%d.png' % i) for i in range(1, 5)}
def mat(i):
    m = L.load(R + 'm%d.png' % i)[..., 0] / 255; lab, k = ndi.label(m > 0.3); big = lab == 1 + int(np.argmax(ndi.sum(m > 0.3, lab, range(1, k + 1))))
    m = m * ndi.binary_dilation(big, iterations=2); b = m > 0.5; gaps = ndi.binary_fill_holes(b) & ~b; lab, k = ndi.label(gaps)
    if k: m = np.maximum(m, np.isin(lab, 1 + np.where(ndi.sum(gaps, lab, range(1, k + 1)) < 200)[0]).astype(np.float32))
    return m
EF = L.load(T + 'empty-open.png')[FR[1]:FR[3], FR[0]:FR[2]]
m1 = mat(1); B = C[1]
def boxes_but(z): x0, y0, x1, y1 = z; return [[0, 0, W_, y0], [0, y1, W_, H_], [0, y0, x0, y1], [x1, y0, W_, y1]]
def fit(i, zone):
    X, r = L.register(C[i], B, boxes_but(zone), scales=np.arange(0.985, 1.0151, 0.0025)); m = cv2.warpAffine(mat(i), r['M'], (W_, H_), flags=cv2.INTER_LINEAR)
    d = np.abs(L.blur(X, 2) - L.blur(B, 2)).max(2)[zone[1]:zone[3], zone[0]:zone[2]]
    print('F cell %d on base: scale %.4f shift %.2f,%.2f, zone diff mean %.1f' % (i, r['scale'], r['dx'], r['dy'], d.mean())); return X, m
def ramp(y0, y1): return np.clip((np.arange(H_, dtype=np.float32) - y0) / (y1 - y0), 0, 1)[:, None]
P = {'base': (B, m1)}
KN = (736, 760); NK = (350, 366); PIV = (300, 356)
for n, i in (('sA', 2), ('sB', 3)):
    X, m = fit(i, [190, 380, 465, 720]); w = ramp(*KN); P[n] = (B * (1 - w[..., None]) + X * w[..., None], m1 * (1 - w) + m * w)
X4, m4 = fit(4, [190, 420, 465, 1000]); w = 1 - ramp(*NK)
P['t2'] = (B * (1 - w[..., None]) + X4 * w[..., None], m1 * (1 - w) + m4 * w)
Rm = cv2.getRotationMatrix2D(PIV, -4.0, 1.0)
X4r = cv2.warpAffine(X4, Rm, (W_, H_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); m4r = cv2.warpAffine(m4, Rm, (W_, H_), flags=cv2.INTER_LINEAR)
P['t1'] = (B * (1 - w[..., None]) + X4r * w[..., None], m1 * (1 - w) + m4r * w)
for n, (X, m) in P.items(): np.save(R + 'pose-%s.npy' % n, np.dstack([X, m * 255]).astype(np.float32))
ys, xs = np.where(m1 > 0.5); print('base figure x %d..%d y %d..%d (F cell px)' % (xs.min(), xs.max(), ys.min(), ys.max()))
arm = np.where(m1[560:700] > 0.5)[1]; print('base at hand height (y 560..700): x %d..%d' % (arm.min(), arm.max()))
# ---- leaf states (D cell space)
DW, DH = DR[2] - DR[0], DR[3] - DR[1]; ED = L.load(T + 'empty-open.png')[DR[1]:DR[3], DR[0]:DR[2]]
ox0, ox1, oy0, oy1 = DOOR[0] - DR[0] + 6, DOOR[0] + DOOR[2] - DR[0] - 20, DOOR[1] - DR[1], DOOR[1] + DOOR[3] - DR[1] - 19   # the room seen through the opening (sill top at oy1)
SILL = oy1 + 19; dxF = FR[0] - DR[0]; dyF = FR[1] - DR[1]; out = []; edges = {}
for i in range(1, 7):
    c = L.load(R + 'D%d.png' % i); d = np.abs(L.blur(c, 1.2) - L.blur(ED, 1.2)).max(2)
    k = d > 20; z = np.zeros_like(k); z[oy0:oy1, ox0:ox1 + 20] = True; k &= z
    k = ndi.binary_fill_holes(ndi.binary_closing(k, iterations=4)); k = ndi.binary_opening(k, iterations=2)
    lab, n = ndi.label(k); k = lab == 1 + int(np.argmax(ndi.sum(k, lab, range(1, n + 1))))
    col = k[150:900].mean(0); body = np.where(col > 0.6)[0]; xe = int(body.min())
    top = np.argmax(k, 0); under = np.zeros_like(k)
    for x in range(xe, ox1 + 20): under[top[x]:SILL, x] = k[:, x].any()      # down to the sill's outer edge: no feet under the leaf
    hand = k.copy(); hand[:, xe - 1:] = False
    M = k | under; a = np.clip(ndi.gaussian_filter(M.astype(np.float32), 0.9), 0, 1)
    # soften the cut between the floor under the leaf (the cell's) and the floor beside it (the open room)
    lowest = np.array([np.where(k[:, x])[0].max() if k[:, x].any() else 0 for x in range(DW)]); yb = int(np.median(lowest[xe:xe + 12]))
    soft = np.clip((np.arange(DW, dtype=np.float32) - (xe - 2)) / 5, 0, 1)[None, :] * np.ones((DH, 1), np.float32); a[yb + 3:SILL] = np.minimum(a, soft)[yb + 3:SILL]
    a[:, ox1 + 20:] = 0; a[SILL:] = 0
    hy, hx = np.where(hand)
    print('L%d free edge x %d (D px) = %.0f%% of the opening; = F cell x %d; leaf bottom at the free edge y %d; fingers left of the edge: %s' % (i, xe, 100 * (ox1 + 14 - xe) / (DOOR[2] - 33), xe - dxF, yb, ('x %d..%d y %d..%d (%d px)' % (hx.min(), hx.max(), hy.min(), hy.max(), hand.sum())) if hand.sum() else 'none'))
    edges[i] = xe; np.save(R + 'leaf-L%d.npy' % i, np.dstack([c, a * 255]).astype(np.float32))
    full = ED.copy(); fig = np.zeros((DH, DW), np.float32); fb = ED.copy()
    fb[max(0, dyF):min(DH, dyF + H_), dxF:dxF + W_] = B[max(0, -dyF):max(0, -dyF) + min(DH, dyF + H_) - max(0, dyF)]; fig[max(0, dyF):min(DH, dyF + H_), dxF:dxF + W_] = m1[max(0, -dyF):max(0, -dyF) + min(DH, dyF + H_) - max(0, dyF)]
    out.append(L.paste(L.paste(ED, fb, fig), c, a))
L.save(np.hstack(out[:3]), R + 'chk-leaf-a.png'); L.save(np.hstack(out[3:]), R + 'chk-leaf-b.png')
L.save(np.hstack([o[430:760, max(0, edges[j + 1] - 170):max(0, edges[j + 1] - 170) + 340] for j, o in enumerate(out[1:5])]), R + 'chk-hands.png')
po = [L.paste(EF, *P[n]) for n in ('base', 'sA', 'sB', 't1', 't2')]
L.save(np.hstack([p[110:480, 130:520] for p in (po[0], po[3], po[4])]), R + 'chk-pose-heads.png'); L.save(np.hstack([p[660:1100, 130:520] for p in po[:3]]), R + 'chk-pose-feet.png')
