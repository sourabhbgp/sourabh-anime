"""Reel eight Scene 6, picture F (film-FINAL): G3 (make_s6_g3.py, untouched) with two joins from board/CUT-PACE.md section 3:
T5 young mother -> T6 fist NORMAL 8 (was 12, same centre 465); tape -> F8 his face SLOW 16 (was 18, same centre 558). Output render/s6-F.mp4.
G3 notes: Copy of make_s6_g2.py (G2), changed: the camera pushes right into the flip screen.
F1-son -> F2-screen (push) -> F3-screen-blank: one eased push 2.6 -> 4.0 s to a close where the glass is wider than the frame and only
bezel strips (about 7 % each) show top and bottom; then a very slow drift; slight pull back from 17.9 s into the F8b-face dissolve.
F3 is Real-ESRGAN animevideov3 x4 (build/up-s6/F3-screen-blank-x4.png). The tape is a 0.705:1 picture (LCD black either side, out of
frame after the push) rendered at 1184 x 1680, about 1:1 with the output, from the x2 T plates; lip flap state plates unchanged (G1).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_s6_g3.py [--strip a-b-step,..] (PNGs to build/s6g3/strip)"""
import os, sys, json, subprocess
import numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE); os.chdir(PRJ)
W, H, FPS, N = 1080, 1920, 30, 720
UP = "build/up-s6/"; ST = "build/s6/"; OUT = "build/s6f/"
WAV = 'audio-s6/scene6-mix.wav'; TIM = json.load(open('audio-s6/scene6-timing.json'))
PW = 1242  # working width for F1 / F8b (as G1)
NAT = 940.0
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))

def load(path):
    im = cv2.imread(path); h, w = im.shape[:2]
    return cv2.resize(im, (PW, round(h * PW / w)), interpolation=cv2.INTER_AREA)
