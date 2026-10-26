# Hair in wind test v5 (Sourabh on v4: "much better, about 80%, but the flow looks very zigzag, make it smoother").
# Same two-layer method as v4 (fringe layer over the back hair, roots pinned, one wind, shared gust, dust/streaks),
# plus: adaptive holds (2 frames while the hair moves fast, 3 in calm, tip travel capped per drawing change), one
# coherent slow wave travelling across the head from the upwind side (no per-lock random phase), a quintic eased gust
# followed by the hair through a damped spring (eases out, settles with a slight overshoot), and a wider skin fill
# ring under the fringe so no pale strand edges stay behind on the forehead. Local only.
# Wind controls (Sourabh): every motion parameter comes from the wind SPEED and DIRECTION (table WIND_TABLE below,
# also in docs/research/hair-wind/README.md).
# Usage (repo root): .venv-parler/bin/python lab/hair-wind-test/wind_v5.py [--wind-speed breeze:steady]
#   [--wind-from right] [--dur 5] [--out NAME]
#   --wind-speed: breeze | steady | strong | storm | 0..1, or LOW:HIGH for a gust from LOW up to HIGH and back
#   --wind-from: right | left | degrees (0 = from picture right, 90 = from above, 180 = from picture left)
import sys, time, pathlib, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "lab/expression-test-v4"))
import compose_v4 as C                                   # base frame, k1 key, lamp/glint life, BOX

FPS, DUR, W_OUT, H_OUT = 30, 5.0, 1080, 1920
X0, Y0 = C.BOX[:2]; N = 512
WIND = np.array([-0.96, -0.28]); WIND /= np.linalg.norm(WIND)   # toward picture left, slightly up (x, y)
PERP = np.array([WIND[1], -WIND[0]])
A_TIP = 12.0              # outer tip wave, base px at full gust (x1.43 on the 1080 frame)
A_MASS = 4.0              # whole-mass lean, base px at full gust
THETA_FR = 0.64           # fringe swing at full gust, radians (tips about 30-45 px on the 1080 frame)
KAPPA = 2.4               # radians of lag from root to tip (C to S curves)
WIND_F = np.array([-0.95, -0.30]); WIND_F /= np.linalg.norm(WIND_F)  # the fringe lifts up and to the left
PERP_F = np.array([WIND_F[1], -WIND_F[0]])
FLUTTER_T = 2.2           # v5: seconds per flutter cycle (slower, longer waves)
WAVE_K = 0.8              # v5: phase delay per 100 px downwind of the upwind edge
CAP_PX = 7.0              # v5: max tip travel per drawing change, px on the 1080 frame
HAIR_LAG = 0.15           # s, hair answers the gust after the dust
BLINK_T = 3.45            # one blink (4 closed frames)
HOLDS = [3, 3, 4, 3, 3, 3, 4, 3, 3, 4, 3, 3]                     # drawing holds, frames at 30 fps

def img(p, size=N):
    return np.asarray(Image.open(p).convert("RGB").resize((size, size), Image.LANCZOS)).astype(np.float32)

def smoothstep(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

def smoother(x): x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)

# ---------- wind model: speed 0..1 -> every motion parameter (interpolated between the presets) ----------
PRESETS = {"breeze": 0.2, "steady": 0.45, "strong": 0.7, "storm": 0.95}
#            speed:   still  breeze steady strong storm
WIND_TABLE = dict(
    v=          [0.0,  0.2,   0.45,  0.7,   0.95],
    tip_px=     [3,    8,     16,    30,    48],     # back/outer tip travel at that speed, px on the 1080 frame
    mass_px=    [0,    0,     5,     12,    24],     # whole-mass lean, px on the 1080 frame
    fringe_rad= [0.10, 0.32,  0.72,  0.90,  1.05],   # fringe swing about the hairline, radians
    fringe_base=[0.05, 0.10,  0.45,  0.60,  0.80],   # fringe bend near the roots (low = only loose tips move)
    flutter_s=  [3.0,  2.6,   2.0,   1.2,   0.7],    # seconds per flutter cycle
    chop=       [0.04, 0.06,  0.12,  0.20,  0.30],   # sideways figure-eight flutter (choppiness)
    reach_px=   [40,   30,    12,    5,     0],      # motion starts this far (base px) from the roots
    hold_fast=  [3,    3,     2,     2,     1],      # frames per drawing while the hair moves fast
    hold_calm=  [3,    3,     3,     2,     2],      # frames per drawing in the lulls
    dust_n=     [30,   60,    120,   180,   260],    # dust motes in the air
    dust_speed= [0.3,  0.5,   0.8,   1.3,   1.9],    # dust speed factor
    streaks=    [0,    0,     6,     16,    30])     # anime wind streak lines
def wp(name, v): return float(np.interp(v, WIND_TABLE["v"], WIND_TABLE[name]))

def parse_speed(txt):
    def one(x): return PRESETS[x] if x in PRESETS else float(x)
    if ":" in txt: a, b = txt.split(":"); return one(a), one(b)
    v = one(txt); return 0.65 * v, v                                            # one preset = gusting around it

def parse_from(txt):
    a = {"right": 0.0, "left": 180.0}.get(txt)
    a = float(txt) if a is None else a
    r = np.radians(a); frm = np.array([np.cos(r), -np.sin(r)])                   # where the wind comes from (x right, y down)
    u = -frm + np.array([0, -0.29]) * abs(frm[0]); return u / np.linalg.norm(u)  # travel, slightly lifting

