"""Reel eight, Scenes 1 to 3 picture build v2: the 50K-story grammar (Sourabh, 2026-11-03: v1's instant frame changes
hurt the eyes; the 50K intro film, lab/poster-50k/film/build.py, is the benchmark).

Run from the repo root:
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/render_s1s3_v2.py            # render + mux
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/render_s1s3_v2.py --silent   # picture only
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/render_s1s3_v2.py --mux-only
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/render_s1s3_v2.py --stills 0 30 ...

The grammar (as the 50K build):
- FEW pictures: one panel per shot, two only where the story needs a visible change (the pat, her reach, the button
  hold, her hand over the edge, giving up, the spill, his wipe, the plug, the cable, her slap, the light, him gone).
  Those two-panel changes crossfade (6 to 12 frames, ending ON the audio event), backgrounds registered (v1).
- Shots of about 1.5 s or more; micro-cuts merged; quick events carried on the shot that is already up.
- Every shot has a slow linear zoom (like ffmpeg zoompan) from 1.00 to 1.06/1.15 about a focus point on the emotion,
  or reversed (a pull-out for loneliness). Never fixed.
- Every shot joins the next with a 0.3 s fade (9 frames centred on the boundary), hard cuts only for the pill box hit
  (12.41) and the light going off (54.61).
- The dive (S1-01 -> S1-02 -> room) and the S3-05 cord tilt stay, made smooth: no fly-through of the window bars
  (the facade pushes to 2.2x while the room appears in the glass, then fades away), the tilt is 0.6 s eased.
v1 (render_s1s3.py) is kept; its helpers (upscales, registration, plate, warps) are imported unchanged.
Audio is muxed last from audio-s1-s3/mix-A.wav.
"""
import json, os, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render_s1s3 as R

PRJ = R.PRJ; OUT = R.OUT; WAV = R.WAV
W, H, FPS, C = R.W, R.H, R.FPS, R.C
NAME = 's1-s3-v2'
N = 1740
XF = 9                                        # 0.3 s fade between shots

def F(t):
    return int(round(t * FPS))

def screen_zoom(z, q):
    Q = np.array([q[0] * W, q[1] * H])
    return np.array([[z, 0, Q[0] - z * Q[0]], [0, z, Q[1] - z * Q[1]]])

I2 = np.hstack([np.eye(2), np.zeros((2, 1))])

