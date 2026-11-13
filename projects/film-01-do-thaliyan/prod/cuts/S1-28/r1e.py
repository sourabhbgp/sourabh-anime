"""S1-28 round 1, step e: the layers. Run r1d.py first (plate), then this, then build_r1.py --render.
- ONE handle: cut once from the key drawing (straight bar + end cap, its own alpha), and for every drawing placed by
  rotation only about the pivot (the hinge collar centre), under the woman, behind the collar. Same thickness,
  length and pivot in every drawing. The edits' own handles are discarded (their lengths ran 234 to 338 key px).
- Woman: per drawing (key + edits 02 03 04 06 07 08), L.pose on the handle-free plate; the matte drops the drawn handle
  (a band along it, skin kept: her hands stay on top), the pump, the bucket and the water box.
- Water: its own layer, per drawing, what differs from the key inside the spout-to-bucket box.
Working files: /tmp/s1lib/r28/. Layer files: assets/r1-*.png."""
import sys, numpy as np, cv2; sys.path.insert(0, 'prod/lib'); import s1lib as L
from scipy import ndimage as ndi
D = 'prod/cuts/S1-28/'; A = D + 'assets/'; W = '/tmp/s1lib/r28/'
CR = [970, 300, 1630, 740]; E = L.load(A + 'plate-nohandle.png'); H, Wd = E.shape[:2]
KS = 1320 / 1536.0                                          # key crop px -> plate px (before registration)
PIV = (1008.0, 348.5)                                       # pivot (collar centre) in key crop px, measured at 2x and 3x
# drawn handle end-cap centres, key crop px, measured on 20 px grids (r1c.py zooms)
DR = {'key': ('prod/cuts/S1-28/woman-key-raw.png', (802, 152)), 'd02': (D + 'edit-02-raw.png', (772, 197)),
      'd03': (D + 'edit-03-raw.png', (778, 305)), 'd04': (D + 'edit-04-raw.png', (770, 365)),
      'd06': (D + 'edit-06-raw.png', (780, 400)), 'd07': (D + 'edit-07-raw.png', (765, 307)), 'd08': (D + 'edit-08-raw.png', (765, 215))}
EX = [[2240, 560, 2900, 1430]]; INB = [2200, 560, 2900, 1440]
def to_plate(M, x, y):                                      # key crop px -> plate px through the pose registration
    u, v = x * KS, y * KS; return (M[0, 0] * u + M[0, 1] * v + M[0, 2] + 1940, M[1, 0] * u + M[1, 1] * v + M[1, 2] + 600)
yy, xx = np.mgrid[0:H, 0:Wd].astype(np.float32)
def seg_dist(p, q):
    d = np.array(q) - np.array(p); t = np.clip(((xx - p[0]) * d[0] + (yy - p[1]) * d[1]) / (d @ d), 0, 1)
    return np.hypot(xx - p[0] - t * d[0], yy - p[1] - t * d[1])
R = {}
for n, (path, cap) in DR.items():
    full, m, info = L.pose(path, base=E, plate=E, exclude=EX, inbox=INB, crop=CR)
    P, C = to_plate(info['M'], *PIV), to_plate(info['M'], *cap); R[n] = dict(fg=info['fg'], m=m, P=P, C=C)
    R[n]['M'] = info['M']; print(n, 'pivot %.1f,%.1f cap %.1f,%.1f len %.1f angle %.1f' % (P + C + (np.hypot(C[0] - P[0], C[1] - P[1]), np.degrees(np.arctan2(P[1] - C[1], P[0] - C[0])))))
