"""Test F: the frame drawn strictly from the model sheet (model-sheet/model.json): shapes traced
from the source, colours/shine/shadows/eyes/lines from the sheet. Built on genE2.py.
Test E2 (refined E): hair as locks with crisp shadow/sheen and strand lines, brows back,
eyes traced from the original pixels, crisper skin/shirt shadows.
Based on genE.py. Test E: one frame of D (eyes open, no tilt) made to look finished. Three stages:
  1 lines: cleaned, chained, smoothed strokes + clean vector eyes, over flat base colours ("flats")
  2 colour: anime cel paint, per region base + one hard shadow shape (+ highlight on hair)
  3 lighting: compositing in tools/compE.py (rim, gradient, bloom, grain)
Writes specs/E_full.json and specs/E_face.json (frame 1 = stage 1, frame 2 = stage 2).
"""
import json, sys
import numpy as np, cv2
from scipy.ndimage import gaussian_filter1d, median_filter
from skimage.morphology import skeletonize
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from strokes import to_json, S, catmull, taper, ellipse

SRC = "/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final/art/graded3/S1-03.png"
X0, Y0, X1, Y1 = 520, 0, 900, 1080
K = 3
OUT = sys.argv[1]  # out/E/
FACE = (640, 0, 880, 240)

def c3(pts):
    return [((x - X0) * K, (y - Y0) * K) for x, y in pts]

HEAD_POLY = c3([(640, 60), (680, 12), (750, 2), (800, 12), (852, 60), (848, 128), (816, 140), (806, 150),
                (801, 176), (786, 196), (770, 213), (745, 209), (722, 198), (700, 188), (688, 205), (668, 200),
                (652, 175), (628, 140), (615, 90), (630, 40)])
EYES = {
    "L": dict(T=[(715, 149), (724, 150), (734, 152), (744, 154), (753, 157)],
              B=[(715, 152), (722, 161), (732, 164), (742, 165), (753, 160)],
              poly=[(714, 147), (735, 149), (754, 155), (752, 166), (735, 167), (718, 163), (713, 153)],
              C=[(718, 157), (726, 160.5), (735, 162), (743, 161.3), (749, 159.5)],
              iris=(739.5, 158.8, 6.3), iris_col=(0.80, 0.58, 0.16), iris_sh=(0.52, 0.34, 0.08),
              pupil=(740.0, 158.8, 2.7), lights=[(737.0, 156.4, 1.4), (742.6, 161.2, 0.7)]),
    "R": dict(T=[(766, 162), (775, 162), (785, 162), (795, 164)],
              B=[(766, 164), (773, 170), (784, 172), (795, 168)],
              poly=[(766, 160), (780, 161), (795, 163), (794, 172), (780, 174), (767, 169)],
              C=[(767, 166), (775, 168.5), (785, 169.5), (794, 167)],
              iris=(786.0, 167.6, 5.3), iris_col=(0.36, 0.24, 0.16), iris_sh=(0.20, 0.13, 0.09),
              pupil=(786.0, 167.8, 2.4), lights=[(784.0, 165.8, 1.2), (788.2, 169.6, 0.6)]),
}
INK = (0.08, 0.06, 0.07)
MODEL = json.load(open("/Users/sourabh/Desktop/sourabh-anime/lab/draw-test/model-sheet/model.json"))  # v2
def hx(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
PAL = MODEL["palette"]
PKEY = {"skin": "skin", "navy": "navy", "yellow": "yellow", "dark": "shorts", "hair": "hair", "white": "sole", "stripe": "shorts"}
PAL_BASE = {k: hx(PAL[v]["base"]) for k, v in PKEY.items()}
PAL_BASE["stripe"] = hx(PAL["shorts"]["stripe"])
PAL_SH = {k: hx(PAL[v]["shadow"]) for k, v in PKEY.items()}
LINE_COL = {0: hx(PAL["skin"]["line"]), 1: hx(PAL["navy"]["line"]), 2: hx(PAL["yellow"]["line"]), 3: hx(PAL["shorts"]["line"]),
            4: hx(PAL["hair"]["line"]), 5: hx(PAL["sole"]["line"]), 6: hx(PAL["shorts"]["line"])}
DEFAULT_LINE = hx(PAL["line_default"])

full_src = cv2.imread(SRC)
src = full_src[Y0:Y1, X0:X1]
up = cv2.resize(src, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
bgr = cv2.bilateralFilter(up, 9, 30, 9)
H, W = bgr.shape[:2]
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
hue, sat8, val8 = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
yy = np.arange(H)[:, None].repeat(W, 1)
hero = cv2.imread("/Users/sourabh/Desktop/sourabh-anime/lab/draw-test/out/D/dbg_hero.png", 0) > 0

# remove enclosed wall patches that the D mask kept as "part of him" (between chin, shoulder and arm)
_wall = (hero & (sat8 < 25) & (val8 > 120) & (val8 < 200)).astype(np.uint8)
_n, _l, _st, _ = cv2.connectedComponentsWithStats(_wall, 8)
_dark = val8 < 80
for _i in range(1, _n):
    if _st[_i, cv2.CC_STAT_AREA] < 1500:
        continue
    _c = _l == _i
    _ring = cv2.dilate(_c.astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool) & ~_c
    if _dark[_ring].mean() < 0.45:  # hair sheen is ringed by dark hair; a wall hole is ringed by skin/shirt
        hero &= ~cv2.dilate(_c.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)

# the D mask also swallowed dark room bits touching him: the baseboard behind his legs and the nightstand
xx = np.arange(W)[None, :].repeat(H, 0)
room = (sat8 < 60) & (val8 < 140) & (((yy > 760 * K) & (yy < 840 * K)) | ((xx < (560 - X0) * K) & (yy > 450 * K)))
hero &= ~room
_n, _l, _st, _ = cv2.connectedComponentsWithStats(hero.astype(np.uint8), 8)
hero = _l == (1 + np.argmax(_st[1:, cv2.CC_STAT_AREA]))
hero = cv2.morphologyEx(hero.astype(np.uint8), cv2.MORPH_OPEN, disk(2) if "disk" in dir() else np.ones((5, 5), np.uint8)).astype(bool)
# white flip-flop soles were never in the D mask (not saturated, not dark)
soles = (sat8 < 50) & (val8 > 135) & (yy > 990 * K) & cv2.dilate(hero.astype(np.uint8), np.ones((41, 41), np.uint8)).astype(bool)
soles = cv2.morphologyEx(soles.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)).astype(bool)
# restore the thin spiky hair tips (top right and top) that the D mask dropped
_hz = cv2.dilate(hero.astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool)
_tips = (val8 < 120) & (sat8 < 90) & (yy < 200 * K) & _hz & ~hero
for _ in range(4):  # grow along connected thin dark strands
    _hz = cv2.dilate((hero | _tips).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    _tips |= (val8 < 120) & (sat8 < 90) & (yy < 200 * K) & _hz
hero |= _tips
hero |= soles  # after the largest-component pick: the right sole is cut off by its strap line

cv2.imwrite(OUT + "dbg_hero_E.png", hero.astype(np.uint8) * 255)

def poly_mask(poly):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.array(poly, np.int32)], 1)
    return m.astype(bool)

