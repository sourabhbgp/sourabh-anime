"""Reel eight Scene 6, picture G1 (2026-11). 1080x1920, 30 fps, 720 frames, piped straight into ffmpeg.
Plates: build/up-s6 (Real-ESRGAN animevideov3 x2 of board/chatgpt/s6-final). Mouth states: build/s6_align.py, s6_align_t5.py, s6_mouths.py -> build/s6/state-*.png.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_s6.py [--strip a-b,..] (strip: writes PNGs of those frames only)"""
import os, sys, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE); os.chdir(PRJ)
W, H, FPS, N = 1080, 1920, 30, 720
UP = 'build/up-s6/'; ST = 'build/s6/'
WAV = 'audio-s6/scene6-mix.wav'; TIM = json.load(open('audio-s6/scene6-timing.json'))
PW = 1242  # working plate width (pre-downscaled once, INTER_AREA)

def load(path):
    im = cv2.imread(path); h, w = im.shape[:2]
    return cv2.resize(im, (PW, round(h * PW / w)), interpolation=cv2.INTER_AREA)
NAT = 940.0  # native plate width; all centres below in native px
def plates(name, states=None):
    return [load(ST + 'state-%s-%d.png' % (states, i)) for i in range(4)] if states else [load(UP + name + '.png')]

# ---- shots: plate(s), first/last frame (incl. overlaps), zoom a->b, centre start->end (native px)
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
SHOTS = [
 dict(n='F1', P=plates('F1-son'),            f=(0, 66),    z=(1.00, 1.06), c=((470, 836), (490, 850))),
 dict(n='F2', P=plates('F2-screen'),         f=(54, 90),   z=(1.00, 1.12), c=((470, 836), (560, 815))),
 dict(n='T3', P=plates(None, 'T3'),          f=(75, 276),  z=(1.00, 1.08), c=((470, 836), (450, 800)), tape=1, mouth='toddler'),
 dict(n='T4', P=plates(None, 'T4'),          f=(264, 426), z=(1.02, 1.10), c=((470, 836), (490, 850)), tape=1, mouth='mummy1'),
 dict(n='T5', P=plates(None, 'T5'),          f=(414, 471), z=(1.08, 1.03), c=((470, 836), (470, 836)), tape=1, mouth='mummy2a'),
 dict(n='T6', P=plates('T6-fist'),           f=(459, 514), z=(1.02, 1.035),c=((470, 836), (470, 836)), tape=1),
 dict(n='T7', P=plates(None, 'T7'),          f=(502, 567), z=(1.00, 1.06), c=((470, 836), (490, 880)), tape=1, mouth='mummy2b'),
 dict(n='F8', P=plates('F8b-face'),          f=(549, 719), z=(1.00, 1.04), c=((470, 836), (470, 800))),
]
GLOW = (66, 90, 75)          # glow rises from 66, tape dissolves in 75..90
SCREEN = (632, 797)          # F2 flip screen, native px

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

def shot_frame(S, f):
    a, b = S['f']; u = (f - a) / (b - a); e = u  # constant slow drift, no ease-in stop
    z = S['z'][0] + (S['z'][1] - S['z'][0]) * e
    c = [S['c'][0][i] + (S['c'][1][i] - S['c'][0][i]) * e for i in (0, 1)]
    P = S['P'][TRACK[S['mouth']][f]] if 'mouth' in S else S['P'][0]
    return cam(P, z, c)