Pp = np.mean([r['P'] for r in R.values()], 0); collar = np.hypot(xx - 2807, yy - 902) <= 27
# ---- the ONE handle, from the key drawing as drawn (registered raw picture, not the matted fg): rotate it so the bar
# points straight left from the pivot. Bar = one cross-section colour profile (median over a clean span) repeated
# along the length, geometric alpha (outline rows measured at 4x: plate y 884 to 917 at the key); cap = ellipse at the
# key's cap with its own pixels, her fingers on it replaced by the cap mirrored about its centre row.
K = R['key']; Kraw = cv2.resize(L.load(DR['key'][0]), (1320, 880), interpolation=cv2.INTER_AREA)
Kreg = E.copy(); Kreg[600:1480, 1940:3260] = cv2.warpAffine(Kraw, K['M'], (1320, 880), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
ang0 = np.degrees(np.arctan2(K['C'][1] - Pp[1], K['C'][0] - Pp[0]))                       # about -136
Mr = cv2.getRotationMatrix2D(tuple(Pp), ang0 - 180, 1.0); Fr = cv2.warpAffine(Kreg, Mr, (Wd, H), flags=cv2.INTER_CUBIC)
LEN = np.hypot(K['C'][0] - Pp[0], K['C'][1] - Pp[1]); x0, x1 = int(Pp[0] - LEN - 24), int(Pp[0] - 8); y0, y1 = int(Pp[1] - 24), int(Pp[1] + 26)
Sk = Fr[y0:y1, x0:x1].copy(); h_, w_ = Sk.shape[:2]; rr = np.arange(h_)[:, None] + y0 + 0.5; cc = np.arange(w_)[None, :] + 0.5
TOP, BOT = 883.5 - 899.2 + Pp[1], 917.5 - 899.2 + Pp[1]                                    # outline outer edges
prof = np.median(Sk[:, 60:230], axis=1)                                                     # clean span, between cap and collar
S = np.repeat(prof[:, None, :], w_, 1)
a = (np.clip(rr - TOP, 0, 1) * np.clip(BOT - rr, 0, 1)) * np.ones((1, w_)); a[:, :int(LEN * 0) + 30] *= (cc[:, :30] > 22)
ccx, ccy, rx, ry = 23.0, Pp[1] - y0 + 0.5, 18.5, 21.0                                       # cap ellipse (strip px), measured at 4x
e = np.hypot((cc - ccx) / rx, (np.arange(h_)[:, None] + 0.5 - ccy) / ry); ca = np.clip((1 - e) * rx, 0, 1)
skin = (Sk[..., 0] - Sk[..., 2] > 40) & (Sk[..., 0] > 110); skin = ndi.binary_dilation(skin, iterations=2)
mir = Sk[::-1]; sh = int(round(2 * ccy - h_)); mir = np.roll(mir, sh, 0); mskin = np.roll(skin[::-1], sh, 0)
capc = np.where(skin[..., None] & ~mskin[..., None], mir, Sk)
capc = np.where((skin & mskin)[..., None], np.median(Sk[int(ccy) - 15:int(ccy) + 15, 10:36][~skin[int(ccy) - 15:int(ccy) + 15, 10:36]], 0), capc)
capzone = (cc < ccx + rx + 1) & (ca > 0)
S = np.where(capzone[..., None], capc, S); a = np.where(capzone, np.maximum(ca, a * (cc > ccx)), a)
cv2.imwrite(W + 'handle-strip.png', cv2.cvtColor(np.dstack([np.clip(S, 0, 255), a * 255]).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
print('handle: length %.1f plate px (pivot to cap centre), bar %.1f px thick, strip %dx%d' % (LEN, BOT - TOP, w_, h_))
def handle_at(angle_deg):
    """the strip put back into plate px, the bar pointing from the pivot at angle (image deg, atan2(dy, dx))."""
    Hs = np.zeros((H, Wd, 3), np.float32); Ha = np.zeros((H, Wd), np.float32)
    Hs[y0:y1, x0:x1] = S; Ha[y0:y1, x0:x1] = a
    M = cv2.getRotationMatrix2D(tuple(Pp), -(angle_deg - 180), 1.0)
    Hs = cv2.warpAffine(Hs, M, (Wd, H), flags=cv2.INTER_CUBIC); Ha = np.clip(cv2.warpAffine(Ha, M, (Wd, H), flags=cv2.INTER_LINEAR), 0, 1)
    Ha[collar] = 0; return Hs, Ha
# ---- per drawing: handle at the angle that puts its cap in her hands, woman over it, water apart
Wbox = [int(1940 + 740 * KS), int(600 + 575 * KS), int(1940 + 1000 * KS), int(600 + 800 * KS)]       # spout mouth to bucket, plate px
pump = np.zeros((H, Wd), bool); pump[:, int(1940 + 965 * KS):] = True                                 # pump column and bracket side
bucket = np.zeros((H, Wd), bool); bucket[int(600 + 700 * KS):, int(1940 + 790 * KS):] = True
wb = np.zeros((H, Wd), bool); wb[Wbox[1]:Wbox[3], Wbox[0]:Wbox[2]] = True
FIG, WAT, ANG = {}, {}, {}
for n, r in R.items():
    fg, m = r['fg'], r['m'].copy(); ang = np.degrees(np.arctan2(r['C'][1] - Pp[1], r['C'][0] - Pp[0]))
    # fine angle: the rigid bar laid best on the drawn bar (its pixels: not sky, not skin, along the drawn line,
    # between the collar and the cap), searched +-4 degrees in 0.25 steps, scored by overlap (Dice) within 80 px of her hands (the drawn bars do not all meet our pivot)
    raw = cv2.resize(L.load(DR[n][0]), (1320, 880), interpolation=cv2.INTER_AREA); Rg = E.copy()
    Rg[600:1480, 1940:3260] = cv2.warpAffine(raw, r['M'], (1320, 880), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    skr = (Rg[..., 0] - Rg[..., 2] > 40) & (Rg[..., 0] > 110)
    near = (seg_dist(Pp, r['C']) < 30) & (np.hypot(xx - Pp[0], yy - Pp[1]) > 40) & (np.hypot(xx - r['C'][0], yy - r['C'][1]) < 80)   # at her hands
    Dm = near & ~ndi.binary_dilation(skr, iterations=2) & (np.abs(Rg - E).sum(2) > 45) & ~collar
    best = None
    for da in np.arange(-4, 4.01, 0.25):
        _, Ha = handle_at(ang + da); Ha = Ha * near; sc = 2 * (Ha * Dm).sum() / (Ha.sum() + Dm.sum() + 1e-6)
        if best is None or sc > best[0]: best = (sc, ang + da)
    hz = skr & (np.hypot(xx - r['C'][0], yy - r['C'][1]) < 34); hy, hx = np.where(hz)
    angh = np.degrees(np.arctan2(hy.mean() - Pp[1], hx.mean() - Pp[0]))                     # through the middle of her hands
    print(n, 'angle from cap %.2f, Dice fit %.2f (%.2f), through the hands %.2f (used)' % (ang, best[1], best[0], angh)); ang = angh; ANG[n] = ang
    sk = (fg[..., 0] - fg[..., 2] > 40) & (fg[..., 0] > 110); sk = ndi.binary_dilation(ndi.binary_opening(sk, iterations=1), iterations=3)
    band = seg_dist(Pp, (r['C'][0] + (r['C'][0] - Pp[0]) * 0.12, r['C'][1] + (r['C'][1] - Pp[1]) * 0.12)) < 21 * KS
    capz = np.hypot(xx - r['C'][0], yy - r['C'][1]) < 30                               # the drawn end cap and its outline
    sk1 = ndi.binary_dilation(ndi.binary_opening((fg[..., 0] - fg[..., 2] > 40) & (fg[..., 0] > 110), iterations=1), iterations=1)
    m[band & ~sk] = 0; m[capz & ~sk1] = 0; m[pump | bucket | (wb & ~sk & (xx > r['C'][0] + 20))] = 0
    lab, nl = ndi.label(m > 0.3); big = np.argmax(ndi.sum(np.ones_like(m), lab, range(1, nl + 1))) + 1
    m = m * ndi.binary_dilation(lab == big, iterations=3)
    if n != 'key':                                         # tone: the skirt (hips down, never redrawn on purpose) matched to the key's
        z = (m > 0.95) & (R['key']['m'] > 0.95) & (yy > 1150)
        g = np.median(R['key']['fg'][z], 0) / np.maximum(np.median(fg[z], 0), 1); fg = fg * g; print(n, 'tone gain', np.round(g, 3))
    lab, nl = ndi.label(m < 0.5); sz = ndi.sum(np.ones_like(m), lab, range(1, nl + 1))   # pinholes (under 400 px) closed
    small = np.isin(lab, 1 + np.where(sz < 400)[0]); m[small] = 1
    Hs, Ha = handle_at(ang)
    al = m + (1 - m) * Ha; col = (fg * m[..., None] + Hs * ((1 - m) * Ha)[..., None]) / np.maximum(al, 1e-4)[..., None]
    FIG[n] = (col, al)
    if n != 'key':
        d = np.abs(fg - R['key']['fg']).sum(2); wm = ((d > 40) & wb & (L.lum(fg) - L.lum(R['key']['fg']) > 12)).astype(np.float32)   # water is lighter than what it covers
        wm = ndi.binary_opening(wm > 0, iterations=1) & ~(sk & (xx < r['C'][0] + 30)); wm = ndi.binary_dilation(wm, iterations=2)
        WAT[n] = (fg, ndi.gaussian_filter(wm.astype(np.float32), 1.0) * (pump == 0) + 0)
    print(n, 'handle angle %.1f, figure px %d' % (ang, int((al > 0.5).sum())))
U = np.zeros((H, Wd), np.float32)
for c, al in FIG.values(): U = np.maximum(U, al)
box = L.bbox(U)
for n, (c, al) in FIG.items(): b = L.save_rgba(c, al, box, A + 'r1-woman-%s.png' % n); L.save(c * al[..., None] + E * (1 - al[..., None]), W + 'comp-%s.png' % n)
Uw = np.zeros((H, Wd), np.float32)
for fg, wm in WAT.values(): Uw = np.maximum(Uw, wm)
wbox = L.bbox(Uw)
for n, (fg, wm) in WAT.items():
    if wm.sum() > 30: L.save_rgba(fg, wm, wbox, A + 'r1-water-%s.png' % n)
    print(n, 'water px', int((wm > 0.5).sum()))
import json; json.dump({'box': [int(v) for v in b], 'wbox': [int(wbox[0]), int(wbox[1]), int(wbox[2] - wbox[0]), int(wbox[3] - wbox[1])], 'angles': {k: float(v) for k, v in ANG.items()}, 'pivot': [float(v) for v in Pp], 'len': float(LEN)}, open(W + 'r1e.json', 'w'), indent=1)
print('figure box', b, 'water box', wbox)