def disk(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))

head = poly_mask(HEAD_POLY)
eyepoly = {k: poly_mask(c3(e["poly"])) for k, e in EYES.items()}
eyes_any = eyepoly["L"] | eyepoly["R"]
eyes_dil = cv2.dilate(eyes_any.astype(np.uint8), disk(4)).astype(bool)
eyes_near = cv2.dilate(eyes_any.astype(np.uint8), disk(30)).astype(bool)

# ================= regions (for flats, shadows and line rules)
head_near = cv2.dilate(head.astype(np.uint8), disk(30)).astype(bool)
v = val8 / 255.0
hairR = hero & head_near & (((v < 0.40) & (sat8 < 115)) | ((sat8 < 64) & (v < 0.80))) & ~eyes_any
hairR = cv2.morphologyEx(hairR.astype(np.uint8), cv2.MORPH_OPEN, disk(2)).astype(bool)
REG = {"skin": 0, "navy": 1, "yellow": 2, "dark": 3, "hair": 4, "white": 5, "stripe": 6}
reg = np.full((H, W), -1, np.int32)
reg[hero & (hue <= 16) & (sat8 >= 55) & (sat8 < 175) & (val8 > 90)] = 0
reg[hero & (hue >= 95) & (hue <= 130) & (sat8 > 50)] = 1
reg[hero & (hue >= 15) & (hue <= 35) & (sat8 >= 150) & (val8 > 120) & (yy > 200 * K)] = 2  # collar/cuffs only (gold iris pixels are not cloth)
reg[hero & (sat8 < 50) & (val8 < 100) & ~head_near] = 3
reg[hero & (sat8 < 50) & (val8 > 135) & (yy > 990 * K)] = 5
_hero_in = cv2.erode(hero.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)  # not the rim against the wall
_st6 = (_hero_in & (sat8 < 40) & (val8 >= 150) & (yy > 545 * K) & (yy < 745 * K)).astype(np.uint8)
_st6 = cv2.morphologyEx(_st6, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
_n6, _l6, _s6, _ = cv2.connectedComponentsWithStats(_st6, 8)
stripe = np.isin(_l6, [i for i in range(1, _n6) if _s6[i, cv2.CC_STAT_AREA] > 300 and _s6[i, cv2.CC_STAT_HEIGHT] > 3 * _s6[i, cv2.CC_STAT_WIDTH]])
print("stripe px", int(stripe.sum()))
reg[stripe] = 6
reg[hairR] = 4
reg[eyes_any] = 0  # under the eyes is skin; eyes are drawn on top

def fill_nearest(lm, valid):
    known = lm >= 0
    idx = cv2.distanceTransformWithLabels((~known).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]
    ky, kx = np.nonzero(known)
    lut = np.full(idx.max() + 1, -1, np.int32)
    lut[idx[ky, kx]] = lm[ky, kx]
    out = lut[idx]
    out[~valid] = -1
    return out

reg = fill_nearest(reg, hero)
reg = cv2.medianBlur((reg + 1).astype(np.uint8), 7).astype(np.int32) - 1
reg[~hero] = -1
reg = fill_nearest(reg, hero)
for _ in range(2):
    rm = np.zeros((H, W), bool)
    for c in range(7):
        n3, l3, st3, _ = cv2.connectedComponentsWithStats((reg == c).astype(np.uint8), 8)
        rm |= np.isin(l3, [i for i in range(1, n3) if st3[i, cv2.CC_STAT_AREA] < 500])
    reg[rm] = -1
    reg = fill_nearest(reg, hero)
cv2.imwrite(OUT + "dbg_regions.png", ((reg + 1) * 40).astype(np.uint8))

def smooth_contour(P, sigma=2.0, step=3.0):
    P = np.asarray(P, float)
    if len(P) < 8:
        return P
    P = np.stack([gaussian_filter1d(P[:, 0], sigma, mode="wrap"), gaussian_filter1d(P[:, 1], sigma, mode="wrap")], 1)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1))]
    n = max(8, int(d[-1] / step))
    s = np.linspace(0, d[-1], n, endpoint=False)
    Q = np.vstack([P, P[:1]])
    return np.stack([np.interp(s, d, Q[:, 0]), np.interp(s, d, Q[:, 1])], 1)

