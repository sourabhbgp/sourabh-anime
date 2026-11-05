"""Reel eight Scene 6, picture G2 (2026-11). Copy of make_s6.py (G1), changed: the tape now plays INSIDE the camcorder's flip screen.
F1-son -> F2-screen (push) -> F3-screen-blank (close shot of the flip screen in his hands, tape composited into the glass) -> F8b-face.
Tape shots T3..T7 are cropped to the glass shape (1.493:1) in tape space, lip flap and tape look applied there, then warped onto the glass quad.
Plates: build/up-s6 (Real-ESRGAN animevideov3 x2; F3 added for G2). Mouth states: build/s6/state-*.png (unchanged from G1).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_s6_g2.py [--strip a-b-step,..] (strip: writes PNGs to build/s6g2/strip)"""
import os, sys, json, subprocess
import numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE); os.chdir(PRJ)
W, H, FPS, N = 1080, 1920, 30, 720
UP = 'build/up-s6/'; ST = 'build/s6/'; OUT = 'build/s6g2/'
WAV = 'audio-s6/scene6-mix.wav'; TIM = json.load(open('audio-s6/scene6-timing.json'))
PW = 1242  # working width for F1 / F8b (as G1)
NAT = 940.0
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))

def load(path):
    im = cv2.imread(path); h, w = im.shape[:2]
    return cv2.resize(im, (PW, round(h * PW / w)), interpolation=cv2.INTER_AREA)
