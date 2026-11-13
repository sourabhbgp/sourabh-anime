"""S1-29-B step 3: poses and leaf states from the ONE sheet, all in cell space (= plate px, offset RG[0], RG[1]).
base   = cell 6 figure (rembg matte, cleaned). Every other pose keeps the base pixels and takes only the changed part
         from its cell, after a local whole-cell scale + shift fit on the torso:
sA, sB = cells 7, 8 below the knees (hem and feet);  t1 = cell 9 above the neck;  t2 = the t1 head turned 4.5 deg more
         as a whole about the neck (cell 10's eyes look down: not used).
L1..L6 = the door leaf (and her fingers on its free edge) of cells 1..6 as an RGBA layer over the base figure."""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from b1 import *
W_, H_ = RG[2] - RG[0], RG[3] - RG[1]
C = {i: L.load(T + 'cell%d.png' % i) for i in range(1, 11)}
def mat(i):
    m = L.load(T + 'm%d.png' % i)[..., 0] / 255; lab, k = ndi.label(m > 0.3); big = lab == 1 + int(np.argmax(ndi.sum(m > 0.3, lab, range(1, k + 1))))
    m = m * ndi.binary_dilation(big, iterations=2); b = m > 0.5; gaps = ndi.binary_fill_holes(b) & ~b; lab, k = ndi.label(gaps)
    if k: m = np.maximum(m, np.isin(lab, 1 + np.where(ndi.sum(gaps, lab, range(1, k + 1)) < 200)[0]).astype(np.float32))   # rembg pinholes (a real gap is bigger)
    return m
E = L.load(T + 'empty-open.png')[RG[1]:RG[3], RG[0]:RG[2]]
m6 = mat(6); B = C[6]
ys, xs = np.where(m6 > 0.5); print('base: x %d..%d y %d..%d, %d plate px tall = %.0f master px, %.3f of the opening' % (xs.min(), xs.max(), ys.min(), ys.max(), ys.max() - ys.min(), (ys.max() - ys.min()) / 2, (ys.max() - ys.min()) / 976))
def boxes_but(z): x0, y0, x1, y1 = z; return [[0, 0, W_, y0], [0, y1, W_, H_], [0, y0, x0, y1], [x1, y0, W_, y1]]
def fit(i, zone):
    X, r = L.register(C[i], B, boxes_but(zone), scales=np.arange(0.985, 1.0151, 0.0025)); m = cv2.warpAffine(mat(i), r['M'], (W_, H_), flags=cv2.INTER_LINEAR)
    d = np.abs(L.blur(X, 2) - L.blur(B, 2)).max(2)[zone[1]:zone[3], zone[0]:zone[2]]
    print('cell %d on base: scale %.4f shift %.2f,%.2f, torso diff mean %.1f' % (i, r['scale'], r['dx'], r['dy'], d.mean())); return X, m
def ramp(y0, y1): return np.clip((np.arange(H_, dtype=np.float32) - y0) / (y1 - y0), 0, 1)[:, None]
P = {'base': (B, m6)}
TORSO = [185, 340, 455, 700]
for n, i in (('sA', 7), ('sB', 8)):
    X, m = fit(i, TORSO); w = ramp(784, 800); P[n] = (B * (1 - w[..., None]) + X * w[..., None], m6 * (1 - w) + m * w)