def mask_fills(mask, color, tag, min_area=300, sigma=2.0, edge=1.2, holes=True):
    """Smooth closed fill shapes for a boolean mask (outer contours; holes drawn later by other regions)."""
    out = []
    m = mask.astype(np.uint8)
    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    for cn in cnts:
        if cv2.contourArea(cn) < min_area:
            continue
        P = smooth_contour(cn[:, 0, :], sigma)
        out.append(S(P, 0, color, "fill", tag=tag))
        if edge:
            out.append(S(P, edge, color, "line", cyclic=True, tag=tag + "_e"))
    return out

def clean_mask(m, blur=3.0, min_area=800, hole_area=800):
    f = cv2.GaussianBlur(m.astype(np.float32), (0, 0), blur) > 0.5
    n, l, st, _ = cv2.connectedComponentsWithStats(f.astype(np.uint8), 8)
    f = np.isin(l, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= min_area])
    n, l, st, _ = cv2.connectedComponentsWithStats((~f).astype(np.uint8), 4)
    f |= np.isin(l, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] < hole_area])
    return f

def med_rgb(m):
    return (np.median(up[m], 0)[::-1] / 255.0).tolist() if m.sum() > 20 else None

# ---- flats (base colour per region) + shadows/highlights
hair_full = hero & head_near & (((v < 0.40) & (sat8 < 115)) | ((sat8 < 64) & (v < 0.80))) & ~eyes_any & (yy < 230 * K)
order = ["hair", "dark", "stripe", "navy", "yellow", "skin", "white"]  # enclosing regions first: fills are outer contours
vs = cv2.GaussianBlur(v.astype(np.float32), (0, 0), 4)
_bh = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, disk(7))
inkm = cv2.dilate((((_bh > 38) | (v < 0.16))).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
# shading is read from paint pixels only (ink lines would otherwise become big dark "shadows")
_paint = (~inkm).astype(np.float32)
vs = cv2.GaussianBlur(v.astype(np.float32) * _paint, (0, 0), 4) / np.maximum(cv2.GaussianBlur(_paint, (0, 0), 4), 1e-3)
flats, shades = [], []
under = []  # (a whole-silhouette ink underlay also filled the wall hole between chin and arm: dropped)
for name in order:
    m = reg == REG[name]
    if m.sum() < 100:
        continue
    vals = (vs[m & ~inkm] * 255).astype(np.uint8)
    thr, _ = cv2.threshold(vals.reshape(-1, 1), 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    thr /= 255.0
    lit = m & (vs >= thr) & ~inkm
    shd = m & (vs < thr)
    base = med_rgb(lit & ~eyes_any) or med_rgb(m)
    if name == "dark":  # shorts: light rim/stripe pixels must not set the base (they made a grey halo)
        base = med_rgb(m & ~inkm & (val8 < 110)) or base
        lit = m & ~inkm & (val8 < 110) & (vs >= thr)
    if name == "hair":
        g = cv2.GaussianBlur(gray, (0, 0), 6).astype(np.float32)
        base = med_rgb(m & (g >= np.percentile(g[m], 30)) & (g < 62)) or base
    mm = cv2.dilate(m.astype(np.uint8), disk(2)) > 0  # overlap neighbours by 2 px: no gaps ...
    if name != "hair":
        mm = m | (mm & (reg != REG["hair"]))  # ... but never spill a light rim onto the hair (drawn first)
    base = PAL_BASE[name]  # the model sheet decides every colour
    if name == "hair":  # keep the thin spiky tips: no opening, very light smoothing
        mm = cv2.dilate((m | hair_full).astype(np.uint8), disk(1)) > 0
        flats += mask_fills(clean_mask(mm, 0.7, 200, 400), base, "flat_" + name, min_area=200, sigma=0.7)
    else:
        flats += mask_fills(clean_mask(mm, 1.5, 200, 400), base, "flat_" + name, min_area=200)
    if name == "stripe":
        continue
    if name == "hair":
        HM = MODEL["hair"]
        g1 = cv2.GaussianBlur(gray, (0, 0), 1.5).astype(np.float32)
        HS = hx(PAL["hair"]["shadow"])
        # shadow: the source's darkest hair (underside of locks) + a band on the underside of the fringe
        sk = (reg == 0).astype(np.uint8)
        d_skin = cv2.distanceTransform(1 - sk, cv2.DIST_L2, 5)
        fringe = m & (d_skin < HM["shadow"]["fringe_underside_src_px"] * K) & head & (yy > 115 * K)
        shadow = clean_mask((m & (g1 < HM["shadow"]["source_dark_lt"])) | fringe, 1.2, 150, 150)
        shades += mask_fills(shadow & ~eyes_near, HS, "sh_hair", min_area=150, sigma=1.2)
        # designed shine: one zig-zag band across the crown, defined on the head circle
        cxy = np.array(c3([tuple(HM["head_center_src"])])[0], float)
        R0 = HM["head_radius_src"] * K
        sb = HM["shine_band"]
        band = np.zeros((H, W), np.uint8)
        segs = sb["segments"]
        for i_, (a0, a1) in enumerate(segs):
            mid = (a0 + a1) / 2
            crown = 1 - abs(mid - sb["crown_deg"]) / (sb["half_span_deg"])  # 1 at the crown, 0 at the ends
            wmax = sb["w_min"] + (sb["w_max"] - sb["w_min"]) * max(crown, 0)
            n_ = 24
            aa = np.radians(np.linspace(a0, a1, n_))
            env = np.sin(np.linspace(0, np.pi, n_)) ** 0.8  # pointed ends
            ro = sb["r_top"] + 0.0 * env
            top = np.stack([cxy[0] + R0 * ro * np.cos(aa), cxy[1] + R0 * ro * np.sin(aa)], 1)
            # lower edge: zig-zag teeth, deeper in the middle of each shape
            teeth = sb["teeth_per_shape"] * 2 + 1
            aa2 = np.radians(np.linspace(a1, a0, teeth))
            env2 = np.sin(np.linspace(np.pi, 0, teeth)) ** 0.8
            zz = np.where(np.arange(teeth) % 2 == 1, 1.0, 0.45)
            ri = sb["r_top"] - wmax * env2 * zz
            bot = np.stack([cxy[0] + R0 * ri * np.cos(aa2), cxy[1] + R0 * ri * np.sin(aa2)], 1)
            cv2.fillPoly(band, [np.vstack([top, bot]).astype(np.int32)], 1)
        hair_in4 = cv2.erode(m.astype(np.uint8), disk(5)).astype(bool)
        shine = band.astype(bool) & hair_in4 & ~shadow
        shades += mask_fills(shine, hx(PAL["hair"]["shine"]), "shine", min_area=60, sigma=0.5, edge=0.4)
        for sh in HM["strand_highlights"]:
            t = np.linspace(0, 1, 40)
            aa = np.radians(sh["angle_deg"]) + sh["bend"] * np.sin(np.pi * t)
            rr_ = R0 * (sh["r_from"] + (sh["r_to"] - sh["r_from"]) * t)
            P = np.stack([cxy[0] + rr_ * np.cos(aa), cxy[1] + rr_ * np.sin(aa)], 1)
            ok = hair_in4[np.clip(P[:, 1].astype(int), 0, H - 1), np.clip(P[:, 0].astype(int), 0, W - 1)] & \
                 ~shadow[np.clip(P[:, 1].astype(int), 0, H - 1), np.clip(P[:, 0].astype(int), 0, W - 1)]
            seg = []
            for i_ in range(len(P) + 1):
                if i_ < len(P) and ok[i_]:
                    seg.append(P[i_])
                elif len(seg) >= 6:
                    Q_ = np.array(seg)
                    shades.append(S(Q_, taper(len(Q_), 1.1, 0.15, power=0.6), hx(PAL["hair"]["strand"]), tag="strand_hi"))
                    seg = []
                else:
                    seg = []
        continue
    sh_col = PAL_SH[name]
    if name == "skin":  # rule: a shadow band on the skin right under the fringe
        hairm = reg == 4
        under_f = np.zeros_like(hairm)
        for d_ in range(1, int(MODEL["skin"]["fringe_shadow_src_px"] * K) + 1):
            under_f |= np.roll(hairm, d_, axis=0)
        shd = shd | (m & under_f & head)
    if name == "dark":  # shorts: shadow only on the darkest part (folds, under the shirt), base dominates
        vs8 = cv2.GaussianBlur(v.astype(np.float32) * _paint, (0, 0), 9) / np.maximum(cv2.GaussianBlur(_paint, (0, 0), 9), 1e-3)
        q = np.percentile(vs8[m & ~inkm], 100 * MODEL["shorts"]["shadow_max_frac"])
        sm = clean_mask(m & (vs8 < q), 2.0, 3000, 3000)
        n5, l5, st5, _ = cv2.connectedComponentsWithStats(sm.astype(np.uint8), 8)
        big = np.argsort(-st5[1:, cv2.CC_STAT_AREA])[:4] + 1
        shades += mask_fills(np.isin(l5, big), PAL_SH["dark"], "sh_dark", sigma=2.0)
        continue
    if name == "navy":  # a few large, crisp shadow masses instead of many streaks
        vs6 = cv2.GaussianBlur(v.astype(np.float32) * _paint, (0, 0), 7) / np.maximum(cv2.GaussianBlur(_paint, (0, 0), 7), 1e-3)
        sm = clean_mask(m & (vs6 < thr), 1.5, 2500, 2500)
        n5, l5, st5, _ = cv2.connectedComponentsWithStats(sm.astype(np.uint8), 8)
        big = np.argsort(-st5[1:, cv2.CC_STAT_AREA])[:6] + 1
        shades += mask_fills(np.isin(l5, big), sh_col, "sh_navy", sigma=1.5)
        continue
    shades += mask_fills(clean_mask(shd & ~eyes_any, 1.5, 500, 500), sh_col, "sh_" + name, sigma=1.3)

# ================= lines: skeleton graph, chained through junctions
bh = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, disk(7))
lines = ((bh > 38) | (v < 0.16)) & cv2.dilate(hero.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
lines = cv2.morphologyEx(lines.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
thick = cv2.morphologyEx(lines, cv2.MORPH_OPEN, disk(6))
n2, lab2, st2, _ = cv2.connectedComponentsWithStats(thick, 8)
thick = np.isin(lab2, [i for i in range(1, n2) if st2[i, cv2.CC_STAT_AREA] > 600]).astype(np.uint8)
thin = lines & (1 - cv2.dilate(thick, np.ones((3, 3), np.uint8)))
dist = cv2.distanceTransform(lines, cv2.DIST_L2, 3)
sk = skeletonize(thin > 0)
NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
ys, xs = np.nonzero(sk)
pix = set(zip(ys.tolist(), xs.tolist()))
def nbrs(p):
    return [(p[0] + dy, p[1] + dx) for dy, dx in NB if (p[0] + dy, p[1] + dx) in pix]
deg = {p: len(nbrs(p)) for p in pix}
seen, paths = set(), []
for s0 in [p for p in pix if deg[p] != 2] + [p for p in pix if deg[p] == 2]:
    for nb_ in nbrs(s0):
        e = frozenset((s0, nb_))
        if e in seen:
            continue
        seen.add(e)
        path, prev, cur = [s0, nb_], s0, nb_
        while deg[cur] == 2:
            nxt = [q for q in nbrs(cur) if q != prev]
            if not nxt:
                break
            e = frozenset((cur, nxt[0]))
            if e in seen:
                break
            seen.add(e)
            prev, cur = cur, nxt[0]
            path.append(cur)
            if cur == s0:
                break
        paths.append(np.array([(x, y) for y, x in path], float))

# chain: at junctions, join the two path ends that continue most straight
ends = []  # (path index, which end, point, outward direction)
for i, P in enumerate(paths):
    if len(P) < 3:
        continue
    for which in (0, 1):
        Q = P if which == 0 else P[::-1]
        k = min(8, len(Q) - 1)
        d = Q[0] - Q[k]
        ends.append((i, which, Q[0], d / (np.linalg.norm(d) + 1e-9)))
pts = np.array([e[2] for e in ends])
pair = {}
cands = []
for a in range(len(ends)):
    dd = np.linalg.norm(pts - pts[a], axis=1)
    for b in np.nonzero((dd < 4.5) & (np.arange(len(ends)) > a))[0]:
        if ends[a][0] == ends[b][0]:
            continue
        cosang = -np.dot(ends[a][3], ends[b][3])  # 1 = perfectly continuing
        if cosang > np.cos(np.radians(40)):
            cands.append((cosang, a, b))
for c, a, b in sorted(cands, reverse=True):
    if a in pair or b in pair:
        continue
    pair[a], pair[b] = b, a
endidx = {(e[0], e[1]): j for j, e in enumerate(ends)}
used = set()
chains = []
def walk(i, start_which):
    seq, cur, which = [], i, start_which
    while cur not in used:
        used.add(cur)
        P = paths[cur] if which == 0 else paths[cur][::-1]
        seq.append(P)
        j = endidx.get((cur, 1 - which))
        if j is None or j not in pair:
            break
        nb = ends[pair[j]]
        cur, which = nb[0], nb[1]
    return np.vstack(seq) if seq else None
free_start = [(e[0], e[1]) for j, e in enumerate(ends) if j not in pair]
for i, which in free_start:
    if i not in used:
        P = walk(i, which)
        if P is not None:
            chains.append(P)
for i in range(len(paths)):
    if i not in used and len(paths[i]) >= 3:
        P = walk(i, 0)
        if P is not None:
            chains.append(P)

def arclen(P):
    return float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum())

def inside_frac(P, mask):
    xi = np.clip(P[:, 0].round().astype(int), 0, W - 1)
    yi = np.clip(P[:, 1].round().astype(int), 0, H - 1)
    return mask[yi, xi].mean()

def line_col(Q):
    xi = np.clip(Q[:, 0].round().astype(int), 0, W - 1)
    yi = np.clip(Q[:, 1].round().astype(int), 0, H - 1)
    rv = reg[yi, xi]
    rv = rv[rv >= 0]
    if len(rv) == 0:
        return DEFAULT_LINE
    return LINE_COL.get(int(np.bincount(rv).argmax()), DEFAULT_LINE)

edge_band = hero & ~cv2.erode(hero.astype(np.uint8), disk(7)).astype(bool)
hair_in = cv2.erode((reg == 4).astype(np.uint8), disk(6)).astype(bool)
navy_in = cv2.erode((reg == 1).astype(np.uint8), disk(6)).astype(bool)
face_detail = poly_mask(c3([(700, 140), (800, 150), (800, 215), (700, 215)]))
line_strokes, folds = [], []
for P in chains:
    L = arclen(P)
    if L < 8:
        continue
    near_face = inside_frac(P, face_detail) > 0.5
    if L < 20 and not near_face:
        continue  # specks
    if inside_frac(P, eyes_dil) > 0.4:
        continue  # eyes are redrawn as vector shapes
    if L < 12 and inside_frac(P, eyes_near) > 0.5:
        continue
    r_raw = dist[np.clip(P[:, 1].astype(int), 0, H - 1), np.clip(P[:, 0].astype(int), 0, W - 1)]
    sig = 3.0
    Ps = np.stack([gaussian_filter1d(P[:, 0], sig, mode="nearest"), gaussian_filter1d(P[:, 1], sig, mode="nearest")], 1)
    Ps[0], Ps[-1] = P[0] * 0.5 + Ps[0] * 0.5, P[-1] * 0.5 + Ps[-1] * 0.5
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Ps, axis=0), axis=1))]
    n = max(4, int(d[-1] / 3.0))
    s = np.linspace(0, d[-1], n)
    Q = np.stack([np.interp(s, d, Ps[:, 0]), np.interp(s, d, Ps[:, 1])], 1)
    r = np.interp(s, d, median_filter(r_raw, size=11, mode="nearest"))
    outer = inside_frac(Q, edge_band) > 0.6
    if inside_frac(Q, hair_in) > 0.6:
        if L < 45:
            continue  # broken bits and islands
        r = np.clip(r * 0.6, 0.6, 1.5)
    elif inside_frac(Q, navy_in) > 0.7:
        folds.append((L, Q, np.clip(r * 0.8, 0.8, 1.8)))
        continue
    elif outer:
        r = np.clip(np.maximum(r, 2.4) * 1.15, 2.4, 4.2)
    else:
        r = np.clip(r * 0.9, 0.9, 2.6)
    # taper both ends over ~15 px (pen lift)
    t = np.minimum(s, s[-1] - s) / 15.0
    r = r * np.clip(0.25 + 0.75 * np.sqrt(np.clip(t, 0, 1)), 0, 1)
    line_strokes.append(S(Q, r, line_col(Q), tag="outer" if outer else "inner"))