def load_nat(path):  # tape plates: the x2 plate taken down to native size once (clean, INTER_AREA)
    im = cv2.imread(path); h, w = im.shape[:2]
    return cv2.resize(im, (940, round(h * 940 / w)), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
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


# ---- high-res camera for F2 / F3: x2 plate, anti-aliased, with an optional frame-space drift
def cam2(P, z, c, drift=(0.0, 0.0)):
    ph, pw = P.shape[:2]; k = pw / NAT                      # plate px per native px (2)
    s = z * W / pw; hw, hh = W / 2 / s, H / 2 / s
    cx = np.clip(c[0] * k, hw, pw - hw); cy = np.clip(c[1] * k, hh, ph - hh)
    M = np.float32([[s, 0, W / 2 - s * cx + drift[0]], [0, s, H / 2 - s * cy + drift[1]]])
    sig = .5 * np.sqrt(max(0.0, 1 / s ** 2 - 1))
    src = cv2.GaussianBlur(P, (0, 0), sig) if sig > .05 else P
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255, M, k

# ---- shot timing (frames, incl. overlaps). Tape shots change inside the screen at G1's times.
F1P = load(UP + 'F1-son.png'); F8P = load(UP + 'F8b-face.png')
F2P = cv2.imread(UP + 'F2-screen.png'); F3P = cv2.imread(UP + 'F3-screen-blank.png')
SHOTS = [dict(n='F1', f=(0, 64)), dict(n='F2', f=(54, 90)), dict(n='F3', f=(78, 567)), dict(n='F8', f=(549, 719))]
TAPE_ON = 90                                       # tape starts on the glass at 3.0 s
TSH = [  # tape shot, frames, crop width (native px of the T plate) and centre, start -> end
 dict(n='T3', f=(TAPE_ON, 276), P=[load_nat(ST + 'state-T3-%d.png' % i) for i in range(4)], mouth='toddler', w=(800, 720), c=((455, 770), (440, 752))),
 dict(n='T4', f=(264, 426), P=[load_nat(ST + 'state-T4-%d.png' % i) for i in range(4)], mouth='mummy1',  w=(940, 800), c=((470, 925), (495, 870))),
 dict(n='T5', f=(414, 471), P=[load_nat(ST + 'state-T5-%d.png' % i) for i in range(4)], mouth='mummy2a', w=(880, 930), c=((445, 850), (470, 852))),
 dict(n='T6', f=(459, 514), P=[load_nat(UP + 'T6-fist.png')],                                            w=(900, 840), c=((470, 800), (482, 790))),
 dict(n='T7', f=(502, 567), P=[load_nat(ST + 'state-T7-%d.png' % i) for i in range(4)], mouth='mummy2b', w=(760, 680), c=((510, 760), (515, 745))),
]
# F3 glass, native px (measured: glass edge where the black inner line ends; checked on an overlay)
QUAD = np.float32([[159.5, 587.5], [807.5, 587.5], [807.5, 1021.5], [159.5, 1021.5]])
TW, TH = 1008, 675                                  # tape raster, same shape as the glass (648 x 434)
F2SCR = (637.0, 797.0)                              # F2's lit flip screen, native px

# ---- camera path of the whole camcorder on F3 (z, centre native px), smoothed so it never starts or stops hard
KEY = [(2.6, 1.008, 470, 836), (3.2, 1.010, 471, 834), (9.1, 1.13, 479, 815), (13.1, 1.34, 483.5, 806), (13.9, 1.34, 483.5, 806),
       (15.7, 1.24, 482, 812), (17.2, 1.23, 482, 812), (19.0, 1.10, 478, 822)]
_t = np.arange(N) / FPS; _k = np.array(KEY)
CAM3 = np.stack([gaussian_filter1d(np.interp(_t, _k[:, 0], _k[:, i]), 12, mode='nearest') for i in (1, 2, 3)], 1)
def drift(f):  # slow hand drift of the whole camcorder, frame px, peak about 3 px
    t = f / FPS
    return (2.0 * np.sin(2 * np.pi * t / 7.3 + .4) + .8 * np.sin(2 * np.pi * t / 3.4 + 1.3),
            1.7 * np.sin(2 * np.pi * t / 6.1 + 2.0) + .7 * np.sin(2 * np.pi * t / 2.9 + .2))

# ---- tape space
ty, tx = np.mgrid[0:TH, 0:TW].astype(np.float32)
def tape_src(f, scale=1.0):
    """Blend of the tape shots at frame f in tape space (before the tape look); lip flap from the state plates."""
    tw, th = int(TW * scale), int(TH * scale); out = None
    act = [S for S in TSH if S['f'][0] <= f <= S['f'][1]]
    for S in act:
        a, b = S['f']; u = (f - a) / (b - a)
        w = S['w'][0] + (S['w'][1] - S['w'][0]) * u
        c = [S['c'][0][i] + (S['c'][1][i] - S['c'][0][i]) * u for i in (0, 1)]
        P = S['P'][TRACK[S['mouth']][f]] if 'mouth' in S else S['P'][0]
        s = tw / w
        M = np.float32([[s, 0, tw / 2 - s * c[0]], [0, s, th / 2 - s * c[1]]])
        img = cv2.warpAffine(P, M, (tw, th), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if out is None: out = img; continue
        prev_end = [T for T in TSH if T is not S and T['f'][0] < a and T['f'][1] >= f][0]['f'][1]
        al = sm((f - a + .5) / (prev_end - a + 1)); out = out * (1 - al) + img * al
    return out

def power(f):
    """Screen state before / at power-on: (standby grey level or None, extra lift, gain)."""
    if f < TAPE_ON: return .42, 0.0, 1.0                          # lit blank (as F2's screen) during the dissolve
    d = f - TAPE_ON
    flick = {0: (.45, 1.0), 1: (.30, 1.0), 2: (-.05, .75), 3: (.12, 1.0)}
    if d in flick: return None, flick[d][0], flick[d][1]
    return None, .16 * np.exp(-(d - 3) / 7.0), 1.0               # settles, as G1's T3 lift

rr = np.sqrt(((tx - TW / 2) / (TW / 2)) ** 2 + ((ty - TH / 2) / (TH / 2)) ** 2) / np.sqrt(2)
VIG = (1 - .30 * rr ** 2.4)[..., None]
SCAN = (1 - .035 * (.5 + .5 * np.cos(2 * np.pi * ty[:, :1] / 5)))[..., None]   # scan lines, 5 tape px (about 4 px on screen)
TINT = np.float32([.965, 1.0, 1.035])  # BGR, faint warm grey as in the test
def tape_look(x, f, extra_lift=0.0, gain=1.0):
    """G1 recipe (sat .08, lift .14, gamma 1.25, smear, ghost, rolling tracking bands, grain), sized for the tape raster."""
    rng = np.random.default_rng(1000 + f)
    x = cv2.GaussianBlur(x, (0, 0), 1.3)
    x = .6 * x + .4 * cv2.blur(x, (10, 1))
    x = x + .06 * (np.roll(x, 7, axis=1) - x)
    Y = (x @ np.float32([.114, .587, .299]))[..., None]
    x = Y + .08 * (x - Y)
    x = x * np.clip(Y, 1e-4, 1) ** .25
    x = x * TINT
    lift = .14 + extra_lift
    x = lift + (.93 - lift) * np.clip(x, 0, 1)
    x = x * gain
    for spd, off, hgt, amp in ((.95, 0, 26, 1.0), (.62, 400, 10, .5)):
        yb = TH + 80 - ((f * spd + off) % (TH + 160))
        y0, y1 = int(max(0, yb - hgt * 2)), int(min(TH, yb + hgt * 2))
        if y1 - y0 > 4:
            ys = np.arange(y0, y1, dtype=np.float32); prof = np.exp(-((ys - yb) / hgt) ** 2)
            shift = amp * prof * (4.5 + 2.7 * np.sin(ys * .9 + f * .9))
            mx = (tx[y0:y1] - shift[:, None]).astype(np.float32); my = ty[y0:y1].copy()
            band = cv2.remap(x, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            streak = rng.random((y1 - y0, TW // 8)).astype(np.float32)
            streak = cv2.resize((streak > .93).astype(np.float32), (TW, y1 - y0), interpolation=cv2.INTER_LINEAR)
            x[y0:y1] = band + amp * prof[:, None, None] * (.035 + .06 * streak[..., None])
    g = rng.normal(0, 1, (TH // 2, TW // 2)).astype(np.float32)
    x = x + .028 * cv2.resize(g, (TW, TH), interpolation=cv2.INTER_LINEAR)[..., None]
    return x * SCAN * VIG * (1 + .012 * np.sin(f * 1.7) + .006 * rng.normal())

# glass: rounded corners, inner shadow from the bezel (stronger under the top lip)
RAD = 6.0
_dx = np.minimum(tx + .5, TW - .5 - tx); _dy = np.minimum(ty + .5, TH - .5 - ty)
_cx = np.maximum(RAD - _dx, 0); _cy = np.maximum(RAD - _dy, 0)
DIST = np.where((_cx > 0) & (_cy > 0), RAD - np.sqrt(_cx ** 2 + _cy ** 2), np.minimum(_dx, _dy))
SHADE = (1 - .30 * np.exp(-(ty + .5) / 18) - .14 * np.exp(-(tx + .5) / 12) - .14 * np.exp(-(TW - .5 - tx) / 12)
         - .10 * np.exp(-(TH - .5 - ty) / 10)) * (1 - .35 * np.exp(-np.maximum(DIST, 0) / 4))
SHADE = SHADE[..., None].astype(np.float32)
def glare(f):  # faint soft band sliding slowly across the glass, peak 5 %
    u = (tx / TW * .8 + ty / TH * .45)
    pos = -.35 + 1.9 * (f - 60) / 560.0
    return (.05 * np.exp(-((u - pos) / .16) ** 2) + .012 * (1 - ty / TH))[..., None]

def screen_image(f):
    lvl, el, gain = power(f)
    src = np.full((TH, TW, 3), lvl, np.float32) if lvl is not None else tape_src(f)
    x = tape_look(src, f, el, gain) * SHADE
    gl = glare(f)
    return x + gl * (1 - x)

# glass alpha in tape space: soft 2 px inner edge (in screen px) handled after the warp by the ramp below
def glass_alpha(scale):
    return np.clip(DIST * scale / 2.0, 0, 1).astype(np.float32)

# ---- light spill: the screen's mean luma with some lag (cheap low-res pass over all frames)
def _lum():
    L = np.zeros(N, np.float32)
    for f in range(SHOTS[2]['f'][0], SHOTS[2]['f'][1] + 1):
        lvl, el, gain = power(f)
        if lvl is not None: Y = np.float32(lvl)
        else:
            s = tape_src(f, .125); Y = (s @ np.float32([.114, .587, .299]))
        lift = .14 + el; L[f] = np.mean(lift + (.93 - lift) * np.clip(Y, 0, 1) ** 1.25) * gain
    a = 1 - np.exp(-1 / (.25 * FPS)); out = np.zeros_like(L); v = L[SHOTS[2]['f'][0]]
    for f in range(N): v = v + a * (L[f] - v); out[f] = v
    return out
LUM = _lum()
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
SPILL_C = np.float32([1.0, .96, .90])          # BGR, a cool white from the LCD

def f3_frame(f):
    z, cx, cy = CAM3[f]
    base, M, k = cam2(F3P, z, (cx, cy), drift(f))
    q = (QUAD * k) @ M[:, :2].T + M[:, 2]                          # glass quad in frame px
    src = np.float32([[-.5, -.5], [TW - .5, -.5], [TW - .5, TH - .5], [-.5, TH - .5]])
    Hm = cv2.getPerspectiveTransform(src, (q - .5).astype(np.float32))
    sc = (q[1, 0] - q[0, 0]) / TW                                  # screen px per tape px
    scr = cv2.warpPerspective(screen_image(f), Hm, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    al = cv2.warpPerspective(glass_alpha(sc), Hm, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)[..., None]
    # spill: soft falloff from the glass rectangle onto bezel and fingers (multiplicative light + a faint additive glow)
    x0, y0 = q[:, 0].min(), q[:, 1].min(); x1, y1 = q[:, 0].max(), q[:, 1].max()
    d = np.sqrt(np.maximum(np.maximum(x0 - xx, xx - x1), 0) ** 2 + np.maximum(np.maximum(y0 - yy, yy - y1), 0) ** 2)
    R = 95 * z; Lm = float(LUM[f])
    near = np.exp(-(d / R) ** 1.2)[..., None]; wide = np.exp(-(d / (3.2 * R)) ** 1.5)[..., None]
    lit = base * (1 + 1.4 * Lm * near * SPILL_C) + Lm * (.030 * wide + .06 * near) * SPILL_C
    return lit * (1 - al) + scr * al

def f2_frame(f):
    a, b = SHOTS[1]['f']; u = (f - a) / (b - a); e = u ** 1.8        # push accelerates into the dissolve
    z = 1.0 + .85 * e; s = z * W / NAT
    p0 = np.float32([W / 2 + W / NAT * (F2SCR[0] - 470), H / 2 + W / NAT * (F2SCR[1] - 836)])
    z3, c3x, c3y = CAM3[SHOTS[2]['f'][0]]; s3 = z3 * W / NAT
    p1 = np.float32([W / 2 + s3 * ((QUAD[0, 0] + QUAD[1, 0]) / 2 - c3x), H / 2 + s3 * ((QUAD[0, 1] + QUAD[2, 1]) / 2 - c3y)])
    p = p0 + (p1 - p0) * sm(u * 1.15)                                  # screen slides to where F3's screen sits
    c = (F2SCR[0] - (p[0] - W / 2) / s, F2SCR[1] - (p[1] - H / 2) / s)
    return cam2(F2P, z, c, drift(f))[0]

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
                    '-shortest', '-movflags', '+faststart', 'render/s6-G2.mp4'], check=True)
    print('done')