# ---- mouths from the voice stem loudness, stepped on twos
def voice_env():
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'audio-s6/stems-A/voices.wav', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32); sr = 48000; w = int(.045 * sr)
    def lv(t):
        i = int(t * sr); s = x[max(0, i - w // 2): i + w // 2]
        return 20 * np.log10(np.sqrt((s.astype(np.float64) ** 2).mean()) + 1e-9) if len(s) else -120
    return lv
LINES = {l['id']: (l['start'], l['end']) for l in TIM['lines']}
def mouth_track(line, kind):
    lv = voice_env(); a, b = LINES[line]; out = np.zeros(N, int); prev = 0; run = 0; lastL = -120
    for f in range(0, N, 2):
        t = f / FPS + 1 / FPS  # mouth leads the sound by a frame
        L = lv(t) if a - .02 <= t <= b + .02 else -120
        if kind == 'toddler' and any(0 <= o - t < 2.5 / FPS for o in TIM['toddler_syllable_onsets'][1:]): L = -120  # lips shut before each try
        dip = L < lastL - 6; lastL = L
        if L < -30: s = 0
        elif L < -21: s = 1
        elif L < -13: s = 3 if kind != 'T5' else 1
        else: s = 2 if kind != 'T5' else 3
        if kind == 'toddler' and s in (2, 3): s = 3 if t > 4.45 else 2       # "bai" at the end
        if kind == 'toddler' and s == 1 and L > -24: s = 2
        if kind == 'T7' and s == 3: s = 3 if prev == 2 else 1                  # oo only as a small rounded passing shape
        if dip and s >= 2: s = 1 if kind != 'toddler' or L < -20 else 1
        if s == prev and s >= 2: run += 1
        else: run = 0
        if run >= 2 and kind in ('mummy', 'T7', 'toddler'): s = {'mummy': 3, 'T7': 1, 'toddler': 1}[kind]; run = 0  # articulate long vowels
        out[f] = out[min(f + 1, N - 1)] = s; prev = s
    return out
TRACK = {'toddler': mouth_track('toddler', 'toddler'), 'mummy1': mouth_track('mummy1', 'mummy'),
         'mummy2a': mouth_track('mummy2a', 'T5'), 'mummy2b': mouth_track('mummy2b', 'T7')}
# ---- camera: subpixel crop of a plate
def cam(P, z, c):
    ph, pw = P.shape[:2]; k = PW / NAT
    zmin = max(1.0, (H / W) / (ph / pw)); z = max(z, zmin)
    s = z * W / pw; hw, hh = W / 2 / s, H / 2 / s
    cx = np.clip(c[0] * k, hw, pw - hw); cy = np.clip(c[1] * k, hh, ph - hh)
    M = np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]])
    return cv2.warpAffine(P, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255, M, k


# ---- high-res camera for F2: x2 plate, anti-aliased, with an optional frame-space drift
def cam2(P, z, c, drift=(0.0, 0.0)):
    ph, pw = P.shape[:2]; k = pw / NAT                      # plate px per native px (2)
    s = z * W / pw; hw, hh = W / 2 / s, H / 2 / s
    cx = np.clip(c[0] * k, hw, pw - hw); cy = np.clip(c[1] * k, hh, ph - hh)
    M = np.float32([[s, 0, W / 2 - s * cx + drift[0]], [0, s, H / 2 - s * cy + drift[1]]])
    sig = .5 * np.sqrt(max(0.0, 1 / s ** 2 - 1))
    src = cv2.GaussianBlur(P, (0, 0), sig) if sig > .05 else P
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255, M, k

# ---- x4 camera for F3: crop the visible part of the x4 plate, prefilter only that, then warp (frame X = W/2 + s * (native x - cx))
def cam4(P, s, c):
    ph, pw = P.shape[:2]; k = pw / NAT; sp = s / k                    # frame px per plate px
    cx, cy = c[0] * k, c[1] * k; hw, hh = W / 2 / sp, H / 2 / sp
    x0 = int(max(0, np.floor(cx - hw) - 8)); x1 = int(min(pw, np.ceil(cx + hw) + 8))
    y0 = int(max(0, np.floor(cy - hh) - 8)); y1 = int(min(ph, np.ceil(cy + hh) + 8))
    roi = P[y0:y1, x0:x1]
    sig = .5 * np.sqrt(max(0.0, 1 / sp ** 2 - 1))
    if sig > .2: roi = cv2.GaussianBlur(roi, (0, 0), sig)
    M = np.float32([[sp, 0, W / 2 - sp * (cx - x0)], [0, sp, H / 2 - sp * (cy - y0)]])
    return cv2.warpAffine(roi, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255

# ---- shot timing (frames, incl. overlaps). Tape shots change inside the screen at G1's times.
F1P = load(UP + 'F1-son.png'); F8P = load(UP + 'F8b-face.png')
F2P = cv2.imread(UP + 'F2-screen.png'); F3P = cv2.imread(UP + 'F3-screen-blank-x4.png')   # F3: Real-ESRGAN animevideov3 x4 (G3)
SHOTS = [dict(n='F1', f=(0, 64)), dict(n='F2', f=(54, 90)), dict(n='F3', f=(78, 565)), dict(n='F8', f=(550, 719))]
TAPE_ON = 90                                       # tape starts on the glass at 3.0 s
def plates2(names): return [cv2.imread(p) for p in names]          # x2 plates, uint8 (1880 wide)
# tape shot, frames, crop width w (native T px across the tape picture) and centre, start -> end.
# The picture is 0.705:1, so a crop of width w shows w * 1.419 of the plate's height (T plates are 940 x 1672 native).
TSH = [
 dict(n='T3', f=(TAPE_ON, 276), P=plates2([ST + 'state-T3-%d.png' % i for i in range(4)]), mouth='toddler', w=(940, 880), c=((465, 960), (442, 935))),
 dict(n='T4', f=(264, 426), P=plates2([ST + 'state-T4-%d.png' % i for i in range(4)]), mouth='mummy1',  w=(940, 900), c=((470, 1000), (480, 980))),
 dict(n='T5', f=(414, 468), P=plates2([ST + 'state-T5-%d.png' % i for i in range(4)]), mouth='mummy2a', w=(940, 900), c=((470, 900), (470, 880))),
 dict(n='T6', f=(461, 514), P=plates2([UP + 'T6-fist.png']),                                             w=(940, 880), c=((470, 900), (480, 880))),
 dict(n='T7', f=(502, 565), P=plates2([ST + 'state-T7-%d.png' % i for i in range(4)]), mouth='mummy2b', w=(900, 840), c=((480, 850), (490, 830))),
]
for S in TSH: S['Ps'] = [cv2.resize(p, (p.shape[1] // 16, p.shape[0] // 16), interpolation=cv2.INTER_AREA) for p in S['P']]  # for the spill luma
# F3 glass, native px (G2's measurement: glass edge where the black inner line ends)
GX0, GX1, GY0, GY1 = 159.5, 807.5, 587.5, 1021.5
GC = ((GX0 + GX1) / 2, (GY0 + GY1) / 2)
PX0, PX1 = GC[0] - 153, GC[0] + 153                # tape picture inside the glass (306 x 434 native, 0.705:1); LCD black either side
TW, TH = 1184, 1680                                 # tape raster, about 1:1 with the frame at the close
F2SCR = (637.0, 797.0)                              # F2's lit flip screen, native px

# ---- camera on F3: (s = frame px per native px, centre native px). One push 2.6 -> 4.0 s, then a very slow drift, slight pull back from 17.9 s.
S0 = 1.008 * W / NAT; C0 = (470.0, 836.0)          # G2's F3 start framing (F2's screen slides to it)
SC = 1632.0 / (GY1 - GY0)                           # full close: glass 1632 px tall, bezel strips 144 px (7.5 %) top and bottom
PUSH = (78, 120)
def _cam3():
    a, b = PUSH; u2 = (a - 54) / 36
    r2 = .85 * 1.8 * u2 ** .8 / 36 / (1 + .85 * u2 ** 1.8)          # F2's log-zoom speed entering the dissolve
    L0, L1 = np.log(S0), np.log(SC); m0 = min(r2 * (b - a) / (L1 - L0), 1.0)
    out = np.zeros((N, 3))
    for f in range(N):
        t = f / FPS; u = np.clip((f - a) / (b - a), 0, 1)
        h = m0 * (u ** 3 - 2 * u ** 2 + u) + (3 * u ** 2 - 2 * u ** 3)  # starts at F2's speed, eases to rest at 4.0 s
        s = np.exp(L0 + (L1 - L0) * h) * (1 + .02 * sm((t - 4.0) / 13.9)) * (1 - .05 * sm((t - 17.9) / 1.1))
        off = np.array([S0 * (GC[0] - C0[0]), S0 * (GC[1] - C0[1])]) * (1 - h) + np.array([0, -7.0 * sm((t - 4.0) / 13.9)])
        out[f] = (s, GC[0] - off[0] / s, GC[1] - off[1] / s)
    return out
CAM3 = _cam3()

# ---- tape space
ty, tx = np.mgrid[0:TH, 0:TW].astype(np.float32)
def tape_src(f, small=False):
    """Blend of the tape shots at frame f in tape space (before the tape look); lip flap from the state plates (x2, prefiltered)."""
    tw, th = (TW // 8, TH // 8) if small else (TW, TH); out = None
    for S in [S for S in TSH if S['f'][0] <= f <= S['f'][1]]:
        a, b = S['f']; u = (f - a) / (b - a)
        w = S['w'][0] + (S['w'][1] - S['w'][0]) * u
        c = [S['c'][0][i] + (S['c'][1][i] - S['c'][0][i]) * u for i in (0, 1)]
        i = TRACK[S['mouth']][f] if 'mouth' in S else 0
        P = S['Ps' if small else 'P'][i]; k = P.shape[1] / NAT
        s = tw / (w * k); cx, cy = c[0] * k, c[1] * k; hw, hh = tw / 2 / s, th / 2 / s
        x0 = int(max(0, np.floor(cx - hw) - 6)); x1 = int(min(P.shape[1], np.ceil(cx + hw) + 6))
        y0 = int(max(0, np.floor(cy - hh) - 6)); y1 = int(min(P.shape[0], np.ceil(cy + hh) + 6))
        roi = P[y0:y1, x0:x1]; sig = .5 * np.sqrt(max(0.0, 1 / s ** 2 - 1))
        if sig > .2 and not small: roi = cv2.GaussianBlur(roi, (0, 0), sig)
        M = np.float32([[s, 0, tw / 2 - s * (cx - x0)], [0, s, th / 2 - s * (cy - y0)]])
        img = cv2.warpAffine(roi, M, (tw, th), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255
        if out is None: out = img; continue
        prev_end = [T for T in TSH if T is not S and T['f'][0] < a and T['f'][1] >= f][0]['f'][1]
        al = sm((f - a + .5) / (prev_end - a + 1)); out = out * (1 - al) + img * al
    return out

STANDBY = .40                                       # lit blank glass during the dissolve (as F2's screen; G2's .42 after the tape look)
def power(f):
    """(extra lift, gain) of the tape picture after power-on, as G2."""
    d = f - TAPE_ON
    flick = {0: (.45, 1.0), 1: (.30, 1.0), 2: (-.05, .75), 3: (.12, 1.0)}
    if d in flick: return flick[d]
    return .16 * np.exp(-(d - 3) / 7.0), 1.0
def bar_level(f):                                   # LCD black beside the picture
    if f < TAPE_ON: return STANDBY
    return {0: .40, 1: .26, 2: .12}.get(f - TAPE_ON, .055)

rr = np.sqrt(((tx - TW / 2) / (TW / 2)) ** 2 + ((ty - TH / 2) / (TH / 2)) ** 2) / np.sqrt(2)
VIG = (1 - .36 * rr ** 2.4)[..., None]
SCAN = (1 - .035 * (.5 + .5 * np.cos(2 * np.pi * ty[:, :1] / 4)))[..., None]   # scan lines 4 px (G1, raster about 1:1 with the frame)
TINT = np.float32([.965, 1.0, 1.035])  # BGR, faint warm grey as in the test
def tape_look(x, f, extra_lift=0.0, gain=1.0):
    """G1 recipe at frame scale (sat .08, lift .14, gamma 1.25, smear, ghost, rolling tracking bands, grain); band zigzag half of G1/G2."""
    rng = np.random.default_rng(1000 + f)
    x = cv2.GaussianBlur(x, (0, 0), 1.4)
    x = .6 * x + .4 * cv2.blur(x, (11, 1))
    x = x + .06 * (np.roll(x, 8, axis=1) - x)
    Y = (x @ np.float32([.114, .587, .299]))[..., None]
    x = Y + .08 * (x - Y)
    x = x * np.clip(Y, 1e-4, 1) ** .25
    x = x * TINT
    lift = .14 + extra_lift
    x = lift + (.93 - lift) * np.clip(x, 0, 1)
    x = x * gain
    for spd, off, hgt, amp in ((2.3, 0, 62, 1.0), (1.5, 960, 23, .5)):
        yb = TH + 175 - ((f * spd + off) % (TH + 350))
        y0, y1 = int(max(0, yb - hgt * 2)), int(min(TH, yb + hgt * 2))
        if y1 - y0 > 4:
            ys = np.arange(y0, y1, dtype=np.float32); prof = np.exp(-((ys - yb) / hgt) ** 2)
            shift = amp * prof * (2.5 + 1.5 * np.sin(ys * .37 + f * .9))     # G1 was 5 + 3 sin: zigzag halved
            mx = (tx[y0:y1] - shift[:, None]).astype(np.float32); my = ty[y0:y1].copy()
            band = cv2.remap(x, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            streak = rng.random((y1 - y0, TW // 8)).astype(np.float32)
            streak = cv2.resize((streak > .93).astype(np.float32), (TW, y1 - y0), interpolation=cv2.INTER_LINEAR)
            x[y0:y1] = band + amp * prof[:, None, None] * (.035 + .06 * streak[..., None])
    g = rng.normal(0, 1, (TH // 2, TW // 2)).astype(np.float32)
    x = x + .028 * cv2.resize(g, (TW, TH), interpolation=cv2.INTER_LINEAR)[..., None]
    return x * SCAN * VIG * (1 + .012 * np.sin(f * 1.7) + .006 * rng.normal())

# ---- light spill: the screen's mean luma with some lag (cheap low-res pass over all frames)
def _lum():
    L = np.zeros(N, np.float32)
    for f in range(SHOTS[2]['f'][0], SHOTS[2]['f'][1] + 1):
        if f < TAPE_ON: L[f] = STANDBY; continue
        el, gain = power(f); Y = tape_src(f, True) @ np.float32([.114, .587, .299])
        lift = .14 + el; L[f] = np.mean(lift + (.93 - lift) * np.clip(Y, 0, 1) ** 1.25) * gain
    a = 1 - np.exp(-1 / (.25 * FPS)); out = np.zeros_like(L); v = L[SHOTS[2]['f'][0]]
    for f in range(N): v = v + a * (L[f] - v); out[f] = v
    return out
LUM = _lum()
XS = np.arange(W, dtype=np.float32)[None, :]; YS = np.arange(H, dtype=np.float32)[:, None]
SPILL_C = np.float32([1.0, .96, .90])              # BGR, a cool white from the LCD
BAR_C = np.float32([1.04, 1.0, .95])                # LCD black, slightly cool

def f3_frame(f):
    s, cx, cy = CAM3[f]
    base = cam4(F3P, s, (cx, cy))
    X = lambda v: W / 2 + s * (v - cx); Y = lambda v: H / 2 + s * (v - cy)
    gx0, gx1, gy0, gy1, px0, px1 = X(GX0), X(GX1), Y(GY0), Y(GY1), X(PX0), X(PX1)
    dl, dr, dt, db = XS - gx0, gx1 - XS, YS - gy0, gy1 - YS            # frame px to each glass edge, + inside
    dx, dy = np.minimum(dl, dr), np.minimum(dt, db); rad = 3.86 * s
    ex, ey = np.maximum(rad - dx, 0), np.maximum(rad - dy, 0)
    dist = np.where((ex > 0) & (ey > 0), rad - np.sqrt(ex ** 2 + ey ** 2), np.minimum(dx, dy))
    al = np.clip(dist / 2.0, 0, 1)[..., None]                                  # 2 px soft glass edge
    shade = ((1 - .30 * np.exp(-np.maximum(dt, 0) / (11.6 * s)) - .14 * np.exp(-np.maximum(dl, 0) / (7.7 * s))
              - .14 * np.exp(-np.maximum(dr, 0) / (7.7 * s)) - .10 * np.exp(-np.maximum(db, 0) / (6.4 * s)))
             * (1 - .35 * np.exp(-np.maximum(dist, 0) / (2.6 * s))))[..., None]
    # picture: tape raster -> frame, about 1:1 at the close; LCD black either side of it
    if f < TAPE_ON:
        scr = np.broadcast_to(STANDBY * TINT, (H, W, 3)).astype(np.float32)
    else:
        el, gain = power(f); d = (PX1 - PX0) / TW * s
        dyy = (GY1 - GY0) / TH * s; M = np.float32([[d, 0, px0 + d / 2], [0, dyy, gy0 + dyy / 2]])
        pic = cv2.warpAffine(tape_look(tape_src(f), f, el, gain), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        pa = np.clip(np.minimum(XS - px0, px1 - XS) + .5, 0, 1)[..., None]
        scr = pic * pa + (bar_level(f) * BAR_C) * (1 - pa)
    scr = scr * shade
    gu = (XS - gx0) / (gx1 - gx0); gv = (YS - gy0) / (gy1 - gy0)          # glare: soft band sliding across the glass, peak 6.5 %
    pos = -.35 + 1.9 * (f - 60) / 560.0
    gl = (.065 * np.exp(-((gu * .8 + gv * .45 - pos) / .18) ** 2) + .014 * (1 - gv))[..., None]
    scr = scr + gl * (1 - scr)
    # spill: soft falloff from the glass onto the bezel (multiplicative light + a faint additive glow), as G2
    dd = np.sqrt(np.maximum(-dx, 0) ** 2 + np.maximum(-dy, 0) ** 2)
    R = 95 * s * NAT / W; Lm = float(LUM[f])
    near = np.exp(-(dd / R) ** 1.2)[..., None]; wide = np.exp(-(dd / (3.2 * R)) ** 1.5)[..., None]
    lit = base * (1 + 1.4 * Lm * near * SPILL_C) + Lm * (.030 * wide + .06 * near) * SPILL_C
    return lit * (1 - al) + scr * al

def f2_frame(f):
    a, b = SHOTS[1]['f']; u = (f - a) / (b - a); e = u ** 1.8        # push accelerates into the dissolve (G2)
    z = 1.0 + .85 * e; s = z * W / NAT
    p0 = np.float32([W / 2 + W / NAT * (F2SCR[0] - 470), H / 2 + W / NAT * (F2SCR[1] - 836)])
    s3, c3x, c3y = CAM3[max(f, SHOTS[2]['f'][0])]                     # G3: follows F3's moving glass through the dissolve
    p1 = np.float32([W / 2 + s3 * (GC[0] - c3x), H / 2 + s3 * (GC[1] - c3y)])
    p = p0 + (p1 - p0) * sm(u * 1.15)
    c = (F2SCR[0] - (p[0] - W / 2) / s, F2SCR[1] - (p[1] - H / 2) / s)
    return cam2(F2P, z, c)[0]

def shot_img(S, f):
    if S['n'] == 'F1':
        u = f / 66; return cam(F1P, 1.00 + .06 * u, (470 + 20 * u, 836 + 14 * u))[0]
    if S['n'] == 'F2': return f2_frame(f)
    if S['n'] == 'F3': return f3_frame(f)
    u = (f - 549) / 170; return cam(F8P, 1.00 + .04 * u, (470, 836 - 36 * u))[0]

def frame(f):
    out = None
    for S in [S for S in SHOTS if S['f'][0] <= f <= S['f'][1]]:
        img = shot_img(S, f)
        if out is None: out = img; continue
        a = S['f'][0]; prev_end = [T for T in SHOTS if T is not S and T['f'][0] < a and T['f'][1] >= f][0]['f'][1]
        al = sm((f - a + .5) / (prev_end - a + 1)); out = out * (1 - al) + img * al
    if f < 15: out = out * sm((f + 1) / 15) ** 1.2                        # Scene 5 ends on black
    if f >= 702: out = out * (1 - sm((f - 701) / (N - 701)))               # soft fade to dark 23.4..24.0
    return np.clip(out * 255 + .5, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    os.makedirs(OUT + 'strip', exist_ok=True)
    if '--strip' in sys.argv:
        fr = []
        for part in sys.argv[sys.argv.index('--strip') + 1].split(','):
            v = [int(x) for x in part.split('-')]
            fr += list(range(v[0], v[1] + 1, v[2] if len(v) > 2 else 1)) if len(v) > 1 else v
        for f in fr: cv2.imwrite(OUT + 'strip/f%03d.png' % f, frame(f))
        sys.exit()
    vid = OUT + 's6-video.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                          '-video_track_timescale', '15360', '-an', vid], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f).tobytes())
        if f % 60 == 0: print(f, flush=True)
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-shortest', '-movflags', '+faststart', 'render/s6-F.mp4'], check=True)
    print('done')
