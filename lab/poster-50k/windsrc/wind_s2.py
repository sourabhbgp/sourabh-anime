# Hair wind for S2 (adapted from lab/hair-wind-test/wind_v5.py): local mask, held drawings, PNG sequence.
# usage: python wind_s2.py [--wind-speed 0.35] [--out DIR] [--frames 0,10,..]  (hair_gain via --gain)
import sys, pathlib, numpy as np
from PIL import Image
from scipy import ndimage as nd
ROOT = pathlib.Path('/Users/sourabh/Desktop/sourabh-anime/lab/poster-50k')
X0, Y0, X1, Y1 = 380, 300, 720, 640
SRC = np.asarray(Image.open(ROOT / 'S2.png').convert('RGB'))
H_FULL, W_FULL = SRC.shape[:2]
o = SRC[Y0:Y1, X0:X1].astype(np.float32); r, g, b = o[..., 0], o[..., 1], o[..., 2]; L = o.mean(2)
N = o.shape[0]
yy, xx = np.mgrid[0:N, 0:N].astype(np.float32); xf, yf = xx + X0, yy + Y0
FPS, DUR = 30, 8.0
CAP_PX = 6.0; KAPPA = 2.4; WAVE_K = 0.8
def smoothstep(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def smoother(x): x = np.clip(x, 0, 1); return x ** 3 * (x * (6 * x - 15) + 10)
def ell(cx, cy, rx, ry): return (((xf - cx) / rx) ** 2 + ((yf - cy) / ry) ** 2) <= 1

WIND_TABLE = dict(
    v=[0.0, 0.2, 0.45, 0.7, 0.95], tip_px=[3, 8, 16, 30, 48], mass_px=[0, 0, 5, 12, 24],
    fringe_rad=[0.10, 0.32, 0.72, 0.90, 1.05], fringe_base=[0.05, 0.10, 0.45, 0.60, 0.80],
    flutter_s=[3.0, 2.6, 2.0, 1.2, 0.7], chop=[0.04, 0.06, 0.12, 0.20, 0.30], reach_px=[40, 30, 12, 5, 0],
    hold_fast=[3, 3, 2, 2, 1], hold_calm=[3, 3, 3, 2, 2])
def wp(n, v): return float(np.interp(v, WIND_TABLE['v'], WIND_TABLE[n]))

V_HI = 0.35; V_LO = 0.0; GAIN = 1.0; FG = 1.7
WIND = np.array([-1.0, -0.29]); WIND /= np.linalg.norm(WIND); PERP = np.array([WIND[1], -WIND[0]])

def bump(t, a, b_, c, d): return smoother((t - a) / (b_ - a)) * (1 - smoother((t - c) / (d - c)))
def gust_shape(t): return min(1.0, bump(t, 0.5, 2.0, 2.8, 4.4) + 0.8 * bump(t, 4.8, 5.8, 6.1, 7.4))
def gust(t): return V_LO + (V_HI - V_LO) * gust_shape(t)
_TS = np.linspace(-0.5, 8.5, 9001); _R = np.zeros_like(_TS)
def _spring(w0=2 * np.pi * 0.8, zeta=0.55):
    y, v = gust(_TS[0]), 0.0
    for i, t in enumerate(_TS):
        if i: dt = _TS[i] - _TS[i - 1]; a = w0 * w0 * (gust(t) - y) - 2 * zeta * w0 * v; v += a * dt; y += v * dt
        _R[i] = y
_spring()
def hair_amp(t): return float(np.interp(t, _TS, _R))

# ---------------- masks ----------------
PROT_EYE = ell(495, 497, 32, 26) | ell(562, 512, 30, 18) | ell(567, 492, 32, 13)
PROT_EAR = ell(448, 502, 20, 24) | ell(596, 536, 20, 26)
PROT = PROT_EYE | PROT_EAR
def build():
    skin = (r > 120) & (r - b > 35); bgc = (b - r) > 18
    cand = (L < 78) & ((b - r) < 16) & (yf < 570) & (yf >= 346) & ~PROT_EYE
    lab, n = nd.label(cand); hair = lab == lab[380 - Y0, 520 - X0]
    hair = nd.binary_fill_holes(hair) & ~PROT & ~skin
    # orange rim-light pixels on the outer edge belong to the hair
    rimc = (r - b > 25) & (L > 60) & ((yf < 458) | ((xf < 440) & (yf < 485)) | ((xf > 640) & (yf < 480)))
    for _ in range(3): hair |= nd.binary_dilation(hair) & rimc
    hair = nd.binary_opening(hair, iterations=1) | (hair & nd.binary_dilation(nd.binary_opening(hair, iterations=1), iterations=3))
    lab, n = nd.label(hair); sz = nd.sum(hair, lab, range(1, n + 1)); hair = lab == (1 + np.argmax(sz))
    # fill plate: skin sources vs background sources, chosen by the nearest known pixel
    hd = nd.binary_dilation(hair, iterations=3)
    skin_src = skin & ~hd & ~nd.binary_dilation(PROT_EYE, iterations=2)
    bg_src = bgc & ~hd & ~nd.binary_dilation(skin, iterations=2) & ~nd.binary_dilation(PROT, iterations=5)
    def fill(src):
        s = src.astype(np.float32); out = np.zeros_like(o)
        for sig in (24, 10, 4):
            num = np.stack([nd.gaussian_filter(o[..., c] * s, sig) for c in range(3)], 2)
            den = nd.gaussian_filter(s, sig)[..., None]
            out = np.where(den > 0.02, num / np.maximum(den, 1e-4), out)
        return out
    Pskin, Pbg = fill(skin_src), fill(bg_src)
    _, (iy, ix) = nd.distance_transform_edt(~(skin_src | bg_src), return_indices=True)
    nearskin = nd.gaussian_filter(skin_src[iy, ix].astype(np.float32), 2.0)[..., None]
    P = Pskin * nearskin + Pbg * (1 - nearskin)
    # geodesic distance from the hair core (roots) through the hair
    core = nd.binary_erosion(hair, iterations=14)
    if not core.any(): core = nd.binary_erosion(hair, iterations=8)
    dist = np.full((N, N), np.inf, np.float32); dist[core] = 0; front = core.copy(); seen = core.copy()
    cross = nd.generate_binary_structure(2, 1)
    for k in range(1, 300):
        front = nd.binary_dilation(front, cross) & hair & ~seen
        if not front.any(): break
        dist[front] = k; seen |= front
    dist[~np.isfinite(dist)] = 0
    w_geo = smoothstep(dist / 60.0) ** 1.2
    # pins: eyes/brows/ears soft, lower side hair by y
    soft = lambda m, s: np.clip(nd.gaussian_filter(nd.binary_dilation(m, iterations=6).astype(np.float32), s) * 1.5, 0, 1)
    eyepin = soft(PROT_EYE, 7); earpin = soft(PROT_EAR, 6)
    ypin = smoothstep((515 - yf) / 40)
    # fringe = forehead hair below the hairline in the forehead columns
    fringe = hair & (yf >= 452) & (xf >= 470) & (xf <= 604)
    back = hair & ~fringe
    ib = nd.distance_transform_edt(~back, return_indices=True)[1]
    ifr = nd.distance_transform_edt(~fringe, return_indices=True)[1]
    pin_b = (1 - earpin) * ypin * (1 - 0.7 * eyepin)
    pin_f = (1 - 0.8 * eyepin) * (1 - earpin) * smoothstep((604 - xf) / 25)
    HY = 450.0
    s_f = np.clip((yf - HY) / 40.0, 0, 1); r_f = np.clip(yf - HY, 0, None)
    proj = xf * WIND[0] + yf * WIND[1]; wave = -WAVE_K * (proj - proj[hair].min()) / 100.0
    rng = np.random.default_rng(5)
    sec_amp = nd.gaussian_filter(rng.uniform(0.85, 1.1, (N, N)), 25); sec_amp = 0.85 + 0.25 * (sec_amp - sec_amp.min()) / np.ptp(sec_amp)
    sm = lambda m: np.clip(nd.gaussian_filter(m.astype(np.float32), 0.6) * 1.15, 0, 1)
    ring = nd.binary_dilation(hair, iterations=2) & ~PROT
    return dict(hair=hair, back=back, fringe=fringe, P=P, dist=dist, w_geo=w_geo, ib=ib, ifr=ifr, pin_b=pin_b, pin_f=pin_f,
                s_f=s_f, r_f=r_f, wave=wave, sec_amp=sec_amp, a_back=sm(back), a_fr=sm(fringe),
                m=np.clip(nd.gaussian_filter(ring.astype(np.float32), 0.7) * 1.2, 0, 1), prot=PROT,
                allow=nd.binary_dilation(hair, iterations=40) & ~PROT)

def hair_draw(Ly, t):
    ts = np.linspace(0, max(t, 0), 300)
    Phi = 2 * np.pi * np.trapezoid([1.0 / wp('flutter_s', max(hair_amp(x), 0)) for x in ts], ts) if t > 0 else 0.0
    v = max(hair_amp(t), 0.0); reach = wp('reach_px', v); chop = wp('chop', v)
    w_tip = smoothstep((Ly['dist'] - reach) / 55) ** 1.2 * Ly['pin_b']
    w_mass = smoothstep((Ly['dist'] - 0.3 * reach) / 30) * Ly['pin_b']
    th = Phi + Ly['wave'] - KAPPA * Ly['w_geo']
    lean = 0.65 + 0.35 * np.sin(th); side = chop * np.sin(2 * th + 0.6)
    tb = GAIN * wp('tip_px', v) * w_tip * Ly['sec_amp']; mb = GAIN * wp('mass_px', v) * w_mass
    bx = tb * (WIND[0] * lean + PERP[0] * side) + mb * WIND[0]
    by = tb * (WIND[1] * lean + PERP[1] * side) + mb * WIND[1]
    bx[~Ly['back']] = 0; by[~Ly['back']] = 0
    iy, ix = Ly['ib']; bx = nd.gaussian_filter(bx[iy, ix], 3.0); by = nd.gaussian_filter(by[iy, ix], 3.0)
    s = Ly['s_f']; rr = Ly['r_f']; thf = Phi - 1.2 * s + Ly['wave']
    leanf = 0.78 + 0.22 * np.sin(thf); base = wp('fringe_base', v)
    ang = GAIN * FG * wp('fringe_rad', v) * leanf * (base + (1 - base) * s ** 1.3) * Ly['pin_f']
    fx = -rr * np.sin(ang) + chop * 0.3 * rr * np.sin(ang) * np.sin(2 * thf) * PERP[0]
    fy = -rr * (1 - np.cos(ang)) + 0.43 * WIND[1] * rr * np.sin(ang)
    fx[~Ly['fringe']] = 0; fy[~Ly['fringe']] = 0
    iy, ix = Ly['ifr']; fx = nd.gaussian_filter(fx[iy, ix], 4.0); fy = nd.gaussian_filter(fy[iy, ix], 4.0)
    return (by, bx), (fy, fx)

def head_frame(Ly, t, still=False):
    F = o
    if still: return F
    U = F * (1 - Ly['m'][..., None]) + Ly['P'] * Ly['m'][..., None]
    (by, bx), (fy, fx) = hair_draw(Ly, t)
    fade = float(smoothstep(max(hair_amp(t), 0) / 0.08)); by, bx, fy, fx = by * fade, bx * fade, fy * fade, fx * fade
    if fade <= 0: return F
    out = U
    for a0, dy, dx in ((Ly['a_back'], by, bx), (Ly['a_fr'], fy, fx)):
        pre = np.concatenate([F * a0[..., None], a0[..., None]], 2)
        qy, qx = yy - dy, xx - dx
        dy2 = nd.map_coordinates(dy, [qy, qx], order=1, mode='nearest'); dx2 = nd.map_coordinates(dx, [qy, qx], order=1, mode='nearest')
        wpix = np.stack([nd.map_coordinates(pre[..., c], [yy - dy2, xx - dx2], order=3, mode='nearest') for c in range(4)], 2)
        a = np.clip(wpix[..., 3:], 0, 1); a[a < 0.01] = 0
        out = out * (1 - a) + np.clip(wpix[..., :3], 0, 255) * (a > 0)
    dm = nd.binary_dilation(np.maximum(np.hypot(by, bx), np.hypot(fy, fx)) > 0.15, iterations=4)
    Ly_allow = Ly['allow'] & nd.binary_dilation(dm & Ly['allow'], iterations=3)
    out = np.where(Ly_allow[..., None], out, F)       # nothing outside the hair zone changes
    out = np.where(Ly['prot'][..., None], F, out)          # eyes, brows, ears untouched
    return out

def full_frame(crop):
    fr = SRC.copy(); fr[Y0:Y1, X0:X1] = np.clip(np.rint(crop), 0, 255).astype(np.uint8); return fr

def tip_sets(Ly):
    fr = Ly['fringe'] & (Ly['s_f'] > 0.6) & (Ly['pin_f'] > 0.3)
    bk = Ly['back'] & (Ly['w_geo'] > 0.7) & (Ly['pin_b'] > 0.5)
    return fr, bk

def adaptive_schedule(Ly, n):
    fr, bk = tip_sets(Ly); D = []
    for i in range(n):
        (by, bx), (fy, fx) = hair_draw(Ly, i / FPS)
        D.append(np.concatenate([np.stack([fy[fr], fx[fr]], 1), np.stack([by[bk], bx[bk]], 1)]))
    sched, last, held = [0.0], D[0], 1; steps = []
    for i in range(1, n):
        step = np.hypot(*(D[i] - last).T).max(); speed = np.hypot(*(D[i] - D[i - 1]).T).max()
        vv = max(hair_amp(i / FPS), 0)
        hold = int(wp('hold_fast', vv)) if speed > 1.2 else int(round(wp('hold_calm', vv)))
        if held >= hold or step > CAP_PX: sched.append(i / FPS); last = D[i]; held = 1; steps.append(step)
        else: sched.append(sched[-1]); held += 1
    return sched

def main():
    global GAIN, V_HI, V_LO, FG
    a = sys.argv[1:]
    def opt(k, d): return a[a.index(k) + 1] if k in a else d
    GAIN = float(opt('--gain', '3.0')); FG = float(opt('--fg', '1.0')); V_HI = float(opt('--wind-speed', '0.35')); V_LO = 0.0; _spring()
    out_dir = pathlib.Path(opt('--out', str(ROOT / 'wind'))); out_dir.mkdir(exist_ok=True)
    n = int(DUR * FPS); Ly = build(); print('hair px', int(Ly['hair'].sum()), 'fringe px', int(Ly['fringe'].sum()))
    sched = adaptive_schedule(Ly, n); cache = {}; drawings = []
    for i in range(n):
        td = sched[i]
        if td not in cache:
            cache = {td: head_frame(Ly, td)}; drawings.append((td, cache[td]))
        Image.fromarray(full_frame(cache[td])).save(out_dir / f'{i:04d}.png')
    np.save(out_dir / 'sched.npy', np.array(sched))
    print('drawings', len(drawings))
    # checks
    pk = max(range(n), key=lambda i: hair_amp(i / FPS)); calm = 0
    A = np.asarray(Image.open(out_dir / f'{calm:04d}.png')).astype(np.int32); B = np.asarray(Image.open(out_dir / f'{pk:04d}.png')).astype(np.int32)
    print('peak frame', pk, 't', pk / FPS, 'changed px >8 calm vs peak:', int((np.abs(A - B).max(2) > 8).sum()))
    Image.fromarray(np.concatenate([A, np.full((H_FULL, 20, 3), 255), B], 1).astype(np.uint8)).save(out_dir / 'check_full.png')
    cA = A[Y0 - 40:Y1 - 100, X0 - 40:X1 - 20]; cB = B[Y0 - 40:Y1 - 100, X0 - 40:X1 - 20]
    Image.fromarray(np.concatenate([cA, np.full((cA.shape[0], 20, 3), 255), cB], 1).astype(np.uint8)).save(out_dir / 'check.png')
    Image.fromarray(A.astype(np.uint8)).save(out_dir / 'calm.png'); Image.fromarray(B.astype(np.uint8)).save(out_dir / 'peak.png')
    # per-drawing tip travel
    fr, bk = tip_sets(Ly); mx = 0; mxl = []
    prev = None
    for td, _ in drawings:
        (by, bx), (fy, fx) = hair_draw(Ly, td)
        cur = np.concatenate([np.stack([fy[fr], fx[fr]], 1), np.stack([by[bk], bx[bk]], 1)])
        if prev is not None: mxl.append(float(np.hypot(*(cur - prev).T).max()))
        prev = cur
    print('max tip travel per drawing change px', round(max(mxl), 2))
    (by, bx), (fy, fx) = hair_draw(Ly, pk / FPS)
    print('peak tip travel: fringe', round(float(np.hypot(fy[fr], fx[fr]).max()), 1), 'back', round(float(np.hypot(by[bk], bx[bk]).max()), 1))
    # face untouched + everything outside hair zone
    ch = np.zeros((H_FULL, W_FULL), bool)
    for i in range(0, n, 1):
        im = np.asarray(Image.open(out_dir / f'{i:04d}.png')).astype(np.int32); ch |= np.abs(im - SRC.astype(np.int32)).max(2) > 0
    print('changed pixels ever:', int(ch.sum()), 'in protect (eyes/brows/ears):', int((ch[Y0:Y1, X0:X1] & Ly['prot']).sum()),
          'outside head crop:', int(ch.sum() - ch[Y0:Y1, X0:X1].sum()), 'hand zone x<400,y400-560:', int(ch[400:560, :400].sum()), 'min changed x', int(np.nonzero(ch.any(0))[0].min()))
    Image.fromarray((ch * 255).astype(np.uint8)).crop((X0, Y0, X1, Y1)).save(out_dir / 'changed_map.png')
main()