# ---------------------------------------------------------------- shots (mix seconds)
# (name, v1 cut for registration, start s, [(panel, land s, crossfade frames)], z0, z1, focus (x, y), join in)
SHOTS = [
    ('S1-01', 'S1-01', 0.00, [('S1-01', 0, 0)], 1.00, 1.35, (0.614, 0.458), 'fade'),    # street, push to our window
    ('S1-02', 'S1-02', 0.95, [('S1-02', 0, 0)], 1.00, 1.75, (0.506, 0.472), 'fade'),    # house front, into the glass
    ('S1-03', 'S1-03', 1.60, [('S1-03a', 0, 0)], 1.00, 1.08, (0.45, 0.45), 'room'),     # his line 1
    ('S1-04', 'S1-04', 2.80, [('S1-04a', 0, 0), ('S1-04b', 3.30, 8), ('S1-04c', 3.55, 7)], 1.00, 1.08,
     (0.45, 0.50), 'fade'),                                                             # her push 3.10, her pat 3.55
    ('S1-05', 'S1-05', 4.05, [('S1-05b', 0, 0)], 1.00, 1.12, (0.25, 0.36), 'fade'),     # her try: Be.. be.. bai.. bai..
    ('S1-06', 'S1-06', 7.70, [('S1-06a', 0, 0)], 1.00, 1.06, (0.55, 0.26), 'fade'),     # his line 2
    ('S1-06R', 'S1-06R', 9.90, [('S1-06Ra', 0, 0)], 1.00, 1.10, (0.35, 0.42), 'fade'),  # his mimicry lands on her
    ('S1-07', 'S1-07', 11.20, [('S1-07a', 0, 0)], 1.00, 1.10, (0.45, 0.55), 'fade'),    # her reach, the knock 12.13
    ('S1-07F', 'S1-07F', 12.41, [('S1-07Fa', 0, 0), ('S1-07Fb', 12.75, 9)], 1.00, 1.08, (0.55, 0.62), 'hard'),  # HIT
    ('S1-08', 'S1-08', 13.50, [('S1-08a', 0, 0)], 1.00, 1.10, (0.25, 0.36), 'fade'),    # her shame
    ('S1-09', 'S1-09', 14.70, [('S1-09b', 0, 0)], 1.06, 1.00, (0.50, 0.30), 'fade'),    # the earbud: Haan bhai
    ('S1-09M', 'S1-09M', 15.95, [('S1-09M', 0, 0)], 1.00, 1.06, (0.42, 0.50), 'fade'),  # roz ka yahi hai, the handset
    ('S1-10', 'S1-10', 17.15, [('S1-10a', 0, 0), ('S1-10b', 17.47, 8), ('S1-10c', 17.73, 8), ('S1-10d', 18.40, 10),
                              ('S1-10e', 18.72, 8)], 1.00, 1.09, (0.50, 0.45), 'fade'),   # the button, the hand beat
    ('S1-11', 'S1-11', 19.00, [('S1-11b', 0, 0), ('S1-11c', 20.05, 10)], 1.08, 1.00, (0.60, 0.42), 'fade'),  # leaving
    ('S1-12', 'S1-12', 20.40, [('S1-12b', 0, 0)], 1.06, 1.00, (0.45, 0.45), 'fade'),    # pats on the empty edge
    ('S1-13', 'S1-13', 21.70, [('S1-13b', 0, 0)], 1.10, 1.00, (0.50, 0.30), 'fade'),    # alone, the half smile
    ('S2-01', 'S2-01', 23.84, [('S2-01a', 0, 0), ('S2-01b', 25.05, 10)], 1.00, 1.08, (0.50, 0.62), 'fade'),  # her hand
    ('S2-02', 'S2-02', 26.34, [('S2-02a', 0, 0), ('S2-02b', 27.80, 10)], 1.00, 1.10, (0.45, 0.25), 'fade'),  # the reach
    ('S2-03', 'S2-03', 29.34, [('S2-03a', 0, 0), ('S2-03b', 30.15, 10)], 1.00, 1.10, (0.45, 0.55), 'fade'),  # short
    ('S2-04', 'S2-04', 30.84, [('S2-04a', 0, 0), ('S2-04b', 32.35, 10)], 1.00, 1.08, (0.45, 0.25), 'fade'),  # gives up
    ('S2-05', 'S2-05', 33.34, [('S2-05a', 0, 0), ('S2-05b', 34.15, 12)], 1.10, 1.00, (0.25, 0.36), 'fade'),  # lies back
    ('S2-06', 'S2-06', 35.60, [('S2-01a', 0, 0)], 1.08, 1.00, (0.50, 0.62), 'fade'),    # the tablets stay
    ('S3-01', 'S3-01', 37.04, [('S3-01b', 0, 0)], 1.00, 1.08, (0.22, 0.38), 'fade'),    # she tries to drink
    ('S3-02', 'S3-02', 38.20, [('S3-02a', 0, 0), ('S3-02b', 38.78, 9)], 1.00, 1.08, (0.50, 0.55), 'fade'),  # spill
    ('S3-03', 'S3-03', 39.25, [('S3-03a', 0, 0), ('S3-03b', 40.70, 10)], 1.00, 1.06, (0.50, 0.45), 'fade'),  # he wipes
    ('S3-04', 'S3-04', 41.70, [('S3-04a', 0, 0)], 1.00, 1.08, (0.70, 0.50), 'fade'),    # phone almost dead
    ('S3-05', 'S3-05', 42.60, [('tilt', 0, 0), ('S3-05b', 43.35, 0), ('S3-05c', 43.88, 9)], 1.00, 1.06,
     (0.55, 0.50), 'fade'),                                                             # the plug, his charger
    ('S3-06', 'S3-06', 44.40, [('S3-06a', 0, 0)], 1.00, 1.06, (0.60, 0.45), 'fade'),    # he rushes out
    ('S3-07', 'S3-07', 45.60, [('S3-07a', 0, 0), ('S3-07b', 46.90, 33)], 1.08, 1.00, (0.30, 0.42), 'fade'),  # time cut
    ('S3-08', 'S3-08', 47.10, [('S3-08a', 0, 0), ('S3-08b', 48.75, 10)], 1.00, 1.06, (0.50, 0.42), 'fade'),  # back
    ('S3-09', 'S3-09', 48.85, [('S3-09a', 0, 0)], 1.00, 1.06, (0.55, 0.50), 'fade'),    # the bell stays unplugged
    ('S3-10', 'S3-10', 50.15, [('S3-10a', 0, 0), ('S3-10b', 52.41, 8)], 1.00, 1.15, (0.22, 0.40), 'fade'),  # her call
    ('S3-11', 'S3-11', 53.40, [('S3-11a', 0, 0), ('S3-11b', 54.61, 0), ('S3-11c', 55.25, 12)], 1.08, 1.00,
     (0.55, 0.45), 'fade'),                                                             # bye, light off, gone
]
TILT0, TILT1 = F(42.60), F(43.35)            # 0.6 s eased tilt down the cord, lands on 05b at the plug pull
DISS07 = (F(45.80), F(46.90))
R.TILT0, R.TILT1 = TILT0, TILT1                # the light-only time-cut dissolve 07a -> 07b

