"""FINAL2 / UNCUT2 (2026-11-06): make_s78n.py with (1) QA fault 1: S8-08a2-freeze / S8-08b2-back (same room and camera side as S8-07b2-rise) in the
same frames and FAST 3 joins, both on the rise plate's warp, P8 picks up P7 where the rise ends and pushes slowly toward his face, her head kept in;
(2) QA fault 4: in the wide -> S9-window dissolve the wide leaves the area outside the window glass in the first 0.3 s (9 frames).
Only the changed frames are rendered: --frames a-b,c-d -> build/s78n2/f%04d.png (the rest of render/s78n-F.mp4 is reused by build/final/assemble2.py).
Reel eight Scenes 7+8 with the narrator ending, picture for film-FINAL (2026-11). From make_s78.py (H1, untouched). 1080x1920, 30 fps, 1410 frames (47.00 s).
Cut plan (board/S7-S8-BUILD-BRIEF.md end): FAST 3 crouch->plug, wake->rise (rise sound), rise->freeze (his stop), freeze->back (sink-back sound); hands open->hold 6, hold->wide 6.
SLOW kept: door->her, sits->asleep, night->morning, her face->wake, tear->hands. New end (scene78n-timing.json): wide, 38.5-39.5 soft dissolve to S9-window (people matched to the
wide by a similarity fit), 41.5-42.5 soft dissolve to S9-house, one continuous eased pull back on a single log-zoom clock (never stops before the end), fade to black 45.8-47.0.
Plates: build/up-s78 (Real-ESRGAN animevideov3 x2 of board/chatgpt/s7-final, s8-final, s4-final/I7-socket, padded to 941x1672).
Mouth states for frame 7: build/s78_mouths.py -> build/s78/m-S8-07b2-rise-<i>.png (1 slight, 2 ba, 3 ai; 0 = the plate's own mouth).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_s78.py [--strip a-b[-step],..] [--noflap]"""
import os, sys, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE); os.chdir(PRJ)
W, H, FPS, N = 1080, 1920, 30, 1410
UP = 'build/up-s78/'; ST = 'build/s78/'
WAV = 'audio-s7/scene78n-mix.wav'; TIM = json.load(open('audio-s7/scene78n-timing.json'))
STN = 'build/s78n2/'
NAT_W, NAT_H = 941.0, 1672.0  # native plate px; all centres below in native px
FLAP = '--noflap' not in sys.argv