folds.sort(key=lambda f: -f[0])
for L, Q, r in folds[:3]:
    if L < 60:
        continue
    s_ = np.linspace(0, 1, len(Q))
    rr = r * np.clip(0.2 + 0.8 * np.sin(np.pi * s_) ** 0.6, 0, 1)
    line_strokes.append(S(Q, rr, LINE_COL[1], tag="fold"))

# hair silhouette: one smooth stroke around the hair mass (inner edge sits on the skin, outer on the wall)
hair_mask = clean_mask((reg == 4) | hair_full, 0.7, 2000, 2000)
cnts, _ = cv2.findContours(hair_mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
for cn in cnts:
    if cv2.contourArea(cn) < 3000:
        continue
    P = smooth_contour(cn[:, 0, :], 0.7, 2.0)
    tang = np.roll(P, -1, 0) - np.roll(P, 1, 0)
    nrm = np.stack([tang[:, 1], -tang[:, 0]], 1)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    if cv2.contourArea(P.astype(np.float32)) < 0:
        nrm = -nrm
    shadow_side = np.clip(nrm[:, 0] * 0.7071 + nrm[:, 1] * 0.7071, -1, 1)  # +1 facing lower right
    rr = 2.0 + 1.0 * shadow_side
    rr = MODEL["lines"]["hair_silhouette_lit"] + (MODEL["lines"]["hair_silhouette_shadow"] - MODEL["lines"]["hair_silhouette_lit"]) * (shadow_side + 1) / 2
    line_strokes.append(S(P, rr, LINE_COL[4], cyclic=True, tag="hairline"))

# ================= eyes as clean vector shapes (clipped with raster masks at 3x, then smoothed)
def clip_shape(mask_a, mask_b, color, tag, sigma=1.0):
    return mask_fills(mask_a & mask_b, color, tag, min_area=4, sigma=sigma, edge=0.6)

eye_strokes = []
uhsv = cv2.cvtColor(up, cv2.COLOR_BGR2HSV)
uh, us, uv = uhsv[..., 0].astype(int), uhsv[..., 1].astype(int), uhsv[..., 2].astype(int)
EP = PAL["eye"]
EM = MODEL["eye"]
closed_strokes = []
DESIGN_EYES = {}
for k, e in EYES.items():
    ED = EM["design"][k]
    T = catmull(c3(ED["T"]), 60)
    thick = np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(ED["thick"])), ED["thick"]) * K
    T2 = T + np.stack([np.zeros(60), thick], 1)  # lash band bottom = top of the visible opening
    B = catmull(c3(ED["B"]), 60)
    opening = np.zeros((H, W), np.uint8)
    cv2.fillPoly(opening, [np.vstack([T2 - np.array([0, 1.0]), B[::-1]]).astype(np.int32)], 1)
    opening = opening.astype(bool)
    def F(mask, col, tag, sig=0.6, mn=4):
        return mask_fills(mask & opening, col, tag + k, min_area=mn, sigma=sig, edge=0.4)
    icx, icy = (ED["iris"][0] - X0) * K, (ED["iris"][1] - Y0) * K
    irx, iry = ED["iris"][2] * K, ED["iris"][3] * K
    def ell(cx, cy, rx, ry):
        m_ = np.zeros((H, W), np.uint8)
        cv2.ellipse(m_, (int(round(cx)), int(round(cy))), (int(round(rx)), int(round(ry))), 0, 0, 360, 1, -1)
        return m_.astype(bool)
    iris = ell(icx, icy, irx, iry)
    eye_strokes += F(np.ones((H, W), bool), hx(EP["white"]), "white")
    # lash shadow on the white: a band under the lash
    o_ = np.argsort(T2[:, 0])
    ty = np.interp(np.arange(W), T2[o_, 0], T2[o_, 1])[None, :].repeat(H, 0)
    eye_strokes += F(yy < ty + EM.get("lid_shadow_src", 1.6) * K, hx(EP["white_shadow"]), "whitesh")
    if ED.get("steps", 3) == 3:
        y0_, y1_ = icy - iry, icy + iry
        f1, f2 = EM["iris_steps"]
        eye_strokes += F(iris, hx(EP["iris_bottom"]), "irisb")
        eye_strokes += F(iris & (yy < y0_ + f2 * (y1_ - y0_)), hx(EP["iris_mid"]), "irism")
        eye_strokes += F(iris & (yy < y0_ + f1 * (y1_ - y0_)), hx(EP["iris_top"]), "irist")
        eye_strokes.append(S(ellipse((icx, icy), irx, iry, 48), 0.6, hx(EP["iris_top"]), cyclic=True, tag="irisrim" + k))
        eye_strokes[-1]["clip"] = True
    else:  # far eye: one dark iris shape
        eye_strokes += F(iris, hx(EP["iris_r_mid"]), "iris")
    eye_strokes += F(ell(icx + 0.05 * irx, icy + 0.05 * iry, irx * 0.42, iry * 0.48), hx(EP["pupil"]), "pupil")
    for cl in (EM["catchlights"] if ED.get("steps", 3) == 3 else EM["catchlights"][:1]):
        eye_strokes += F(ell(icx + cl["dx"] * irx, icy + cl["dy"] * iry, max(1.5, cl["r"] * irx), max(1.5, cl["r"] * irx)), hx(EP["catchlight"]), "light", sig=0.4, mn=2)
    # drop the iris rim stroke (it would draw outside the opening); the step fills carry the edge
    eye_strokes = [s_ for s_ in eye_strokes if not s_.get("clip")]
    # designed upper lash: thick tapered stroke, heavier at the outer end, small wing
    lr = 4.5
    lash_poly = np.vstack([T, T2[::-1]])
    eye_strokes.append(S(lash_poly, 0, hx(EP["lash"]), "fill", tag="lash" + k))
    eye_strokes.append(S(lash_poly, 0.9, hx(EP["lash"]), cyclic=True, tag="lashe" + k))
    n_ = len(T)
    cs = T[int(n_ * EM["crease_span"][0]):int(n_ * EM["crease_span"][1])] - np.array([0, EM["crease_offset_src"] * K])
    eye_strokes.append(S(cs, taper(len(cs), 0.8, 0.2), hx(EP["crease"]), tag="crease" + k))
    lo = B[int(n_ * EM["lower_lash_span"][0]):int(n_ * EM["lower_lash_span"][1])]
    eye_strokes.append(S(lo, taper(len(lo), 0.9, 0.2), hx(EP["lower_lash"]), tag="lower" + k))
    # closed-eye design: skin over the opening and one tapered, gently downward lash curve
    C = catmull(c3(e["C"]), 30)
    lidm = np.zeros((H, W), np.uint8)
    cv2.fillPoly(lidm, [np.vstack([T - np.array([0, 1.5 * K]), (B + np.array([0, 2.0 * K]))[::-1]]).astype(np.int32)], 1)
    closed_strokes += mask_fills(lidm.astype(bool), PAL_BASE["skin"], "lid" + k, min_area=10, sigma=1.0, edge=0.8)
    closed_strokes.append(S(C, taper(30, lr * 0.8, 0.5, power=0.8, bias=0.5), hx(EP["lash"]), tag="lashc" + k))
    DESIGN_EYES[k] = dict(T=T2, B=B, iris=(icx, icy, irx, iry))

