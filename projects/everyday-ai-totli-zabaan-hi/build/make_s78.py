"""Reel eight Scenes 7+8, picture H1 (2026-11). 1080x1920, 30 fps, 1185 frames (39.50 s), piped straight into ffmpeg. Base: build/make_s6.py.
Plates: build/up-s78 (Real-ESRGAN animevideov3 x2 of board/chatgpt/s7-final, s8-final, s4-final/I7-socket, padded to 941x1672).
Mouth states for frame 7: build/s78_mouths.py -> build/s78/m-S8-07b2-rise-<i>.png (1 slight, 2 ba, 3 ai; 0 = the plate's own mouth).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_s78.py [--strip a-b[-step],..] [--noflap]"""
import os, sys, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE); os.chdir(PRJ)
W, H, FPS, N = 1080, 1920, 30, 1185
UP = 'build/up-s78/'; ST = 'build/s78/'
WAV = 'audio-s7/scene78-mix.wav'; TIM = json.load(open('audio-s7/scene78-timing.json'))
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
def load(n, zmax, ref=None, src=None):
    """2x plate (or mouth state 'src'), aligned onto plate 'ref' if given, pre-downscaled once (INTER_AREA) to what the max zoom needs."""
    im = cv2.imread(src) if src else raw(n).copy()
    if ref:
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
P8 = path(772, 878, (1.00, 1.07), ((470, 836), (510, 800)))                    # freeze -> back
P9 = path(862, 1019, (1.00, 1.05), ((470, 836), (480, 805)), .4, .4)           # tear
P10 = path(1004, 1092, (1.07, 1.00), ((470, 836), (470, 836)))                 # hands: the pull back starts
P10c = path(1074, 1141, (1.45, 1.00), ((418, 1035), (470, 836)), .12, .5)      # wide: pull out and up, eases to a stop

# shot: plate list, frames incl. overlaps, path; fade-in 'x' frames (crossfade length) taken from the overlap with the shot before
SHOTS = [
 dict(n='S7-01b-door',   f=(0, 82),     p=P1),
 dict(n='S7-02-her',     f=(68, 158),   p=P2a),
 dict(n='I7-socket',     f=(140, 199),  p=P2b),
 dict(n='S7-03a-crouch', f=(191, 303),  p=P3a),
 dict(n='S7-03b-plug',   f=(291, 339),  p=P3b),
 dict(n='S7-04a-sits',   f=(324, 408),  p=P4),
 dict(n='S7-04b-asleep', f=(390, 487),  p=P4, ref='S7-04a-sits'),
 dict(n='S8-05-morning', f=(442, 548),  p=P4, ref='S7-04a-sits'),
 dict(n='S8-06-face',    f=(532, 668),  p=P6),
 dict(n='S8-07a2-wake',  f=(652, 693),  p=P7),
 dict(n='S8-07b2-rise',  f=(678, 788),  p=P7, ref='S8-07a2-wake', mouth=1),
 dict(n='S8-08a-freeze', f=(772, 826),  p=P8),
 dict(n='S8-08b-back',   f=(810, 878),  p=P8, ref='S8-08a-freeze'),
 dict(n='S8-09b-tear',   f=(862, 1019), p=P9),
 dict(n='S8-10a-hands',  f=(1004, 1039),p=P10),
 dict(n='S8-10b-hold',   f=(1025, 1092),p=P10, ref='S8-10a-hands'),
 dict(n='S8-10c-wide',   f=(1074, 1184),p=P10c),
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

for S in SHOTS:
    zmax = max(S['p']['z'])
    S['P'] = [load(S['n'], zmax, S.get('ref'))]
    if S.get('mouth'):
        S['P'] += [load(S['n'], zmax, S.get('ref'), ST + 'm-%s-%d.png' % (S['n'], i)) for i in (1, 2, 3)]
for n, r in ALIGN: print('align', n, '->', r, 'cc %.3f' % ALIGN[(n, r)][1], np.round(ALIGN[(n, r)][0], 3).tolist())
RAW.clear()

def shot_frame(S, f):
    p = S['p']; a, b = p['f']; e = trap((f - a) / (b - a), *p['e'])
    z = p['z'][0] + (p['z'][1] - p['z'][0]) * e
    c = [p['c'][0][i] + (p['c'][1][i] - p['c'][0][i]) * e for i in (0, 1)]
    P = S['P'][MOUTH[f]] if S.get('mouth') and FLAP else S['P'][0]
    return cam(P, z, c)

def frame(f):
    act = [S for S in SHOTS if S['f'][0] <= f <= S['f'][1]]
    out = None
    for S in act:
        img = shot_frame(S, f)
        if out is None: out = img; continue
        a = S['f'][0]; prev_end = [T for T in SHOTS if T is not S and T['f'][0] < a and T['f'][1] >= f][0]['f'][1]
        al = sm((f - a + .5) / (prev_end - a + 1))
        out = out * (1 - al) + img * al
    if DIP[0] <= f <= DIP[3]:   # dark dip, bottoms out at .14 between the two crossfade halves
        u = (f - DIP[0]) / (DIP[3] - DIP[0]); out = out * (1 - .86 * np.sin(np.pi * u) ** 1.5)
    if f < 15: out = out * sm((f + 1) / 16) ** 1.2                         # Scene 6 ends on black: rise from the same dark
    if f >= 1155: out = out * (1 - sm((f - 1154) / (N - 1 - 1154)))        # fade to black 38.5..39.5
    return np.clip(out * 255 + .5, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    if '--strip' in sys.argv:
        fr = []
        for part in sys.argv[sys.argv.index('--strip') + 1].split(','):
            v = [int(x) for x in part.split('-')]
            fr += list(range(v[0], v[1] + 1, v[2] if len(v) > 2 else 1)) if len(v) > 1 else v
        os.makedirs(ST + 'strip', exist_ok=True)
        for f in fr: cv2.imwrite(ST + 'strip/f%04d.png' % f, frame(f))
        sys.exit()
    os.makedirs('render', exist_ok=True); vid = ST + 's78-video.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                          '-video_track_timescale', '15360', '-an', vid], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f).tobytes())
        if f % 120 == 0: print(f, flush=True)
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-shortest', '-movflags', '+faststart', 'render/s78-H1.mp4'], check=True)
    print('done')