def bounds(k):
    a = F(SHOTS[k][2]); b = F(SHOTS[k + 1][2]) if k + 1 < len(SHOTS) else N
    return a, b

def span(k):
    """frames the shot is drawn on (its fades included)"""
    a, b = bounds(k)
    j_in = SHOTS[k][7]; j_out = SHOTS[k + 1][7] if k + 1 < len(SHOTS) else 'hard'
    a0 = a - (XF // 2 if j_in == 'fade' else 0)
    b1 = b + (XF // 2 if j_out == 'fade' else 0)
    if SHOTS[k][0] == 'S1-02':
        b1 = F(1.60) + XF // 2
    if SHOTS[k][0] == 'S1-03':
        a0 = F(1.10)                         # the room appears in the glass from 1.10
    return a0, b1

def zoom_at(k, t):
    name, v1, a_s, panels, z0, z1, q, j = SHOTS[k]
    a0, b1 = span(k)
    u = min(max((t - a0) / float(b1 - a0), 0), 1)
    return z0 + (z1 - z0) * u                 # linear, like the 50K zoompan

# ---------------------------------------------------------------- panel framing
def base(k, panel, t):
    """2x3 mapping the panel's ORIGINAL px to screen, before the shot's zoom"""
    name, v1 = SHOTS[k][0], SHOTS[k][1]
    ps = [p for p, _, _ in SHOTS[k][3] if p != 'tilt']
    ref = R.REF_OF.get(v1, None) or [p for p, _ in [c for c in R.CUTS if c[0] == v1][0][2]][0]
    multi = len(ps) > 1
    zc = R.CUT_ZOOM.get(v1, 1.0) if multi else 1.0
    if name == 'S1-09':
        M = R.affine(R.cover_scale(panel) * 1.125, R.centre(panel), rot_deg=4.0)
        return M
    if not multi:
        return R.affine(R.cover_scale(panel), R.centre(panel))
    key = (v1, panel)
    Mreg = R.REG[key][0] if key in R.REG else I2
    if v1 == 'S3-09' and panel == 'S3-05c':
        Mreg = R.REG[('S3-05', 'S3-05c')][0]
    return R.compose(R.affine(R.cover_scale(ref) * zc, R.centre(ref)), Mreg)

def render_panel(k, t, panel):
    name, v1, a_s, panels, z0, z1, q, j = SHOTS[k]
    Z = screen_zoom(zoom_at(k, t), q)
    if panel == 'tilt':
        return R.warp_up('plate', R.compose(Z, R.tilt_cam(t)), out_float=True)[::2]
    im, cov, g = R.warp_up(panel, R.compose(Z, base(k, panel, t)), out_float=True)
    return im, g

def panel_weights(k, t):
    panels = SHOTS[k][3]
    cur = 0
    for i, (p, land, L) in enumerate(panels):
        if i == 0:
            continue
        lf = TILT1 if (p == 'S3-05b') else F(land)
        if t >= lf - L:
            cur = i
    if SHOTS[k][0] == 'S3-05' and t < TILT1:
        return [('tilt', 1.0)]
    p, land, L = panels[cur]
    if cur > 0 and L > 0 and t < F(land):
        w = R.smooth((t - (F(land) - L) + 1) / float(L + 1))
        prev = panels[cur - 1][0]
        if prev == 'tilt':
            prev = 'S3-05b'
        return [(prev, 1 - w), (p, w)]
    return [(p, 1.0)]

# ---------------------------------------------------------------- the dive: facade with the glass, the room behind
GLASS_HAZE = (F(0.90), F(1.10))     # the drawn interior hazes over (blur, amber glaze)
ROOM_IN = (F(1.10), F(1.33))        # the room fades in inside the glass, under the haze
ROOM_SHARP = (F(1.10), F(1.50))     # its blur clears by the end of the glass sound (1.50)

def render_s102(t):
    k = 1
    Zf = screen_zoom(zoom_at(k, t), SHOTS[k][6])
    Mf = R.compose(Zf, R.affine(R.cover_scale('S1-02'), R.centre('S1-02')))
    fac, fcov, fg = R.warp_up('S1-02', Mf, out_float=True)
    hm = R.warp_mask(R.hole_mask(), Mf)[..., None]
    sig_d = 8.0 * R.smooth(R.ramp(t, *GLASS_HAZE))
    drawn = cv2.GaussianBlur(fac, (0, 0), sig_d) if sig_d > 0.05 else fac
    x = R.smooth(R.ramp(t, *ROOM_IN))
    if x > 0:
        room, g2 = render_room(t)
        glass = drawn * (1 - x) + room * x
    else:
        glass = drawn
    glaze = 0.30 * R.smooth(R.ramp(t, *GLASS_HAZE)) * (1 - R.smooth(R.ramp(t, F(1.15), F(1.45))))
    glass = glass * (1 - glaze) + (glass * R.WARM + 0.10) * glaze
    return fac * (1 - hm) + glass * hm, fg

def render_room(t):
    k = 2
    im, g = render_panel(k, t, 'S1-03a')
    sig = 6.0 * (1 - R.smooth(R.ramp(t, *ROOM_SHARP)))
    if sig > 0.05:
        im = cv2.GaussianBlur(im, (0, 0), sig)
    return im, g

def render_shot(k, t):
    name = SHOTS[k][0]
    if name == 'S1-02':
        return (*render_s102(t), ['S1-02 + glass'])
    if name == 'S1-03':
        im, g = render_room(t); return im, g, ['S1-03a']
    out = None; gaps = 0; used = []
    if name == 'S3-07':
        A, ga = render_panel(k, t, 'S3-07a'); B, gb = render_panel(k, t, 'S3-07b')
        x = R.smooth(R.ramp(t, *DISS07))
        return A * (1 - x) + B * x, ga + gb, [f'07a/07b {x:.2f}']
    for p, w in panel_weights(k, t):
        if w <= 1e-4:
            continue
        im, g = render_panel(k, t, p)
        out = im * w if out is None else out + im * w
        gaps += g; used.append(f'{p}:{w:.2f}')
    return out, gaps, used

def render(t):
    act = [k for k in range(len(SHOTS)) if span(k)[0] <= t < span(k)[1]]
    layers = []
    for k in act:
        a, b = bounds(k)
        a0, b1 = span(k)
        w = 1.0
        if SHOTS[k][0] == 'S1-03':
            w = 1.0                                      # under the facade; the facade fades off it
        elif SHOTS[k][7] == 'fade' and t <= a + XF // 2:
            w = R.smooth((t - (a - XF // 2) + 1) / float(XF + 1))
        if SHOTS[k][0] == 'S1-02' and t >= F(1.60) - XF // 2:
            w = 1 - R.smooth((t - (F(1.60) - XF // 2) + 1) / float(XF + 1))
        layers.append((k, w))
    # composite in order: each later layer over the earlier with its weight (fade-in); the first is the base
    out = None; gaps = 0; used = []
    order = sorted(layers, key=lambda x: (0 if SHOTS[x[0]][0] == 'S1-03' else 1, x[0]))
    for k, w in order:
        im, g, u = render_shot(k, t)
        if out is None:
            out = im; gaps += g
        else:
            out = out * (1 - w) + im * w; gaps += g if w > 0.995 else 0
        used.append(SHOTS[k][0] + '[' + ','.join(u) + f']x{w:.2f}')
    return np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8), gaps, ' '.join(used)

def mux(silent, out):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', WAV, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f'{N / FPS:.3f}',
                    '-movflags', '+faststart', out], check=True)

def main():
    args = sys.argv[1:]
    silent = os.path.join(HERE, NAME + '-silent.mp4')
    mp4 = os.path.join(OUT, NAME + '.mp4')
    if args[:1] == ['--mux-only']:
        mux(silent, mp4); print('wrote', mp4); return
    R.setup()
    if args[:1] == ['--stills']:
        sd = os.path.join(HERE, 'stills-v2'); os.makedirs(sd, exist_ok=True)
        for s in args[1:]:
            t = int(s); im, g, u = render(t)
            cv2.imwrite(os.path.join(sd, f'f{t:04d}.png'), im); print(t, u, 'gaps', g)
        return
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow',
                            '-pix_fmt', 'yuv420p', '-r', str(FPS), silent], stdin=subprocess.PIPE)
    log = []; cur = None
    for t in range(N):
        act = tuple(k for k in range(len(SHOTS)) if span(k)[0] <= t < span(k)[1])
        if act != cur:
            cur = act
            keep = {p for k in act for p, _, _ in SHOTS[k][3]} | {'S1-03a', 'S1-02', 'plate', 'S3-05b', 'S3-07b'}
            R.evict(keep)
        im, g, used = render(t)
        enc.stdin.write(np.ascontiguousarray(im).tobytes())
        log.append(dict(f=t, layers=used, gap_px=g))
        if t % 60 == 0:
            print(t, used, 'gaps', g, flush=True)
    enc.stdin.close(); enc.wait(); assert enc.returncode == 0
    json.dump(dict(shots=SHOTS, frames=log), open(os.path.join(HERE, NAME + '-frames.json'), 'w'), indent=0,
              default=str)
    print('frames with gaps:', [x['f'] for x in log if x['gap_px'] > 0])
    if args[:1] != ['--silent']:
        mux(silent, mp4); print('wrote', mp4)

if __name__ == '__main__':
    main()