X9, m9 = fit(9, [185, 400, 455, 800]); w = 1 - ramp(338, 356)
P['t1'] = (B * (1 - w[..., None]) + X9 * w[..., None], m6 * (1 - w) + m9 * w)
R = cv2.getRotationMatrix2D((292, 350), 4.5, 1.0)
X9r = cv2.warpAffine(X9, R, (W_, H_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); m9r = cv2.warpAffine(m9, R, (W_, H_), flags=cv2.INTER_LINEAR)
P['t2'] = (B * (1 - w[..., None]) + X9r * w[..., None], m6 * (1 - w) + m9r * w)
for n, (X, m) in P.items(): np.save(T + 'pose-%s.npy' % n, np.dstack([X, m * 255]).astype(np.float32))
# ---- leaf states
ox0, ox1, oy0, oy1 = 42, 584, 22, 1012            # the opening inside the cell
GUESS = {1: 95, 2: 188, 3: 310, 4: 365, 5: 424, 6: 521}     # free edge x read off the sheet (the detector refines it)
out = []
for i in range(1, 7):
    c = C[i]; mx, mn = c.max(2), c.min(2); cool = ((mx - mn) / np.maximum(mx, 1) < 0.36) & (L.lum(c) > 35) & (L.lum(c) < 150)
    z = np.zeros_like(cool); z[oy0:oy1, GUESS[i] - 14:ox1] = True; cool &= z
    frac = ndi.uniform_filter1d(cool[120:940].mean(0), 9); xe = int(np.where(frac > 0.45)[0].min())      # first leaf column (grey hair is not leaf)
    cool[:, :xe - 1] = False; cool = ndi.binary_opening(ndi.binary_closing(cool, iterations=6), iterations=2)
    lab, k = ndi.label(cool); cool = np.isin(lab, 1 + np.where(ndi.sum(cool, lab, range(1, k + 1)) > 2000)[0])
    rows = np.where(cool[:, xe + 3:xe + 9].any(1))[0]; ytop, ybot = int(rows.min()), int(rows.max()); xr = 581
    hull = np.zeros(cool.shape, np.uint8); rr = np.where(cool[:, 556:574].any(1))[0]; pts = np.vstack([np.argwhere(cool)[:, ::-1], [[xr, int(rr.min())], [xr, int(rr.max())]]]).astype(np.int32); cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)
    # the leaf's true bottom edge (free edge bottom as measured, 951 where the fist confuses it; hinge bottom 984): the
    # cell shades the gap under the leaf and draws her feet in it; she stands BEHIND the leaf, so that gap shows the floor
    ya = ybot if abs(ybot - 954) < 8 else 951; line = ya + (984 - ya) * (np.arange(W_) - xe) / (581 - xe); hull[np.arange(H_)[:, None] > line[None, :] + 1] = 0
    M = ndi.binary_dilation(hull > 0, iterations=1)
    if 2 <= i <= 5:      # fingers: skin colour beside the free edge, at waist height
        skin = (c[..., 0] > 140) & (c[..., 0] - c[..., 2] > 55) & (c[..., 1] > 80) & (c[..., 1] < 175) & (c[..., 0] - c[..., 1] > 30)
        band = np.zeros_like(skin); band[500:625, xe - (14 if i == 2 else 32):xe + 14] = True; f = skin & band
        lab, k = ndi.label(ndi.binary_closing(f, iterations=2))
        if k:
            sz = ndi.sum(f, lab, range(1, k + 1)); f = ndi.binary_dilation(lab == 1 + int(np.argmax(sz)), iterations=4); M |= f
            fy, fx = np.where(f); print('  L%d fingers box x %d..%d y %d..%d (%d px)' % (i, fx.min(), fx.max(), fy.min(), fy.max(), f.sum()))
    M[:, ox1:] = False
    a = np.clip(ndi.gaussian_filter(M.astype(np.float32), 1.0), 0, 1)
    print('L%d free edge x %d (%.0f%% of the opening), leaf rows %d..%d at the free edge, %d..%d at the hinge' % (i, xe, 100 * (580 - xe) / 538, ytop, ybot, rr.min(), rr.max()))
    # under the leaf: she stands BEHIND it, so below its bottom edge we see the room floor, not her feet
    under = np.zeros_like(M); cols = np.arange(W_) >= xe + 2; under[:, cols] = True; under &= (np.cumsum(hull > 0, 0) > 0) & ~(hull > 0); under[1020:] = False; under[:, ox1:] = False
    au = np.clip(ndi.gaussian_filter(under.astype(np.float32), 1.0), 0, 1) * (1 - a); rgb = c * a[..., None] + E * (1 - a[..., None]); a = np.clip(a + au, 0, 1)
    np.save(T + 'leaf-L%d.npy' % i, np.dstack([rgb, a * 255]).astype(np.float32))
    comp = L.paste(L.paste(E, B, m6), rgb, a); out.append(comp)
L.save(np.hstack(out), T + 'chk-leaf-comp.png'); L.save(np.hstack(out)[::2, ::2], T + 'chk-leaf-comp-half.jpg', q=90)
po = [L.paste(E, *P[n]) for n in ('base', 'sA', 'sB', 't1', 't2')]
L.save(np.hstack(po), T + 'chk-pose-comp.png'); L.save(np.hstack([p[60:420, 130:520] for p in po]), T + 'chk-pose-heads.png'); L.save(np.hstack([p[700:1040, 130:520] for p in po[:3]]), T + 'chk-pose-feet.png')