def set_wind(speed="breeze:steady", frm="right"):
    global V_LO, V_HI, WIND, PERP, WIND_F, PERP_F
    V_LO, V_HI = parse_speed(speed); WIND = parse_from(frm); PERP = np.array([WIND[1], -WIND[0]])
    WIND_F = WIND.copy(); PERP_F = PERP.copy(); _spring()


V_LO, V_HI = 0.2, 0.45
def gust_shape(t):
    """0..1, quintic eased: calm, builds (0.9-2.3 s), peak (2.3-2.9 s), eases (2.9-4.5 s), calm (scaled to DUR)."""
    k = DUR / 5.0; up = smoother((t - 0.9 * k) / (1.4 * k)); down = 1 - smoother((t - 2.9 * k) / (1.6 * k))
    return up * down
def gust(t):
    """Wind SPEED 0..1 at time t (what the dust sees): from V_LO up to V_HI and back."""
    return V_LO + (V_HI - V_LO) * gust_shape(t)

# the hair follows the wind through a damped spring: it lags, eases out and settles with a slight overshoot
_TS = np.linspace(-0.5, 8.0, 8501); _R = np.zeros_like(_TS)
def _spring(w0=2 * np.pi * 0.8, zeta=0.55):
    y, v = gust(_TS[0]), 0.0
    for i, t in enumerate(_TS):
        if i: dt = _TS[i] - _TS[i - 1]; a = w0 * w0 * (gust(t) - y) - 2 * zeta * w0 * v; v += a * dt; y += v * dt
        _R[i] = y
_spring()
def hair_amp(t): return float(np.interp(t, _TS, _R))                          # speed the hair feels (spring-followed)

