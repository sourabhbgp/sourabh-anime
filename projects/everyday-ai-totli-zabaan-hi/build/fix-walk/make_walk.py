"""Scene 5 walk fix (reel eight): FINAL5's hallway walk moves with his footsteps. Picture only; FINAL5's audio is copied as it is.

Anime walk grammar on the existing stills (no new drawing): one starting frame of the step (a tight crop on his feet in N5-02, timed so
the foot lands on a footfall), then the camera on him in rhythm with the soundtrack's steps: the WHOLE image settles down a few px on
each footfall (fastest on the footfall, at rest 3 frames later), rises between footfalls, and the push in grows step by step (fast mid
stride, nearly still on the footfall). Never a rotate, skew or warp: every frame is one crop of one still (N5-03's 03b -> 03a clear as
in the builder). No bob once he is out of frame (the room never moves on its own).

Stretch A, FINAL5 frames 2627..2736 (87.567 .. 91.233): N5-01 is cut at 2627 (was its join to N5-02 at 2638) into
  2627..2642 FEET   N5-02 feet, x4 plate (the same Real-ESRGAN x4 output build/up/N5-02.png was area-downscaled from), lands on 87.702
  2643..2685 N5-02  the move on him: bob on 88.340 and 88.984, push 850 -> 740 scene px wide in two steps
  2686..2736 N5-03  FINAL5's own pan to her door (measured per frame), bob on 89.622 and (half) 90.267, his shoe clears as before; the
                    door push after it is one smooth move (FINAL5 had a small jump at the C4 join); hard cut to the impact black as before
Stretch B, FINAL5 frames 2884..2921 (96.133 .. 97.367): N5-08 after its dissolve from N5-07, bob on 96.173 and 96.817, push in two
  steps 832 -> 760; the dip to black on top as measured from FINAL5.
Colour: FINAL5's Scene 5 went through a later colour path; colour.json (fit_colour.py, psnr ~40 vs FINAL5) maps the builder grade to it.

Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fix-walk/make_walk.py
"""
import sys, json, math, subprocess; sys.path.insert(0, __import__('os').path.dirname(__file__))
from walklib import *
import warnings; warnings.filterwarnings('ignore')
FPS = 30; f = 1 / FPS; tf = lambda n: n / FPS
RD = os.path.join(P, 'render/fix-walk'); os.makedirs(RD, exist_ok=True)
FF = {i + 1: d['final5'] for i, d in enumerate(json.load(open(os.path.join(HERE, 'footfalls.json')))) if d.get('final5')}
c2, c3, c4, c5, c6, c8, c9 = FF[2], FF[3], FF[4], FF[5], FF[6], FF[11], FF[12]
PER = 0.642                                                       # step period (0.64 s on the cue sheet)
C = np.array(json.load(open(os.path.join(HERE, 'colour.json'))), np.float64)
def G(R):
    x = R.reshape(-1, 3).astype(np.float64) / 255; b, g, r = x.T
    X = np.stack([np.ones_like(b), b, g, r, b * b, g * g, r * r, b * g, b * r, g * r, b ** 3, g ** 3, r ** 3], 1)
    return np.clip(X @ C * 255, 0, 255).reshape(R.shape)
def sio(u): u = min(max(u, 0.0), 1.0); return (1 - math.cos(math.pi * u)) / 2
def keyed(keys, t):
    """value through (time, value) keys, sine.inOut between each pair (at rest on every key)"""
    if t <= keys[0][0]: return keys[0][1]
    for (ta, va), (tb, vb) in zip(keys, keys[1:]):
        if t <= tb: return va + (vb - va) * sio((t - ta) / (tb - ta))
    return keys[-1][1]
def rhythm_progress(t0, t1, contacts, m=0.85):
    """0..1 over [t0, t1]: speed 1 - m on each footfall, full mid stride (smooth, never stops dead)"""
    def v(t):
        cs = sorted(contacts); a = max([c for c in cs if c <= t], default=cs[0] - PER); b = min([c for c in cs if c > t], default=a + PER)
        if a >= b: b = a + PER
        ph = (t - a) / (b - a); return 1 - m * (1 + math.cos(2 * math.pi * ph)) / 2
    ts = np.linspace(t0, t1, 2001); vs = np.array([v(t) for t in ts]); cum = np.concatenate([[0], np.cumsum((vs[1:] + vs[:-1]) / 2 * np.diff(ts))])
    return lambda t: float(np.interp(t, ts, cum / cum[-1]))
def anchored_w(ax, ay, ox, oy, w):
    """crop of width w that keeps scene point (ax, ay) at output pixel (ox, oy)"""
    return ax - ox * w / 1080, ay - oy * w / 1080, w