# ---- tape look (recipe of board/chatgpt/s6-story/tape-test *-bw: sat .08, lift .14), animated per frame
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / np.sqrt(2)
VIG = (1 - .42 * r ** 2.4)[..., None]
SCAN = (1 - .035 * (.5 + .5 * np.cos(2 * np.pi * yy[:, :1] / 4)))[..., None]
TINT = np.float32([.965, 1.0, 1.035])  # BGR, faint warm grey as in the test
def tape(img, f, extra_lift=0.0):
    rng = np.random.default_rng(1000 + f)
    x = cv2.GaussianBlur(img, (0, 0), 1.4)
    x = .6 * x + .4 * cv2.blur(x, (11, 1))                          # horizontal smear
    x = x + .06 * (np.roll(x, 8, axis=1) - x)                         # faint ghost
    Y = (x @ np.float32([.114, .587, .299]))[..., None]
    x = Y + .08 * (x - Y)
    x = x * np.clip(Y, 1e-4, 1) ** .25        # gamma 1.25 on the luma: test-strip mid greys
    x = x * TINT
    lift = .14 + extra_lift
    x = lift + (.93 - lift) * np.clip(x, 0, 1)                        # milky blacks, soft whites
    # tracking: a soft band rolling slowly up the frame, with displaced rows and noise streaks
    for spd, off, hgt, amp in ((2.6, 0, 70, 1.0), (1.7, 1100, 26, .5)):
        yb = H + 200 - ((f * spd + off) % (H + 400))
        y0, y1 = int(max(0, yb - hgt * 2)), int(min(H, yb + hgt * 2))
        if y1 - y0 > 4:
            ys = np.arange(y0, y1, dtype=np.float32); prof = np.exp(-((ys - yb) / hgt) ** 2)
            shift = amp * prof * (5 + 3 * np.sin(ys * .37 + f * .9))
            mx = (xx[y0:y1] - shift[:, None]).astype(np.float32); my = yy[y0:y1].copy()
            band = cv2.remap(x, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            streak = rng.random((y1 - y0, W // 8)).astype(np.float32)
            streak = cv2.resize((streak > .93).astype(np.float32), (W, y1 - y0), interpolation=cv2.INTER_LINEAR)
            x[y0:y1] = band + amp * prof[:, None, None] * (.035 + .06 * streak[..., None])
    g = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)
    x = x + .028 * g[..., None]
    x = x * SCAN * VIG * (1 + .012 * np.sin(f * 1.7) + .006 * rng.normal())
    return x

def glow_layer(M, k, amt):
    sx, sy = M[0, 0] * SCREEN[0] * k + M[0, 2], M[1, 1] * SCREEN[1] * k + M[1, 2]
    d2 = ((xx - sx) ** 2 + (yy - sy) ** 2) / (260 + 900 * amt) ** 2
    return (np.exp(-d2) * amt)[..., None] * np.float32([.95, .97, 1.0])

def frame(f):
    act = [S for S in SHOTS if S['f'][0] <= f <= S['f'][1]]
    out = None
    for S in act:
        img, M, k = shot_frame(S, f)
        if S['n'] == 'F2' and f >= GLOW[0]:
            g = sm((f - GLOW[0]) / (GLOW[1] - GLOW[0]))
            img = img + 1.1 * glow_layer(M, k, g)
        if S.get('tape'):
            el = .22 * (1 - sm((f - GLOW[2]) / (GLOW[1] + 6 - GLOW[2]))) if S['n'] == 'T3' else 0
            img = tape(img, f, el)
        if out is None: out = img; continue
        a = S['f'][0]; prev_end = [T for T in SHOTS if T is not S and T['f'][0] < a and T['f'][1] >= f][0]['f'][1]
        al = sm((f - a + .5) / (prev_end - a + 1))
        out = out * (1 - al) + img * al
    if f < 15: out = out * sm((f + 1) / 15) ** 1.2                        # Scene 5 ends on black
    if f >= 702: out = out * (1 - sm((f - 701) / (N - 701)))               # soft fade to dark 23.4..24.0
    return np.clip(out * 255 + .5, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    if '--strip' in sys.argv:
        fr = []
        for part in sys.argv[sys.argv.index('--strip') + 1].split(','):
            v = [int(x) for x in part.split('-')]
            fr += list(range(v[0], v[1] + 1, v[2] if len(v) > 2 else 1)) if len(v) > 1 else v
        os.makedirs(ST + 'strip', exist_ok=True)
        for f in fr: cv2.imwrite(ST + 'strip/f%03d.png' % f, frame(f))
        print('mouths', {k: ''.join(map(str, v[::2])).strip('0')[:200] for k, v in TRACK.items()}); sys.exit()
    os.makedirs('render', exist_ok=True); vid = ST + 's6-video.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                          '-video_track_timescale', '15360', '-an', vid], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f).tobytes())
        if f % 60 == 0: print(f, flush=True)
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-shortest', '-movflags', '+faststart', 'render/s6-G1.mp4'], check=True)
    json.dump({k: v.tolist() for k, v in TRACK.items()}, open(ST + 'mouths.json', 'w'))
    print('done')