# ---------- layers (all in the 512 head crop, base pixel scale) ----------
def build_layers():
    A = HERE / "art"
    o = img(A / "head.png"); P = img(A / "klein/plate-2.png")
    r, g, b = o[..., 0], o[..., 1], o[..., 2]; L = o.mean(2)
    green = np.zeros((N, N), bool)
    for n in ("matte-2", "matte-5"):
        m = img(A / f"klein/{n}.png"); green |= (m[..., 1] - np.maximum(m[..., 0], m[..., 2])) > 50
    green = nd.binary_dilation(green, iterations=8)
    # skull = bald head skin in the plate
    skin = (P[..., 0] > 150) & (P[..., 0] - P[..., 2] > 40) & (P[..., 1] > 100)
    lab, _ = nd.label(skin); skull = nd.binary_fill_holes(nd.binary_closing(lab == lab[150, 260], iterations=3))
    # core hair: inside the green matte, dark, and different from the bald plate
    hair = green & (L < 125) & (np.abs(o - P).mean(2) > 25)
    hair = nd.binary_closing(nd.binary_opening(hair, iterations=1), iterations=2)
    lab, n = nd.label(hair); sz = nd.sum(hair, lab, range(1, n + 1)); hair = np.isin(lab, 1 + np.nonzero(sz > 150)[0])
    hair = nd.binary_fill_holes(hair); hair[262:, :175] = False                  # sideburn behind the phone stays
    # grow into the outer spikes (neutral black over sky/roof) and the thin rim-lit strands top left
    out = ~nd.binary_erosion(skull, iterations=4)
    cand = (L < 78) & (np.abs(r - b) < 13) & out
    loc = np.zeros_like(cand); loc[:240, :] = True
    cand |= loc & nd.binary_dilation(hair, iterations=45) & out & (L < nd.median_filter(L, 11) - 14) & ((b - r) < 5)
    cand[330:] = False; cand[262:, :205] = False
    for _ in range(45): hair |= nd.binary_dilation(hair) & cand
    strands = loc & out & (L < nd.median_filter(L, 11) - 14) & ((b - r) < 5)
    hair |= strands & nd.binary_dilation(hair, iterations=6)                      # wisp tails with a gap to the mass
    # per-shot roto fix: the blurred roof/sky edge right of the crown spike is neutral dark and leaked in
    leak = np.zeros_like(hair); leak[128:166, 380:412] = True
    hair &= ~(leak & ~green)
    # warm highlights inside the mass belong to the hair (they must move with it)
    hair |= nd.binary_closing(hair, iterations=4) & (L < 120)
    holes = nd.binary_fill_holes(hair) & ~hair
    lab, n = nd.label(holes)
    for i in range(1, n + 1):
        h = lab == i
        if h.sum() < 60 or L[h].mean() < 95: hair |= h
    lab, n = nd.label(hair); sz = nd.sum(hair, lab, range(1, n + 1)); hair = lab == (1 + np.argmax(sz))
    hair |= nd.binary_dilation(hair, iterations=1) & (L < 150)                   # anti-aliased outline pixels move too
    hair_full = hair.copy()
    skin = (r > 170) & (r - b > 45) & (L > 150)                                    # v5: clearly skin only (edge pixels stay hair)
    hair &= ~skin                                                                # v3: skin gaps between bangs are not hair
    # v3: the left brow shows between the bangs; fit its centreline from its dark pieces and keep that band static
    yy0, xx0 = np.mgrid[0:N, 0:N]
    win = (L < 60) & (yy0 >= 228) & (yy0 <= 252) & (xx0 >= 184) & (xx0 <= 246)
    cols = [(x, np.median(np.nonzero(win[:, x])[0])) for x in range(184, 247) if win[:, x].sum() >= 3]
    if len(cols) > 8:
        cx_, cy_ = np.array(cols).T; co = np.polyfit(cx_, cy_, 1)
        band = (np.abs(yy0 - np.polyval(co, xx0)) <= 3) & (xx0 >= cx_.min()) & (xx0 <= cx_.max())
        dark = (L < 90).astype(np.float32)
        tall = nd.uniform_filter1d(dark, 15, axis=0) > 0.93                         # a strand crosses: long dark run
        brow_px = band & (L < 90) & ~tall
        hair &= ~brow_px
        brow_col = np.median(o[brow_px], 0) if brow_px.any() else np.array([30, 25, 22], np.float32)
    else:
        band = np.zeros((N, N), bool); brow_px = band; brow_col = np.array([30, 25, 22], np.float32)
    alpha = np.clip(nd.gaussian_filter(hair.astype(np.float32), 0.6) * 1.15, 0, 1)

    # weight: geodesic distance inside the hair from the roots (scalp cap above the forehead)
    bare = skull & ~hair
    top = np.nonzero(bare.any(1))[0].min()                                        # first visible forehead skin row
    roots = hair_full & nd.binary_erosion(skull, iterations=10); roots[top - 6:] = False
    dist = np.full((N, N), np.inf, np.float32); dist[roots] = 0; front = roots.copy(); seen = roots.copy()
    cross = nd.generate_binary_structure(2, 1)
    for k in range(1, 260):
        front = nd.binary_dilation(front, cross) & hair_full & ~seen
        if not front.any(): break
        dist[front] = k; seen |= front
    dist[~np.isfinite(dist)] = 0
    w_geo = smoothstep((dist - 6) / 60) ** 1.2
    w = w_geo.copy()
    k1 = C.Key("k1")
    eyes = nd.binary_dilation(k1.eye_ell > 0.3, iterations=10).astype(np.float32)
    eyeblur = np.clip(nd.gaussian_filter(eyes, 6) * 1.6, 0, 1)
    w *= 1 - eyeblur                                                             # side locks near the eyes stay still
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    # v2: the fringe (hair over the forehead, below the hairline) moves too, small: pinned at the hairline by the
    # geodesic weight, scaled so gust tips travel about 5.5 px base (about 8 px on the 1080 frame), half damped over eyes
    face_zone = nd.binary_dilation(skull, iterations=4) & (yy > top - 4)
    fringe = hair & face_zone
    eye_open = nd.binary_dilation(k1.eyes[1][..., 0] > 0.2, iterations=4).astype(np.float32)
    eye_core = np.clip(nd.gaussian_filter(eye_open, 3) * 1.5, 0, 1)
    w_f = w_geo * (1 - 0.85 * eye_core)                                          # fringe tips over the eye barely move
    w_mass = smoothstep((dist - 3) / 30)
    ear = (r > 150) & (r - b > 40) & ~nd.binary_dilation(skull, iterations=3) & (xx > 300) & (yy > 200) & (yy < 340)
    ear = nd.binary_dilation(ear, iterations=8).astype(np.float32)
    w *= 1 - np.clip(nd.gaussian_filter(ear, 6) * 1.6, 0, 1)                   # the lock in front of the ear stays (plate ear differs)
    phone = np.hypot(np.maximum(0, xx - 190), np.maximum(0, 240 - yy))          # 0 inside the phone corner (x<190, y>240)
    pin = smoothstep(phone / 40) * (1 - np.clip(nd.gaussian_filter(ear, 6) * 1.6, 0, 1))
    w_tip = np.where(fringe, 0, w) * pin; w_fr = np.where(fringe, w_f, 0) * pin
    w_mass = w_mass * pin * (1 - 0.6 * eyeblur * ~fringe)
    w = np.where(fringe, w_f, w) * pin
    for a_ in (w, w_tip, w_fr, w_mass): a_[~hair] = 0
    # extend the weight outward (tips move into the background) and soften it
    _, (iy, ix) = nd.distance_transform_edt(~hair, return_indices=True)
    w_ext = nd.gaussian_filter(w[iy, ix], 2.0)
    fr_ext = nd.gaussian_filter(fringe.astype(np.float32)[iy, ix], 1.5)
    # phase: upwind (right) side leads, plus a low-frequency random field so neighbouring locks differ
    rng = np.random.default_rng(3)
    noise = nd.gaussian_filter(rng.standard_normal((N, N)), 34); noise /= np.abs(noise).max()
    noise2 = nd.gaussian_filter(rng.standard_normal((N, N)), 22); noise2 /= np.abs(noise2).max()
    cx = np.nonzero(skull.any(0))[0].mean()
    phi = 1.3 * (xx - cx) / 150 + 0.6 * noise
    phi2 = 1.1 * noise2
    move = np.clip(nd.gaussian_filter(np.maximum(w, w_mass)[iy, ix], 2.0) * 4, 0, 1)   # where the plate may show
    # background behind the outer tips: filled from the original's own bokeh (normalized convolution); the klein
    # plate is used only inside the skull (forehead behind the bangs), where the original has no clean pixels
    known = ((~nd.binary_dilation(hair_full, iterations=3)) & ~nd.binary_dilation(skin, iterations=2)).astype(np.float32)
    fill = np.zeros_like(o)
    for sig in (24, 10, 4):                                                      # coarse to fine
        num = np.stack([nd.gaussian_filter(o[..., c] * known, sig) for c in range(3)], 2)
        den = nd.gaussian_filter(known, sig)[..., None]
        est = num / np.maximum(den, 1e-4); ok = den > 0.02
        fill = np.where(ok, est, fill)
    corner = np.zeros((N, N), np.float32); corner[:175, 340:] = 1                  # v3: klein plate outside the head,
    corner = nd.gaussian_filter(corner, 6)[..., None]                            # conv fill only at the roof edge corner
    P = P * (1 - corner) + fill * corner
    # v2: below the hairline nothing comes from the AI plate: gaps behind the fringe are the original's own
    # forehead skin extended inward (only warm skin pixels are sources, never eye, brow or line pixels)
    skin_known = (~nd.binary_dilation(hair, iterations=2)) & (r > 170) & (r - b > 45) & (L > 160) & face_zone
    sk = skin_known.astype(np.float32); sfill = np.zeros_like(o)
    for sig in (16, 6, 2.5):
        num = np.stack([nd.gaussian_filter(o[..., c] * sk, sig) for c in range(3)], 2)
        den = nd.gaussian_filter(sk, sig)[..., None]
        sfill = np.where(den > 0.02, num / np.maximum(den, 1e-4), sfill)
    fz = (nd.binary_erosion(skull, iterations=1) & (yy > top - 4))[..., None]    # v3: skin only inside the head
    P = np.where(fz, sfill, P)
    brow_fill = nd.binary_closing(brow_px, structure=np.ones((1, 21), bool)) | brow_px     # v4: join the real pieces
    bs = nd.gaussian_filter(brow_fill.astype(np.float32), 0.6)[..., None]          # the brow continues behind the fringe
    P = P * (1 - bs) + brow_col * bs
    return dict(o=o, P=P, hair=hair, alpha=alpha, w=w_ext, w_in=w, phi=phi, phi2=phi2, move=move, yy=yy, xx=xx,
                key=k1, roots=roots, face_zone=face_zone, fringe=fringe, eyes=eyes > 0, w_geo=w_geo, dist=dist,
                pin_b=(1 - eyeblur) * pin,
                w_tip=w_tip, w_fr=w_fr, w_mass=w_mass, fr_ext=fr_ext, idx=(iy, ix)) | v4_layers(
                hair, fringe, skull, top, eye_core, phone, xx, yy, L, brow_px)