# ---------------------------------------------------------------- the bob: one rhythm through stretch A, one through B (normalised -0.5 up .. +0.5 down)
BOB_A = [(tf(2627), -0.5), (c2 + 3 * f, 0.5), (c3 - 3 * f, -0.5), (c3 + 3 * f, 0.5), (c4 - 3 * f, -0.5), (c4 + 3 * f, 0.5),
         (c5 - 3 * f, -0.5), (c5 + 3 * f, 0.5), (c6 - 3 * f, -0.5), (c6 + 3 * f, 0.5), (c6 + 10 * f, 0.0)]
BOB_B = [(c8 - 3 * f, 0.0), (c8 + 3 * f, 0.5), (c9 - 3 * f, -0.5), (c9 + 3 * f, 0.5), (c9 + PER - 3 * f, -0.5)]
AMP = dict(FEET=16.0, N502=9.0, N508=8.0)
def amp03(t): return 8.0 if t <= c5 + 3 * f else 8.0 + (4.0 - 8.0) * sio((t - c5 - 3 * f) / (c6 - c5 - 6 * f))
# ---------------------------------------------------------------- plates
def plate_x4():
    im = s5_grade(cv2.imread(os.path.join(HERE, 'up4/N5-02-x4.png')))
    ok, buf = cv2.imencode('.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 95]); return cv2.imdecode(buf, cv2.IMREAD_COLOR).astype(np.float32)
X4 = None
# ---------------------------------------------------------------- shots
PATHS = json.load(open(os.path.join(HERE, 'paths.json')))
N503 = {r[0]: r[1:4] for r in PATHS['N5-03']}
def n503_base(n):
    """FINAL5's own N5-03 camera: the pan as measured (2686..2716), then one smooth push to the last measured framing.
    Width 850 instead of 864 (same centre) so the bob has room inside the plate"""
    if n <= 2716: x, y, w = N503[n]; x += (w - 850) / 2; return x, 12.0, 850.0
    a, b = (N503[2716][0] + (N503[2716][2] - 850) / 2, 12.0, 850.0), tuple(N503[2736])
    u = sio((n - 2716) / (2736 - 2716)); return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
def alpha03(n): return sio((n - 2704.55) / 8.0)
P02 = rhythm_progress(tf(2643), tf(2685), [c3, c4, c5])
PFT = rhythm_progress(tf(2627), tf(2642), [c2, c3])
N508 = PATHS['N5-08']; L08 = np.polyfit([r[0] for r in N508 if r[0] <= 2912], [[r[1], r[2], r[3]] for r in N508 if r[0] <= 2912], 1)
def n508_old(n): return tuple(L08[0] * n + L08[1])
A08 = (671.0, 700.0); x0, y0, w0 = n508_old(2884); O08 = ((A08[0] - x0) / w0 * 1080, (A08[1] - y0) / w0 * 1080)
P08 = rhythm_progress(tf(2884), tf(2921), [c8, c9, c9 + PER])
def shot_of(n):
    """(name, list of (plate, U, x, y, w, weight), dy_out px)"""
    global X4
    t = tf(n)
    if 2627 <= n <= 2642:
        if X4 is None: X4 = plate_x4()
        w = 270.0 * (258.0 / 270.0) ** PFT(t); x, y, _ = anchored_w(645.0, 1035.0, 600.0, 1150.0, w)
        return 'FEET', [(X4, 4.0, x, y, w, 1.0)], AMP['FEET'] * keyed(BOB_A, t)
    if 2643 <= n <= 2685:
        w = 850.0 * (740.0 / 850.0) ** P02(t); x, y, _ = anchored_w(646.0, 690.0, 697.0, 860.0, w)
        return 'N5-02', [('N5-02', 2.0, x, y, w, 1.0)], AMP['N502'] * keyed(BOB_A, t)
    if 2686 <= n <= 2736:
        x, y, w = n503_base(n); a = alpha03(n)
        L = [('N5-03b', 2.0, x, y, w, 1 - a)] + ([('N5-03a', 2.0, x, y, w, a)] if a > 0 else [])
        return 'N5-03', L, amp03(t) * keyed(BOB_A, t)
    if n == 2883:                                                  # last frame of the N5-07 dissolve: old path, the bob only just begins
        return 'N5-08', [('N5-08', 2.0, *n508_old(n), 1.0)], AMP['N508'] * keyed(BOB_B, t)
    if 2884 <= n <= 2921:
        w = w0 * (760.0 / w0) ** P08(t); x, y, _ = anchored_w(*A08, *O08, w)
        return 'N5-08', [('N5-08', 2.0, x, y, w, 1.0)], AMP['N508'] * keyed(BOB_B, t)
    return None
def frame(n):
    nm, L, dy = shot_of(n); acc = None
    for p, U, x, y, w, k in L:
        assert x >= -0.5 and y - dy * w / 1080 >= -0.5, (n, 'outside plate', x, y)
        r = render(p, x, y, w, U=U, dy_out=dy) * k; acc = r if acc is None else acc + r
    return G(acc)
# ---------------------------------------------------------------- the dip to black over N5-08, measured on FINAL5 (scalar per frame)
def dip_gain():
    fr = read_frames(2900, 22); g = {}
    for i, F in enumerate(fr):
        n = 2900 + i
        if n > 2921: break
        R = G(render('N5-08', *n508_old(n))); g[n] = float(np.clip((F.astype(np.float64) * R).sum() / (R * R).sum(), 0, 1.2))
    base = np.mean([g[n] for n in range(2900, 2906)])               # before the dip: the colour model's own level, ~1
    return {n: (g[n] / base if n >= 2907 else 1.0) for n in g}
RANGES = [(2627, 2736), (2883, 2921)]
def b_frames(new):
    """the way into stretch B is seamless: frame = my render + beta * (FINAL5 - my render of FINAL5's own camera), beta 1 -> 0 over
    2884..2896, so FINAL5's exact pixels carry over and only the bob / push difference is added; 2883 (dissolve, N5-08 at alpha) the same
    difference times alpha"""
    old = read_frames(2875, 22); F7 = old[0].astype(np.float64)
    for i in range(1, 22):
        n = 2875 + i
        if n < 2883: continue
        Go = G(render('N5-08', *n508_old(n))); Fo = old[i].astype(np.float64)
        if n == 2883:
            d = (Go - F7).ravel(); al = float(np.clip(d @ (Fo - F7).ravel() / (d @ d), 0, 1))
            new[n] = np.clip(np.round(Fo + al * (new[n].astype(np.float64) - Go)), 0, 255).astype(np.uint8); print('2883 alpha', round(al, 3))
        else:
            be = 1 - sio((n - 2884) / 12)
            new[n] = np.clip(np.round(new[n].astype(np.float64) + be * (Fo - Go)), 0, 255).astype(np.uint8)
def main():
    log = {}
    DIP = dip_gain()
    new = {}
    for a, b in RANGES:
        for n in range(a, b + 1):
            im = frame(n) * DIP.get(n, 1.0)
            new[n] = np.clip(np.round(im), 0, 255).astype(np.uint8)
            nm, L, dy = shot_of(n)
            log[n] = dict(shot=nm, t=round(tf(n), 4), dy=round(dy, 3), crops=[[p if isinstance(p, str) else 'N5-02-x4', round(x, 2), round(y, 2), round(w, 2), round(k, 3)] for p, U, x, y, w, k in L], dip=round(DIP.get(n, 1.0), 3))
        print('rendered', a, b, flush=True)
    b_frames(new)
    json.dump(dict(footfalls=dict(c2=c2, c3=c3, c4=c4, c5=c5, c6=c6, c8=c8, c9=c9), frames=log), open(os.path.join(HERE, 'walk-frames.json'), 'w'), indent=0)
    enc = lambda out, crf=10: ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-vf', ENC,
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-pix_fmt', 'yuv420p', out]
    # 1. the stretches alone (drop-ins: same frame count, 1080x1920, 30 fps, no audio)
    for a, b in RANGES:
        p = subprocess.Popen(enc(os.path.join(RD, f'walk-f{a}-{b}.mp4')), stdin=subprocess.PIPE)
        for n in range(a, b + 1): p.stdin.write(new[n].tobytes())
        p.stdin.close(); p.wait()
    # 2. the middle GOPs of FINAL5 (keyframes 2588 .. 2926) with the new frames in; the rest of FINAL5 is stream copied (assemble.py).
    #    Fed to x264 as yuv420p: FINAL5's own frames go in as their decoded YUV (no RGB round trip, which would soften chroma), the new
    #    frames are converted bgr24 -> yuv420p with ENC (bt601 tv, accurate rounding: the exact inverse of the DEC used to read FINAL5). crf 14 = FINAL5's own
    #    setting, so the stream's parameter sets (avcC) stay identical and the copy-concat is a plain single-description mp4.
    M0, M1 = 2588, 2926; FS = 1080 * 1920 * 3 // 2
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', FINAL5, '-vf', f'select=between(n\\,{M0}\\,{M1})', '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], capture_output=True).stdout
    assert len(raw) == FS * (M1 - M0 + 1)
    ns = sorted(new); cv = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-vf', ENC, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'],
                                         input=b''.join(new[n].tobytes() for n in ns), capture_output=True, check=True).stdout
    yuv_new = {n: cv[i * FS:(i + 1) * FS] for i, n in enumerate(ns)}
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', '1080x1920', '-r', '30', '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', os.path.join(HERE, 'mid.mp4')], stdin=subprocess.PIPE)
    for i in range(M1 - M0 + 1): p.stdin.write(yuv_new.get(M0 + i, raw[i * FS:(i + 1) * FS]))
    p.stdin.close(); p.wait()
    print('done')
if __name__ == '__main__': main()