# eyebrows: traced as filled shapes from the original's dark pixels inside a brow box
BROWS = {"L": [(718, 141.5), (740, 140.5), (762, 144), (762, 148.5), (740, 146), (718, 146.5)],
         "R": [(769, 150), (786, 145.5), (803, 142.5), (804, 150), (786, 153.5), (769, 156)]}
for k, poly in BROWS.items():
    bm = poly_mask(c3(poly)) & (uv < 70)
    bm = cv2.morphologyEx(bm.astype(np.uint8), cv2.MORPH_OPEN, disk(1)) > 0
    # designed brow: one tapered stroke along the traced brow's centre line, width from the trace
    cols = [x for x in range(W) if bm[:, x].any()]
    if len(cols) > 6:
        cy_ = np.array([np.nonzero(bm[:, x])[0].mean() for x in cols])
        th_ = np.array([np.ptp(np.nonzero(bm[:, x])[0]) + 1 for x in cols], float)
        cy_ = gaussian_filter1d(cy_, 3)
        P = np.stack([np.array(cols, float), cy_], 1)[::2]
        rmax = float(np.clip(np.median(th_) / 2, 2.5, 6.0))
        brow = S(P, taper(len(P), rmax, 0.5, power=0.5, bias=0.45 if k == "R" else 0.55), hx(PAL["brow"]["base"]), tag="brow" + k)
        eye_strokes.append(brow)
        closed_strokes.append(brow)