def v4_layers(hair, fringe, skull, top, eye_core, phone, xx, yy, L_, brow_px=None):
    """v4: split masks, nearest-pixel indices per layer, smooth fringe length coordinate, lock sectors for the back."""
    # v4: the fringe is only the hair over the forehead columns (outer brow ends), inside the head; side locks are back
    ey = np.nonzero(eye_core.max(1) > 0.5)[0]; ex = np.nonzero(eye_core.max(0) > 0.5)[0]
    whites = nd.binary_opening((eye_core > 0.5) & (L_ > 185), iterations=1)        # eye whites: two separate eyes
    lab_, n_ = nd.label(nd.binary_dilation(whites, iterations=3))
    comps = sorted([np.nonzero(lab_ == i)[1] for i in range(1, n_ + 1) if (lab_ == i).sum() > 30], key=lambda c: c.mean())
    x_split = comps[-1].min() - 6 if len(comps) >= 2 else ex.max()                # inner corner of the right eye
    fringe = fringe & (xx >= ex.min() - 6) & (xx <= x_split) & nd.binary_erosion(skull, iterations=2) & (yy < ey.max())
    # v5: thin strand tips that fell outside the mask join the fringe (else they stay behind when it moves)
    tipc = (L_ < 135) & ~hair & skull & ~nd.binary_dilation(whites, iterations=11)   # real eyes + lash line, not the blink blob
    if brow_px is not None: tipc &= ~nd.binary_dilation(brow_px, iterations=1)
    for _ in range(10): fringe = fringe | (nd.binary_dilation(fringe) & tipc)
    hair = hair | fringe
    back = hair & ~fringe
    _, ib = nd.distance_transform_edt(~back, return_indices=True)
    _, ifr = nd.distance_transform_edt(~fringe, return_indices=True)
    f_len = max(ey.min() + 15 - top, 40)  # hairline to just below the eye top
    s_f = np.clip((yy - (top - 6)) / f_len, 0, 1)                                 # 0 at the hairline, 1 at the tips
    eye_soft = np.clip(nd.gaussian_filter(eye_core, 4) * 1.2, 0, 1)
    pin_f = (1 - 0.6 * eye_soft) * smoothstep(phone / 40)
    pin_f = pin_f * smoothstep((x_split - xx) / 30) * smoothstep((ey.max() + 10 - yy) / 40)   # still where it meets the back layer
    # back: 9 angular sectors around the skull centre, each with its own phase and amplitude, blended softly
    sy_, sx_ = np.nonzero(skull); cy, cx = sy_.mean(), sx_.mean()
    ang = np.arctan2(yy - cy, xx - cx); sec = ((ang + np.pi) / (2 * np.pi) * 9).astype(int) % 9
    rng_ = np.random.default_rng(5); am = rng_.uniform(0.85, 1.1, 9)
    hx = np.nonzero(hair.any(0))[0]; x_up = hx.max()                             # upwind edge (picture right)
    sec_phase = -WAVE_K * (x_up - xx) / 100.0                                     # v5: one wave from the upwind side
    sec_amp = nd.gaussian_filter(am[sec], 12)
    a_back = np.clip(nd.gaussian_filter(back.astype(np.float32), 0.6) * 1.15, 0, 1)
    a_fr = np.clip(nd.gaussian_filter(fringe.astype(np.float32), 0.6) * 1.15, 0, 1)
    r_f = np.clip(yy - (top - 6), 0, None)
    holes = nd.binary_fill_holes(hair) & ~hair                                     # gaps inside the hair keep the original
    ring = nd.binary_dilation(fringe, iterations=2) & ~holes & ~nd.binary_dilation(eye_core > 0.5, iterations=1)
    ring = np.maximum(np.clip(nd.gaussian_filter(ring.astype(np.float32), 0.6) * 1.2, 0, 1),
                      np.clip(nd.gaussian_filter(hair.astype(np.float32), 0.6) * 1.15, 0, 1))
    return dict(hair=hair, ring=ring, fringe=fringe, back=back, ib=ib, ifr=ifr, s_f=s_f, r_f=r_f, pin_f=pin_f, sec_phase=sec_phase, sec_amp=sec_amp,
                a_back=a_back, a_fr=a_fr, xc=cx)