# ---- whole-plate alignment of a pose pair (B onto A), ECC affine at quarter size of the 2x plate; global, so nothing inside warps
def small(im): return cv2.GaussianBlur(cv2.cvtColor(cv2.resize(im, (470, 836), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, (0, 0), 2)
def align(a, b):
    M = np.eye(2, 3, dtype=np.float32)
    cc, M = cv2.findTransformECC(small(a), small(b), M, cv2.MOTION_AFFINE, (3, 200, 1e-6), None, 5)
    k = a.shape[1] / 470.0; M[:, 2] *= k
    return M, cc
RAW = {}
def raw(n):
    if n not in RAW: RAW[n] = cv2.imread(UP + n + '.png')
    return RAW[n]
ALIGN = {}
def load(n, zmax, ref=None, src=None, warp=None):
    """2x plate (or mouth state 'src'), aligned onto plate 'ref' if given, pre-downscaled once (INTER_AREA) to what the max zoom needs."""
    im = cv2.imread(src) if src else raw(n).copy()
    if warp:    # use another pose's warp (a pose drawn pixel-registered to it, SIFT similarity within 0.7 px)
        if warp not in ALIGN: ALIGN[warp] = align(raw(warp[1]), raw(warp[0]))
        M, cc = ALIGN[warp]
        im = cv2.warpAffine(im, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    elif ref:
        if (n, ref) not in ALIGN: ALIGN[(n, ref)] = align(raw(ref), raw(n))
        M, cc = ALIGN[(n, ref)]
        im = cv2.warpAffine(im, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    pw = int(min(im.shape[1], round(W * zmax * 1.2)))
    return cv2.resize(im, (pw, round(im.shape[0] * pw / im.shape[1])), interpolation=cv2.INTER_AREA)

# ---- motion: trapezoid velocity (ease in over fraction ei, out over eo), 0..1
def trap(u, ei, eo):
    u = float(np.clip(u, 0, 1)); vm = 1.0 / (1 - ei / 2 - eo / 2)
    if ei > 0 and u < ei: return vm * u * u / (2 * ei)
    if eo > 0 and u > 1 - eo: return 1 - vm * (1 - u) ** 2 / (2 * eo)
    return vm * (u - ei / 2)
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
def path(f0, f1, z, c, ei=.5, eo=.5): return dict(f=(f0, f1), z=z, c=c, e=(ei, eo))

P1 = path(0, 82, (1.00, 1.06), ((470, 836), (520, 815)))                      # door: push toward him
P2a = path(75, 158, (1.24, 1.25), ((470, 669), (470, 1003)), .45, 0)           # her face, tilt down the arm and cord
P2b = path(140, 186, (1.22, 1.24), ((470, 820), (470, 975)), 0, .55)           # plug on the floor: tilt eases out over 0.8 s
P3a = path(190, 303, (1.00, 1.10), ((470, 836), (540, 770)))                   # crouch: push to his face
P3b = path(291, 339, (1.03, 1.08), ((470, 860), (480, 900)))                   # plug goes in
P4 = path(324, 548, (1.00, 1.12), ((470, 836), (470, 880)))                    # sits -> asleep -> morning, one push
P6 = path(532, 668, (1.00, 1.05), ((470, 836), (450, 805)))                    # her face
P7 = path(652, 788, (1.00, 1.08), ((470, 836), (440, 880)))                    # wake -> rise
def _at(P, f):
    a, b = P['f']; e = trap((f - a) / (b - a), *P['e'])
    return P['z'][0] + (P['z'][1] - P['z'][0]) * e, tuple(P['c'][0][i] + (P['c'][1][i] - P['c'][0][i]) * e for i in (0, 1))
_z7, _c7 = _at(P7, 779)   # where the rise shot is at the FAST 3 join: the room does not jump
P8 = path(779, 878, (_z7, 1.12), (_c7, (440, 800)))                            # freeze -> back: slow eased push up toward his face; left edge 440 - 470.5 / 1.12 = 20 px, her hair (x 18 up) stays in
P9 = path(862, 1019, (1.00, 1.05), ((470, 836), (480, 805)), .4, .4)           # tear
P10 = path(1004, 1092, (1.07, 1.00), ((470, 836), (470, 836)))                 # hands: the pull back starts
# ---- the end: one pull-back clock G (log zoom), eased in at 1080, eased out to 0 speed at the last frame (inside the black)
FE = TIM['picture']; fr_ = lambda t: int(round(t * FPS))
G0, G1, GA = 1080, N, 0.76
def G(f): return GA * trap((f - G0) / (G1 - G0), .08, .6)
ZW0 = 1.45; CW = np.array((470.5, 835.0)); CW0 = np.array((418.0, 1035.0))          # wide: starts as H1's wide (z 1.45 on the hands), centre linear in z, inside the plate
S9S, S9T = 0.79, np.array((169.0, 196.0))   # S9-window px = S9S * wide px + S9T (least squares on bindi, his nose, the stamp, the watch)
C9 = np.array((470.5, 836.0)); CH = np.array((470.5, 836.0))
def cam_wide(f):
    z = ZW0 * np.exp(-G(f)); return z, CW + (CW0 - CW) * (z - 1) / (ZW0 - 1)
fm = (fr_(FE['wide_to_window_dissolve'][0]) + fr_(FE['wide_to_window_dissolve'][1])) / 2
def match9(f):
    z, c = cam_wide(f); return z / S9S, S9S * c + S9T
ZM9, CM9 = match9(fm); K9 = (CM9 - C9) / (ZM9 - 1)
def cam_win(f):
    z = ZW0 * np.exp(-G(f)) / S9S; return z, C9 + K9 * (z - 1)
fh = fr_(FE['window_to_house_dissolve'][0])
def cam_house(f):
    return np.exp(G(N - 1) - G(f)), None
_zh0 = cam_house(fh)[0]; _z9, _c9 = cam_win(fh); _s9 = _z9 * W / NAT_W; _sh = _zh0 * W / NAT_W
_wc = np.array((465.0, 788.0)); _scr = (_wc - _c9) * _s9 + (W / 2, H / 2)             # S9-window's window centre on screen at the dissolve
_ch0 = np.array((416.0, 908.0)) - (_scr - (W / 2, H / 2)) / _sh                          # put the house window there
KH = (_ch0 - CH) / (_zh0 - 1)
def cam_house(f):
    z = np.exp(G(N - 1) - G(f)); return z, CH + KH * (z - 1)

# shot: plate list, frames incl. overlaps, path; fade-in 'x' frames (crossfade length) taken from the overlap with the shot before
SHOTS = [
 dict(n='S7-01b-door',   f=(0, 82),     p=P1),
 dict(n='S7-02-her',     f=(68, 158),   p=P2a),
 dict(n='I7-socket',     f=(140, 199),  p=P2b),
 dict(n='S7-03a-crouch', f=(191, 298),  p=P3a),
 dict(n='S7-03b-plug',   f=(296, 339),  p=P3b),      # FAST 3, plug fully in before the prongs touch (10.12)
 dict(n='S7-04a-sits',   f=(324, 408),  p=P4),
 dict(n='S7-04b-asleep', f=(390, 487),  p=P4, ref='S7-04a-sits'),
 dict(n='S8-05-morning', f=(442, 548),  p=P4, ref='S7-04a-sits'),
 dict(n='S8-06-face',    f=(532, 668),  p=P6),
 dict(n='S8-07a2-wake',  f=(652, 684),  p=P7),
 dict(n='S8-07b2-rise',  f=(682, 781),  p=P7, ref='S8-07a2-wake', mouth=1),   # FAST 3 on the rise sound (22.75)
 dict(n='S8-08a2-freeze', f=(779, 816), p=P8, warp=('S8-07b2-rise', 'S8-07a2-wake')),       # FAST 3 on his stop (26.0)
 dict(n='S8-08b2-back',  f=(814, 878),  p=P8, warp=('S8-07b2-rise', 'S8-07a2-wake')),   # FAST 3 on the sink-back sound (27.15)
 dict(n='S8-09b-tear',   f=(862, 1019), p=P9),
 dict(n='S8-10a-hands',  f=(1004, 1032),p=P10),
 dict(n='S8-10b-hold',   f=(1027, 1092),p=P10, ref='S8-10a-hands'),   # 6 frames, fingers close
 dict(n='S8-10c-wide',   f=(1087, fr_(FE['wide_to_window_dissolve'][1])), camf=cam_wide),     # 6 frames from the hold
 dict(n='S9-window',     f=(fr_(FE['wide_to_window_dissolve'][0]), fr_(FE['window_to_house_dissolve'][1])), camf=cam_win),
 dict(n='S9-house',      f=(fr_(FE['window_to_house_dissolve'][0]), N - 1), camf=cam_house),
]
DIP = (186, 199, 191, 204)   # frame 2 -> 3: short dark dip (down 186..195, crossfade 191..199, up 195..204)

# ---- "Bai.. bai..": hand-set from the voice stem (audio-s7/stems-B3-M2/voices.wav, 45 ms RMS): bai 1 peaks 24.07-24.37 s, bai 2 24.87-25.20 s
MOUTH = np.zeros(N, int)
for a, b, s in ((716, 719, 1), (722, 725, 2), (726, 729, 3), (730, 731, 1), (746, 751, 2), (752, 757, 3), (758, 759, 1)):
    MOUTH[a:b + 1] = s

def cam(P, z, c):
    ph, pw = P.shape[:2]; k = pw / NAT_W
    s = z * W / pw; hw, hh = W / 2 / s, H / 2 / s
    cx = np.clip(c[0] * k, hw, pw - hw); cy = np.clip(c[1] * k, hh, ph - hh)
    M = np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]])
    return cv2.warpAffine(P, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255

WANT = None
if '--frames' in sys.argv:
    WANT = []
    for part in sys.argv[sys.argv.index('--frames') + 1].split(','):
        v = [int(x) for x in part.split('-')]; WANT += list(range(v[0], v[-1] + 1))
for S in SHOTS:
    if WANT is not None and not any(S['f'][0] <= f <= S['f'][1] for f in WANT): S['P'] = None; continue
    zmax = max(S['p']['z']) if 'p' in S else max(S['camf'](S['f'][0])[0], S['camf'](S['f'][1])[0])
    S['P'] = [load(S['n'], zmax, S.get('ref'), warp=S.get('warp'))]
    if S.get('mouth'):
        S['P'] += [load(S['n'], zmax, S.get('ref'), warp=S.get('warp'), src=ST + 'm-%s-%d.png' % (S['n'], i)) for i in (1, 2, 3)]
for n, r in ALIGN: print('align', n, '->', r, 'cc %.3f' % ALIGN[(n, r)][1], np.round(ALIGN[(n, r)][0], 3).tolist())
RAW.clear()

def shot_frame(S, f):
    if 'camf' in S:
        z, c = S['camf'](f); return cam(S['P'][0], z, c)
    p = S['p']; a, b = p['f']; e = trap((f - a) / (b - a), *p['e'])
    z = p['z'][0] + (p['z'][1] - p['z'][0]) * e
    c = [p['c'][0][i] + (p['c'][1][i] - p['c'][0][i]) * e for i in (0, 1)]
    P = S['P'][MOUTH[f]] if S.get('mouth') and FLAP else S['P'][0]
    return cam(P, z, c)

WIN_GLASS = (163, 504, 768, 1088)   # S9-window glass opening, native px (x0, y0, x1, y1), read off the 2x plate
WIN_OUT = 9                         # frames: 0.3 s
_wm = {}
def win_mask(S, f):
    """1 inside the window glass, 0 outside, 3 native px feather, on screen with the window shot's camera"""
    P = S['P'][0]
    if 'm' not in _wm:
        k = P.shape[1] / NAT_W; m = np.zeros(P.shape[:2], np.float32); x0, y0, x1, y1 = [round(v * k) for v in WIN_GLASS]
        m[y0:y1, x0:x1] = 1; _wm['m'] = cv2.GaussianBlur(m, (0, 0), 3 * k)[..., None].repeat(3, 2)
    z, c = S['camf'](f); return cam(np.ascontiguousarray(_wm['m'] * 255).astype(np.uint8), z, c)

def frame(f):
    act = [S for S in SHOTS if S['f'][0] <= f <= S['f'][1]]
    out = None
    for S in act:
        img = shot_frame(S, f)
        if out is None: out = img; continue
        a = S['f'][0]; prev_end = [T for T in SHOTS if T is not S and T['f'][0] < a and T['f'][1] >= f][0]['f'][1]
        al = sm((f - a + .5) / (prev_end - a + 1))
        if S['n'] == 'S9-window':   # QA fault 4: outside the window glass the wide is gone after 0.3 s; inside, the full 1 s dissolve
            ao = sm((f - a + .5) / WIN_OUT)
            m = win_mask(S, f); al = m * al + (1 - m) * max(al, ao)
        out = out * (1 - al) + img * al
    if DIP[0] <= f <= DIP[3]:   # dark dip, bottoms out at .14 between the two crossfade halves
        u = (f - DIP[0]) / (DIP[3] - DIP[0]); out = out * (1 - .86 * np.sin(np.pi * u) ** 1.5)
    if f < 15: out = out * sm((f + 1) / 16) ** 1.2                         # Scene 6 ends on black: rise from the same dark
    F0 = fr_(FE['fade_to_black'][0])
    if f >= F0: out = out * (1 - sm((f - F0 + 1) / (N - F0)))              # fade to black 45.8..47.0, black on the last frame
    return np.clip(out * 255 + .5, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    if WANT is not None:
        os.makedirs(STN, exist_ok=True)
        for f in WANT: cv2.imwrite(STN + 'f%04d.png' % f, frame(f))
        print('wrote', len(WANT)); sys.exit()
    if '--strip' in sys.argv:
        fr = []
        for part in sys.argv[sys.argv.index('--strip') + 1].split(','):
            v = [int(x) for x in part.split('-')]
            fr += list(range(v[0], v[1] + 1, v[2] if len(v) > 2 else 1)) if len(v) > 1 else v
        os.makedirs(STN + 'strip', exist_ok=True)
        for f in fr: cv2.imwrite(STN + 'strip/f%04d.png' % f, frame(f))
        sys.exit()
    os.makedirs('render', exist_ok=True); vid = STN + 's78n-video.mp4'; os.makedirs(STN, exist_ok=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                          '-video_track_timescale', '15360', '-an', vid], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f).tobytes())
        if f % 120 == 0: print(f, flush=True)
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-shortest', '-movflags', '+faststart', 'render/s78n-F.mp4'], check=True)
    print('done')