# ================= specs
# designed shorts stripe: on the outer (left) side seam, inset so the outline does not cover it
shorts_m = clean_mask(reg == REG["dark"], 1.5, 2000, 2000)
rows = [y for y in range(int(552 * K), int(742 * K), 6) if shorts_m[y].any()]
pts_ = []
for y in rows:
    xl = np.nonzero(shorts_m[y])[0].min()
    pts_.append((xl + MODEL["shorts"]["stripe_inset_src"] * K, y))
if len(pts_) > 4:
    P = np.array(pts_, float)
    P[:, 0] = gaussian_filter1d(P[:, 0], 2)
    line_strokes.append(S(P, taper(len(P), MODEL["shorts"]["stripe_r"] * K * 0.5 + 1.0, 1.2, power=0.2), hx(PAL["shorts"]["stripe"]), tag="stripe"))
stage1 = under + flats + line_strokes + eye_strokes
stage2 = under + flats + shades + line_strokes + eye_strokes
stage3 = under + flats + shades + line_strokes + closed_strokes  # closed-eye design for the sheet
for s_ in stage1 + stage2 + stage3:
    s_["layer"] = "line"

def spec(drawings, W_, H_, off, pct, out):
    fr = []
    for i, dr in enumerate(drawings):
        ss = [dict(s, pts=s["pts"] - np.array(off)) for s in dr]
        fr.append({"frame": i + 1, "strokes": to_json(ss)})
    return {"W": W_, "H": H_, "out": out, "transparent": True, "percent": pct, "frames": fr, "frame_end": len(fr)}

json.dump(spec([stage1, stage2, stage3], W, H, (0, 0), 150, OUT + "full_"), open(sys.argv[2], "w"))
import pickle; pickle.dump({"eyes": DESIGN_EYES, "eye_strokes": eye_strokes, "closed": closed_strokes}, open(OUT + "eyes.pkl", "wb"))
cv2.imwrite(OUT + "dbg_hero_E.png", hero.astype(np.uint8) * 255)
fx0, fy0 = (FACE[0] - X0) * K, (FACE[1] - Y0) * K
fw = (FACE[2] - FACE[0]) * K
json.dump(spec([stage1, stage2, stage3], fw, fw, (fx0, fy0), 300, OUT + "face_"), open(sys.argv[3], "w"))
print(f"chains {len(chains)} from {len(paths)} segments; strokes: lines {len(line_strokes)} flats {len(flats)} "
      f"shades {len(shades)} eyes {len(eye_strokes)}")