def wave_phase(Ly):
    """One coherent wave starting at the upwind edge of the hair (depends on the wind direction)."""
    key = tuple(np.round(WIND, 3))
    if Ly.get("_wave_key") != key:
        proj = Ly["xx"] * WIND[0] + Ly["yy"] * WIND[1]
        Ly["_wave"] = -WAVE_K * (proj - proj[Ly["hair"]].min()) / 100.0; Ly["_wave_key"] = key
    return Ly["_wave"]

def hair_draw(Ly, t):
    """Two displacement fields (back, fringe); all amounts from the speed the hair feels at t."""
    sc = 1344 / H_OUT                                                            # 1080-frame px -> base px
    ts = np.linspace(0, max(t, 0), 300)
    Phi = 2 * np.pi * np.trapezoid([1.0 / wp("flutter_s", max(hair_amp(x), 0)) for x in ts], ts) if t > 0 else 0.0
    v = max(hair_amp(t), 0.0); wave = wave_phase(Ly)
    reach = wp("reach_px", v); chop = wp("chop", v)
    # back: one coherent travelling wave, tips (reach depends on speed) + a whole-mass lean
    w_tip = smoothstep((Ly["dist"] - reach) / 55) ** 1.2 * Ly["pin_b"]
    w_mass = smoothstep((Ly["dist"] - 0.3 * reach) / 30) * Ly["pin_b"]
    th = Phi + wave - KAPPA * Ly["w_geo"]
    lean = 0.65 + 0.35 * np.sin(th); side = chop * np.sin(2 * th + 0.6)
    tb = wp("tip_px", v) * sc * w_tip * Ly["sec_amp"]; mb = wp("mass_px", v) * sc * w_mass
    bx = tb * (WIND[0] * lean + PERP[0] * side) + mb * WIND[0]
    by = tb * (WIND[1] * lean + PERP[1] * side) + mb * WIND[1]
    back = Ly["back"]; bx[~back] = 0; by[~back] = 0
    iy, ix = Ly["ib"]; bx = nd.gaussian_filter(bx[iy, ix], 3.0); by = nd.gaussian_filter(by[iy, ix], 3.0)
    # fringe: swing about the hairline toward the downwind side; low speed bends only the loose tips
    s = Ly["s_f"]; r = Ly["r_f"]; thf = Phi - 1.2 * s + wave
    leanf = 0.78 + 0.22 * np.sin(thf); base = wp("fringe_base", v)
    ang = wp("fringe_rad", v) * leanf * (base + (1 - base) * s ** 1.3) * Ly["pin_f"]
    side_x = np.sign(WIND[0]) if abs(WIND[0]) > 0.2 else 0.0
    fx = side_x * r * np.sin(ang) + chop * 0.3 * r * np.sin(ang) * np.sin(2 * thf) * PERP[0]
    fy = -r * (1 - np.cos(ang)) + 0.43 * WIND[1] * r * np.sin(ang)               # arc keeps strand length; slight lift
    fr = Ly["fringe"]; fx[~fr] = 0; fy[~fr] = 0
    iy, ix = Ly["ifr"]; fx = nd.gaussian_filter(fx[iy, ix], 4.0); fy = nd.gaussian_filter(fy[iy, ix], 4.0)
    return (by, bx), (fy, fx)

def hair_draw_v3(Ly, t):
    """Displacement field (dy, dx) of the hair at drawing time t: tip wave + whole-mass lean + fringe lift."""
    tt = t - HAIR_LAG
    ts = np.linspace(0, max(tt, 0), 200)
    Phi = 2 * np.pi * np.trapezoid((0.8 + 0.6 * gust(ts)) / 1.3, ts) if tt > 0 else 0.0
    Phi2 = 2 * np.pi * np.trapezoid((0.8 + 0.6 * gust(ts)) / 0.9, ts) if tt > 0 else 0.0
    W = gust(tt)
    th = Phi + Ly["phi"] - KAPPA * Ly["w_geo"]; th2 = Phi2 + Ly["phi2"] - KAPPA * Ly["w_geo"]
    lean = 0.6 + 0.3 * np.sin(th) + 0.1 * np.sin(th2)                            # never below 0.2: no ping-pong
    side = 0.22 * np.sin(2 * th + 0.6)                                            # figure-eight tip path
    mass = A_MASS * W * Ly["w_mass"] * (0.8 + 0.2 * np.sin(0.6 * Phi + 0.5 * Ly["phi"]))
    t_ = A_TIP * W * Ly["w_tip"]; f_ = A_FR * W * Ly["w_fr"]
    thf = Phi + 0.3 * Ly["phi"] - 1.0 * Ly["w_geo"]                               # fringe: stiffer lift, little lag
    leanf = 0.6 + 0.3 * np.sin(thf) + 0.1 * np.sin(th2); sidef = 0.12 * np.sin(2 * thf + 0.6)
    dx = t_ * (WIND[0] * lean + PERP[0] * side) + f_ * (WIND_F[0] * leanf + PERP_F[0] * sidef)
    dy = t_ * (WIND[1] * lean + PERP[1] * side) + f_ * (WIND_F[1] * leanf + PERP_F[1] * sidef)
    fr = Ly["fringe"]
    dx += mass * np.where(fr, 0.3 * WIND_F[0], WIND[0]); dy += mass * np.where(fr, 0.3 * WIND_F[1], WIND[1])
    hair = Ly["hair"]; dx[~hair] = 0; dy[~hair] = 0
    iy, ix = Ly["idx"]                                                            # extend outward, soften
    return nd.gaussian_filter(dy[iy, ix], 3.0), nd.gaussian_filter(dx[iy, ix], 3.0)

def head_frame(Ly, F, t, still=False):
    """v4: fill, then the back hair layer, then the fringe layer on top (each warped by its own field)."""
    m = np.clip(nd.gaussian_filter(nd.binary_dilation(Ly["hair"], iterations=3).astype(np.float32), 1), 0, 1) * Ly["move"]
    m = np.where(Ly["face_zone"], Ly["ring"], m)                                  # face: hair + 2 px ring (no pale edges)
    U = F * (1 - m[..., None]) + Ly["P"] * m[..., None]
    if still: return F
    (by, bx), (fy, fx) = hair_draw(Ly, t)
    out = U
    for a0, dy, dx in ((Ly["a_back"], by, bx), (Ly["a_fr"], fy, fx)):
        pre = np.concatenate([F * a0[..., None], a0[..., None]], 2)
        qy, qx = Ly["yy"] - dy, Ly["xx"] - dx                                        # src = p - D(p - D(p))
        dy2 = nd.map_coordinates(dy, [qy, qx], order=1, mode="nearest"); dx2 = nd.map_coordinates(dx, [qy, qx], order=1, mode="nearest")
        wp = np.stack([nd.map_coordinates(pre[..., c], [Ly["yy"] - dy2, Ly["xx"] - dx2], order=3, mode="nearest")
                       for c in range(4)], 2)
        a = np.clip(wp[..., 3:], 0, 1); out = out * (1 - a) + np.clip(wp[..., :3], 0, 255)
    return out

# ---------- wind dust (same W as the hair, on 2s) ----------
rng = np.random.default_rng(11)
DUST = [dict(x=rng.uniform(0, 900), y=rng.uniform(20, 900), sp=rng.uniform(0.7, 1.3), r=rng.uniform(0.9, 2.2),
             a=rng.uniform(0.55, 1.0), ph=rng.uniform(0, 6.3), fall=rng.uniform(-4, 10)) for _ in range(260)]
STREAKS = [dict(x=rng.uniform(0, 1000), y=rng.uniform(40, 950), ln=rng.uniform(70, 160), sp=rng.uniform(1.4, 2.2),
                a=rng.uniform(0.25, 0.5), ph=rng.uniform(0, 6.3), amp=rng.uniform(3, 9)) for _ in range(30)]

def dust_offset(t):
    ts = np.linspace(0, t, 300); return np.trapezoid([60 + 480 * wp("dust_speed", gust(x)) for x in ts], ts) if t > 0 else 0.0

def draw_dust(fr, t, body):
    """Dust and streaks travel along the wind; how many and how fast comes from the wind speed now."""
    open_ = 1 - np.clip(body[..., 0] * 1.5, 0, 1)
    v = gust(t); travel = dust_offset(t); vel = 60 + 480 * wp("dust_speed", v)
    n_d = int(wp("dust_n", v)); n_s = int(round(wp("streaks", v)))
    add = np.zeros_like(fr)
    for d in DUST[:n_d]:
        x = (d["x"] + WIND[0] * travel * d["sp"]) % 940 - 90
        y = (d["y"] + WIND[1] * travel * d["sp"] + d["fall"] * t + 7 * np.sin(t * 2.3 + d["ph"])) % 1000
        xi, yi = int(np.clip(x, 0, 767)), int(np.clip(y, 0, 1343))
        lit = 0.4 + 0.6 * C.CONE[yi, xi]
        a = d["a"] * lit * open_[yi, xi]
        if a < 0.02: continue
        col = (255, 232, 190) if C.CONE[yi, xi] > 0.25 else (200, 205, 220)
        C.splat(add, x, y, d["r"], col, a)
        if vel * d["sp"] > 330:                                                     # motion trail when fast
            for k in (1, 2, 3):
                C.splat(add, x - WIND[0] * 3 * k, y - WIND[1] * 3 * k, d["r"] * (1 - 0.2 * k), col, a * (0.6 - 0.15 * k))
    for s_ in STREAKS[:n_s]:                                                        # anime wind streaks along the wind
        x0 = (s_["x"] + WIND[0] * travel * s_["sp"]) % 1100 - 160; y0 = s_["y"]
        n_ = int(s_["ln"] / 2)
        for k in range(n_):
            u_ = k / n_
            x = x0 + WIND[0] * s_["ln"] * u_ + PERP[0] * s_["amp"] * np.sin(u_ * 3.2 + s_["ph"] + t * 2)
            y = y0 + WIND[1] * s_["ln"] * u_ + PERP[1] * s_["amp"] * np.sin(u_ * 3.2 + s_["ph"] + t * 2)
            xi, yi = int(np.clip(x, 0, 767)), int(np.clip(y, 0, 1343))
            a = s_["a"] * np.sin(np.pi * u_) * open_[yi, xi]
            if a > 0.01: C.splat(add, x, y, 0.9, (235, 242, 255), a)
    return fr + add

# ---------- render ----------
def schedule(n):
    """Frame -> drawing time (start of its hold)."""
    out, i, k = [], 0, 0
    while i < n:
        h = HOLDS[k % len(HOLDS)]; out += [i / FPS] * h; i += h; k += 1
    return out[:n]

def to_out(fr):
    sc = H_OUT / 1344; im = Image.fromarray(fr.clip(0, 255).astype(np.uint8))
    im = im.resize((round(768 * sc), H_OUT), Image.LANCZOS); l = (im.width - W_OUT) // 2
    return im.crop((l, 0, l + W_OUT, H_OUT))

def tip_sets(Ly):
    fr = Ly["fringe"] & (Ly["s_f"] > 0.75) & (Ly["pin_f"] > 0.5)
    bk = Ly["back"] & (Ly["w_geo"] > 0.8)
    return fr, bk

def adaptive_schedule(Ly, n):
    """v5: a new drawing when the tips have moved CAP_PX since the last one, or after 2 frames (moving) / 3 (calm)."""
    fr, bk = tip_sets(Ly); D = []
    for i in range(n):
        (by, bx), (fy, fx) = hair_draw(Ly, i / FPS)
        D.append(np.concatenate([np.stack([fy[fr], fx[fr]], 1), np.stack([by[bk], bx[bk]], 1)]) * (H_OUT / 1344))
    sched, last, held = [0.0], D[0], 1
    for i in range(1, n):
        step = np.hypot(*(D[i] - last).T).max(); speed = np.hypot(*(D[i] - D[i - 1]).T).max()
        vv = max(hair_amp(i / FPS), 0)
        hold = int(wp("hold_fast", vv)) if speed > 1.2 else int(round(wp("hold_calm", vv)))
        if held >= hold or step > CAP_PX:
            sched.append(i / FPS); last = D[i]; held = 1
        else:
            sched.append(sched[-1]); held += 1
    return sched

def main():
    args = sys.argv[1:]; smooth = "--smooth" in args
    def opt(k, d): return args[args.index(k) + 1] if k in args else d
    global DUR
    DUR = float(opt("--dur", "5")); set_wind(opt("--wind-speed", "breeze:steady"), opt("--wind-from", "right"))
    tag = opt("--out", "")
    print(f"wind {V_LO:.2f}->{V_HI:.2f}, travel {np.round(WIND, 2)}, {DUR} s")
    only = None
    if "--frames" in args: only = [int(x) for x in args[args.index("--frames") + 1].split(",")]
    t0 = time.time(); Ly = build_layers(); print(f"layers {time.time() - t0:.1f}s, hair px {int(Ly['hair'].sum())}")
    key = Ly["key"]
    full, body = key.frame(None, False, 0); fullb, _ = key.frame(None, True, 0)
    n = int(DUR * FPS); sched = list(np.arange(n) / FPS) if smooth else adaptive_schedule(Ly, n)
    name = ("hair-wind-test-v5" + (f"-{tag}" if tag else "")) + ("-smooth" if smooth else "")
    suffix = "v5" + (f"-{tag}" if tag else "")
    globals()["SCHED"] = sched
    out_dir = HERE / "out"; out_dir.mkdir(exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    cache = {}; drawings = []
    for i in (only or range(n)):
        t = i / FPS; td = sched[i]
        blink = -2 <= int(round((t - BLINK_T) * FPS)) < 2
        F = (fullb if blink else full)[Y0:Y0 + N, X0:X0 + N]
        ck = (td, blink)
        if ck not in cache:
            cache = {ck: head_frame(Ly, F, td)}
            if not blink and (not drawings or drawings[-1][0] != td): drawings.append((td, cache[ck]))
        fr = (fullb if blink else full).copy(); fr[Y0:Y0 + N, X0:X0 + N] = cache[ck]
        tdust = np.floor(t * 15) / 15                                              # effects on 2s
        fr = lamp_life(fr, t, body)
        fr = draw_dust(fr, tdust, body)
        to_out(fr).save(tmp / f"{i:05d}.png")
    print(f"frames {time.time() - t0:.1f}s")
    if only: print("frames in", tmp); return
    mp4 = out_dir / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "%05d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", str(mp4)], check=True)
    if smooth: print("wrote", mp4); return
    # contact sheet: every drawing, head region of the output frame
    thumbs = []
    for k, (td, h) in enumerate(drawings):
        fr = full.copy(); fr[Y0:Y0 + N, X0:X0 + N] = h
        crop = to_out(fr).crop((220, 110, 880, 660)).resize((300, 250), Image.LANCZOS)
        ImageDraw.Draw(crop).text((6, 4), f"{k + 1} t={td:.2f}", fill=(255, 80, 80))
        thumbs.append(crop)
    cols = 8; rows = (len(thumbs) + cols - 1) // cols; sheet = Image.new("RGB", (cols * 300, rows * 250), (20, 20, 20))
    for k, th in enumerate(thumbs): sheet.paste(th, ((k % cols) * 300, (k // cols) * 250))
    sheet.save(out_dir / f"drawings-sheet-{suffix}.png")
    # strip: 12 consecutive drawings around the gust peak (smoothness check)
    tp = max((td for td, _ in drawings), key=hair_amp); kp = [td for td, _ in drawings].index(tp)
    k0 = max(0, min(kp - 8, len(drawings) - 12)); strip = Image.new("RGB", (6 * 360, 2 * 300), (20, 20, 20))
    for j, (td, h) in enumerate(drawings[k0:k0 + 12]):
        fr = full.copy(); fr[Y0:Y0 + N, X0:X0 + N] = h
        c = to_out(fr).crop((220, 110, 880, 660)).resize((360, 300), Image.LANCZOS)
        ImageDraw.Draw(c).text((6, 4), f"{k0 + j + 1} t={td:.2f}", fill=(255, 80, 80)); strip.paste(c, ((j % 6) * 360, (j // 6) * 300))
    strip.save(out_dir / f"strip-{suffix}.png")
    # changed-pixel map: max change of every output frame vs the first, white = changed (> 8 levels)
    ref = np.asarray(Image.open(tmp / "00000.png")).astype(np.float32); mx = np.zeros(ref.shape[:2], np.float32)
    for i in range(n):
        if abs(i / FPS - BLINK_T) < 0.2: continue                                 # the blink is expected change
        mx = np.maximum(mx, np.abs(np.asarray(Image.open(tmp / f"{i:05d}.png")).astype(np.float32) - ref).max(2))
    np.save(out_dir / "changed.npy", mx)
    # character only (no dust, no lamp life): every drawing vs the untouched k1 frame
    base_out = np.asarray(to_out(full)).astype(np.float32); mh = np.zeros_like(mx)
    for td, h in drawings:
        fr = full.copy(); fr[Y0:Y0 + N, X0:X0 + N] = h
        mh = np.maximum(mh, np.abs(np.asarray(to_out(fr)).astype(np.float32) - base_out).max(2))
    np.save(out_dir / "changed-hair.npy", mh)
    panels = []
    for m in (mh, mx):
        vis = base_out * 0.35; vis[m > 8] = [255, 255, 255]; vis[(m > 3) & (m <= 8)] = [255, 120, 0]
        panels.append(Image.fromarray(vis.astype(np.uint8)))
    pm = Image.new("RGB", (W_OUT * 2 + 20, H_OUT), (255, 255, 255)); pm.paste(panels[0], (0, 0)); pm.paste(panels[1], (W_OUT + 20, 0))
    d = ImageDraw.Draw(pm); d.text((20, 20), "character only (hair layer)", fill=(255, 255, 0)); d.text((W_OUT + 40, 20), "full frame (dust, lamp flicker, glints)", fill=(255, 255, 0))
    pm.save(out_dir / f"changed-pixels-{suffix}.png")
    # calm vs peak: side by side at normal size, and the numbers
    calm = np.asarray(Image.open(tmp / "00006.png")).astype(np.float32)
    pk = max(range(n), key=lambda i: hair_amp(i / FPS)); peak = np.asarray(Image.open(tmp / f"{pk:05d}.png")).astype(np.float32)
    print("calm vs peak changed px (>8):", int((np.abs(calm - peak).max(2) > 8).sum()), "peak frame", pk)
    sb = Image.new("RGB", (W_OUT * 2 + 20, H_OUT), (255, 255, 255)); sb.paste(Image.open(tmp / "00006.png"), (0, 0))
    sb.paste(Image.open(tmp / f"{pk:05d}.png"), (W_OUT + 20, 0)); sb.save(out_dir / f"calm-vs-peak-{suffix}.png")
    print(f"wrote {mp4}, {len(drawings)} drawings, total {time.time() - t0:.1f}s")

def lamp_life(fr, t, body):
    """Lamp flicker and window glints from v4, without the old motes and moths (the wind dust replaces them)."""
    m, mo = C.MOTES, C.MOTHS; C.MOTES, C.MOTHS = [], []
    try: return C.life(fr, t, body)
    finally: C.MOTES, C.MOTHS = m, mo

if __name__ == "__main__":
    main()
