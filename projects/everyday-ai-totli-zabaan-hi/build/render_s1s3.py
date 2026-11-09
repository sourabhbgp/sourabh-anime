"""Reel eight, Scenes 1 to 3 picture build v1: approved colour frames + audio-s1-s3/mix-A.wav.

Run from the repo root:
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/render_s1s3.py          # render + mux
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/render_s1s3.py --stills 0 27 45 ...

Inputs: board/konte.json (cut plan), board/ekonte/*.png and board/frames/S1-01/02.png, upscaled once into build/up/
(Real-ESRGAN ncnn-vulkan, realesr-animevideov3: x4 for the two exterior frames, x3 for every panel; heavy media, not git).
No lip flap, no in-betweens, no video models. Camera moves only where the board names one:
  S1-01 push to the board end box (ease-in) | S1-02 dive through the window into S1-03a (one dolly, two planes, stop by
  2.0 s) | S1-09 static 4 degree whole-plate tilt | S1-10 slow few-percent push | S3-05 tall-plate tilt down the grey
  cord | S3-07 light-only dissolve 07a -> 07b. Every other cut is fixed; panels change by hard cut.
Panels inside a cut are registered to the cut's first panel (whole-frame similarity from SIFT on the static background;
no part warps), and the cut gets the smallest common zoom that keeps every panel covering the frame.
Frames are piped to ffmpeg (no PNGs on disk). Notes: render/S1-S3-NOTES.md
"""
import json, os, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
PRJ = os.path.dirname(HERE)
BOARD = os.path.join(PRJ, 'board')
UP = os.path.join(HERE, 'up')
OUT = os.path.join(PRJ, 'render')
WAV = os.path.join(PRJ, 'audio-s1-s3/mix-A.wav')
NAME = 's1-s3-v1'
W, H, FPS = 1080, 1920, 30
C = np.array([W / 2.0, H / 2.0])
N = 1740                                   # 58.00 s: S3 ends 56.25 (f1688); 11c holds over the S4 head of the mix

def F(t):
    return int(round(t * FPS))

# ---------------------------------------------------------------- the cut list (frames; times are mix seconds)
# (cut, start frame, [(panel, start frame)], camera)
CUTS = [
    ('S1-01', 0, [('S1-01', 0)], 'push101'),
    ('S1-02', 27, [('S1-02', 27)], 'dive'),                      # 0.90: hard cut on motion, then through the glass
    ('S1-03', 45, [('S1-03a', 45), ('S1-03b', 72)], 'dive'),     # 1.50 lands, stops by 2.0; 03b at 2.40 (board)
    ('S1-04', 90, [('S1-04a', 90), ('S1-04b', 93), ('S1-04c', 106)], 'fixed'),   # scrape 3.10, pat 3.55
    ('S1-05', 117, [('S1-05a', 117), ('S1-05b', 155), ('S1-05c', 193)], 'fixed'),  # 3.90; bai 5.19; bai 6.45
    ('S1-06', 228, [('S1-06a', 228), ('S1-06b', 282)], 'fixed'),  # 7.60 (line 7.85); 9.40
    ('S1-06R', 297, [('S1-06Ra', 297), ('S1-06Rb', 356)], 'fixed'),  # 9.90; her hand rises 11.88
    ('S1-07', 360, [('S1-07a', 360)], 'fixed'),                  # 12.00 (knock 12.13)
    ('S1-07F', 372, [('S1-07Fa', 372), ('S1-07Fb', 375)], 'fixed'),  # THE HIT 12.41
    ('S1-08', 384, [('S1-08a', 384), ('S1-08b', 393)], 'fixed'),  # 12.80; 13.10
    ('S1-09', 426, [('S1-09a', 426), ('S1-09b', 432)], 'tilt4'),  # 14.20; line 3 at 14.40
    ('S1-09M', 474, [('S1-09M', 474)], 'fixed'),                 # 15.80
    ('S1-10', 513, [('S1-10a', 513), ('S1-10b', 522), ('S1-10c', 525), ('S1-10d', 549), ('S1-10e', 558)], 'push110'),
    ('S1-11', 561, [('S1-11a', 561), ('S1-11b', 571), ('S1-11c', 601)], 'fixed'),  # 18.70; 19.03; creak 20.05
    ('S1-12', 609, [('S1-12a', 609), ('S1-12b', 613)], 'fixed'),  # 20.30; pats 20.45, 20.87, 21.30
    ('S1-13', 648, [('S1-13a', 648), ('S1-13b', 663)], 'fixed'),  # 21.60; 22.10; to 23.84
    ('S2-01', 715, [('S2-01a', 715), ('S2-01b', 751)], 'fixed'),  # 23.84; hand over the edge 25.05
    ('S2-02', 790, [('S2-02a', 790), ('S2-02b', 834)], 'fixed'),  # 26.34; rail creak 27.80
    ('S2-03', 880, [('S2-03a', 880), ('S2-03b', 903)], 'fixed'),  # 29.34; tablet tick 30.15
    ('S2-04', 925, [('S2-04a', 925), ('S2-04b', 970)], 'fixed'),  # 30.84; gives out 32.35
    ('S2-05', 1000, [('S2-05a', 1000), ('S2-05b', 1024)], 'fixed'),  # 33.34; lies back 34.15
    ('S2-06', 1075, [('S2-01a', 1075)], 'fixed'),                # 35.84 bookend
    ('S3-01', 1111, [('S3-01a', 1111), ('S3-01b', 1125)], 'fixed'),  # 37.04; lift 37.30; glass up 37.50
    ('S3-02', 1153, [('S3-02a', 1153), ('S3-02b', 1163)], 'fixed'),  # 38.44 spill 38.48; rim 38.78
    ('S3-03', 1183, [('S3-03a', 1183), ('S3-03b', 1227)], 'fixed'),  # 39.44 door 39.50; dabs from 40.95
    ('S3-04', 1273, [('S3-04a', 1273)], 'fixed'),                # 42.44, chirp 42.62
    ('S3-05', 1287, [('tilt', 1287), ('S3-05b', 1302), ('S3-05c', 1316)], 'tilt305'),  # tilt 42.90-43.40; charger 43.88
    ('S3-06', 1336, [('S3-06a', 1336)], 'fixed'),                # 44.54 (out 44.60)
    ('S3-07', 1360, [('S3-07a', 1360)], 'dissolve307'),          # 45.34; 07a -> 07b f1368-1407
    ('S3-08', 1420, [('S3-08a', 1420), ('S3-08b', 1462)], 'fixed'),  # 47.34; cable off 48.75
    ('S3-09', 1486, [('S3-09a', 1486)], 'fixed'),                # 49.54; cable tap 49.70
    ('S3-10', 1507, [('S3-10a', 1507), ('S3-10b', 1572)], 'fixed'),  # 50.24 pat 50.30, Be 50.45; bai 52.41
    ('S3-11', 1602, [('S3-11a', 1602), ('S3-11b', 1638), ('S3-11c', 1650)], 'fixed'),  # line 53.43; switch 54.61
]
DISS0, DISS1 = 1368, 1407                  # S3-07 light-only dissolve (45.60 to 46.90)
TILT0, TILT1 = 1287, 1302                  # S3-05 tilt (42.90 to 43.40), lands on 05b
DIVE_STOP = 60                             # camera stops on f60 (2.00 s)

def cut_of(t):
    for i, (name, a, panels, cam) in enumerate(CUTS):
        b = CUTS[i + 1][1] if i + 1 < len(CUTS) else N
        if a <= t < b:
            p = [x for x in panels if x[1] <= t][-1][0]
            return name, a, b, p, cam
    raise ValueError(t)

def src_path(panel):
    if panel in ('S1-01', 'S1-02'):
        return os.path.join(BOARD, 'frames', panel + '.png')
    if panel == 'plate':
        return os.path.join(BOARD, 'ekonte', 'S3-05-plate-tall.png')
    return os.path.join(BOARD, 'ekonte', panel + '.png')

def up_path(panel):
    return os.path.join(UP, os.path.basename(src_path(panel)))

def ensure_upscaled():
    os.makedirs(UP, exist_ok=True)
    need = {p for _, _, ps, _ in CUTS for p, _ in ps if p != 'tilt'} | {'plate', 'S1-03a', 'S3-05a', 'S3-07b'}
    for p in sorted(need):
        if os.path.exists(up_path(p)):
            continue
        ext = p in ('S1-01', 'S1-02')
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src_path(p), '-o', up_path(p), '-m', 'models',
                        '-n', 'realesr-animevideov3-x4' if ext else 'realesr-animevideov3-x3', '-s', '4' if ext else '3'],
                       cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)

# ---------------------------------------------------------------- images
_c = {}
def orig(p):
    k = 'o:' + p
    if k not in _c:
        _c[k] = cv2.imread(src_path(p))
    return _c[k]

def up(p):
    """upscaled image (uint8) and its factor against the original panel"""
    if p == 'plate' and 'platecomp' in _c:
        return _c['platecomp']
    k = 'u:' + p
    if k not in _c:
        im = cv2.imread(up_path(p)); o = orig(p)
        _c[k] = (im, im.shape[1] / o.shape[1])
    return _c[k]

def evict(keep):
    for k in list(_c):
        if k.startswith('u:') and k[2:] not in keep:
            del _c[k]

# ---------------------------------------------------------------- warping
def affine(s, look, rot_deg=0.0):
    """screen = C + s * R * (p - look), p in ORIGINAL panel px"""
    th = np.radians(rot_deg); c, si = np.cos(th), np.sin(th)
    A = s * np.array([[c, -si], [si, c]])
    b = C - A @ np.asarray(look, float)
    return np.hstack([A, b[:, None]])

def compose(A, B):
    """A after B, both 2x3"""
    A3 = np.vstack([A, [0, 0, 1]]); B3 = np.vstack([B, [0, 0, 1]])
    return (A3 @ B3)[:2]

def warp_up(p, M_orig, out_float=False):
    """render panel p (upscaled source) with a 2x3 that maps ORIGINAL px -> screen"""
    im, u = up(p)
    M = M_orig.copy(); M[:, :2] = M[:, :2] / u            # upscaled px -> screen
    eff = float(np.sqrt(abs(np.linalg.det(M[:, :2]))))
    src = im
    if eff < 0.98:                                         # downscale: pre-filter so the warp does not alias
        src = cv2.GaussianBlur(im, (0, 0), 0.45 * np.sqrt(1 / eff ** 2 - 1))
    out = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT,
                         borderValue=(255, 0, 255))
    cov = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), M, (W, H), flags=cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    gaps = int((cov < 250).sum())
    if out_float:
        return out.astype(np.float32) / 255.0, cov.astype(np.float32) / 255.0, gaps
    return out, gaps

def cover_scale(p):
    h, w = orig(p).shape[:2]
    return max(W / w, H / h)

def centre(p):
    h, w = orig(p).shape[:2]
    return np.array([w / 2.0, h / 2.0])

# ---------------------------------------------------------------- registration inside a cut
SIFT = cv2.SIFT_create(6000)
_feat = {}
def feat(p):
    if p not in _feat:
        g = cv2.cvtColor(orig(p), cv2.COLOR_BGR2GRAY)
        _feat[p] = SIFT.detectAndCompute(g, None)
    return _feat[p]

def register(p, ref, thr=1.5):
    """similarity mapping p's original px -> ref's original px (static background), or identity"""
    k1, d1 = feat(p); k2, d2 = feat(ref)
    m = cv2.BFMatcher().knnMatch(d1, d2, k=2)
    g = [a for a, b in m if a.distance < 0.7 * b.distance]
    if len(g) < 12:
        return np.hstack([np.eye(2), np.zeros((2, 1))]), dict(inliers=0, note='too few matches: identity')
    src = np.float32([k1[a.queryIdx].pt for a in g]); dst = np.float32([k2[a.trainIdx].pt for a in g])
    M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=thr)
    h, w = orig(p).shape[:2]
    pts = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1], [w / 2, h / 2, 1]], float)
    disp = float(np.abs(pts @ M.T - pts[:, :2]).max())
    s = float(np.hypot(M[0, 0], M[1, 0])); rot = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
    info = dict(inliers=int(inl.sum()), matches=len(g), scale=round(s, 4), rot=round(rot, 3), maxdisp_px=round(disp, 1))
    # applied only when the match is solid (40+ inliers, 15 %+ of the matches) and the jump is visible (4+ px)
    if int(inl.sum()) < 40 or inl.sum() < 0.15 * len(g) or disp < 4.0:
        info['applied'] = False
        return np.hstack([np.eye(2), np.zeros((2, 1))]), info
    info['applied'] = True
    return M, info

REG = {}        # panel-in-cut -> (2x3 to the cut reference, info)
CUT_ZOOM = {}   # cut -> extra zoom so every panel covers

REF_OF = {'S3-05': 'S3-05b', 'S3-09': 'S3-05b'}
# S3-01b is a whole-frame edit drawn about 6 % bigger than 01a: registering it needs a 1.11 zoom that pushes her face
# out of the left edge, so it is left as drawn (a visible jump at 37.50, listed for Sourabh)
NO_REG = {('S3-01', 'S3-01b')}

def setup_registration():
    log = {}
    for name, a, panels, cam in CUTS:
        ps = [p for p, _ in panels if p != 'tilt']
        ref = REF_OF.get(name, ps[0])
        for p in ps:
            key = (name, p)
            if p == ref or name in ('S1-01', 'S1-02') or (name == 'S1-03' and p == 'S1-03a') or key in NO_REG:
                REG[key] = (np.hstack([np.eye(2), np.zeros((2, 1))]), dict(ref=True))
            else:
                REG[key] = register(p, ref)
            log[f'{name}/{p} -> {ref}'] = REG[key][1]
    return log

# ---------------------------------------------------------------- the dive (S1-01, S1-02, S1-03)
# S1-01: board end box [22,30,50,50] %: zoom 2.0 toward (47 %, 55 %), ease-in (log rate 0.004 -> 0.047 per frame).
L101 = np.log(2.0); V0 = 0.004; V1 = 2 * L101 / 27 - V0
def cam101(t):
    L = V0 * t + (V1 - V0) * t * t / (2 * 27)
    z = np.exp(L); h = L / L101
    o = orig('S1-01'); hh, ww = o.shape[:2]
    look = np.array([ww * (0.5 + (0.47 - 0.5) * h), hh * (0.5 + (0.55 - 0.5) * h)])
    return affine(cover_scale('S1-01') * z, look)

# S1-02 facade (original px of frames/S1-02.png, 820x1457). Glass inside the frame bars: x 172-655, y 535-850;
# the camera goes through the pane right of the centre mullion (x 418-550, above the rail at y 780).
GLASS = (172, 535, 655, 850)
PW = np.array([484.0, 657.0])
D_GONE = 0.86                       # facade dropped once its clear pane covers the whole frame (checked per frame)
M_HERM = 2.6                         # dolly d(f27)=0 with d' = 2.6/33 per frame, d(f45) = 0.86, d(f60) = 1, d'(60) = 0

def dolly(t):
    u = min(max((t - 27) / 33.0, 0), 1)
    return 3 * u * u - 2 * u ** 3 + M_HERM * (u - 2 * u * u + u ** 3)

def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def ramp(t, a, b):
    return min(max((t - a) / float(b - a), 0.0), 1.0)

def facade_cam(t):
    d = dolly(t)
    s = cover_scale('S1-02') / max(1 - d, 1e-4)
    look = centre('S1-02') + (PW - centre('S1-02')) * smooth(d / 0.6)
    return affine(s, look), s, look

ROOM_END = None; ZR = None          # set by setup_dive()
REG03 = None

def room_cam(t):
    d = dolly(t)
    r = ROOM_END * (ZR - 1) / (ZR - d)
    _, s_f, look_f = facade_cam(t)
    pw_screen = C + s_f * (PW - look_f)
    s = cover_scale('S1-03a') * r
    M = affine(s, centre('S1-03a')); M[:, 2] += pw_screen - C
    return M

def hole_mask():
    if 'hole' in _c:
        return _c['hole']
    o = orig('S1-02').astype(np.float32) / 255
    x0, y0, x1, y1 = GLASS
    hole = np.zeros(o.shape[:2], np.uint8); hole[y0:y1, x0:x1] = 1
    dark = (o.max(2) < 75 / 255.0)
    b, g, r = o[..., 0], o[..., 1], o[..., 2]
    palm = (g > 0.85 * r) & (g > b + 0.08)
    # bars only, found by line statistics (so the drawn people inside never count as bars): mullion columns are dark
    # over most of the glass height above the rail, rail rows dark across most of the width, rail posts below y 780
    bars = np.zeros(o.shape[:2], bool)
    colf = dark[y0:780, x0:x1].mean(0)
    for i in np.where(colf > 0.8)[0]:
        bars[y0:y1, x0 + i] = True
    rowf = dark[y0:y1, x0:x1].mean(1)
    for j in np.where(rowf > 0.6)[0]:
        bars[y0 + j, x0:x1] = True
    postf = dark[790:y1, x0:x1].mean(0)
    for i in np.where(postf > 0.8)[0]:
        bars[780:y1, x0 + i] = True
    xx = np.arange(o.shape[1])[None, :]
    palm = palm & (xx < 260)
    solid = cv2.dilate((bars | palm).astype(np.uint8), np.ones((3, 3), np.uint8))
    hole = hole & (1 - solid)
    hole = cv2.morphologyEx(hole, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    _c['hole'] = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 0.8)
    return _c['hole']

def warp_mask(m, M):
    return cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)

def facade_screen_holes(t):
    """fraction of the frame NOT covered by the clear glass (i.e. facade still visible)"""
    M, _, _ = facade_cam(t)
    hm = warp_mask(hole_mask(), M)
    return int((hm < 0.995).sum())

def setup_dive():
    """room end scale: at least 1.03 and enough for the registered 03b to cover; ZR: smallest depth such that the
    room covers the glass on every frame the room is drawn and covers the frame once the facade is dropped"""
    global ROOM_END, ZR, REG03, FACADE_DROP
    REG03 = REG[('S1-03', 'S1-03b')][0]
    r = 1.03
    while True:
        M = compose(affine(cover_scale('S1-03a') * r, centre('S1-03a')), REG03)
        if warp_up('S1-03b', M)[1] == 0 or REG[('S1-03', 'S1-03b')][1].get('applied') is False:
            break
        r += 0.005
    ROOM_END = r
    FACADE_DROP = next(t for t in range(27, DIVE_STOP + 1) if facade_screen_holes(t) == 0)
    needs = {}
    for t in range(ROOM_FULL, DIVE_STOP + 1):
        if t < FACADE_DROP:
            Mf, _, _ = facade_cam(t)
            needs[t] = warp_mask(hole_mask(), Mf) > 0.01
        else:
            needs[t] = np.ones((H, W), bool)
    ones = np.ones(orig('S1-03a').shape[:2], np.float32)
    for z in np.arange(1.5, 40, 0.02):
        ZR = float(z); ok = True
        for t in range(ROOM_FULL, DIVE_STOP + 1):
            cov = warp_mask(ones, room_cam(t))
            if (cov[needs[t]] < 0.995).any():
                ok = False; break
        if ok:
            return
    raise RuntimeError('no room depth covers')

FACADE_DROP = None
ROOM_FULL = int(os.environ.get('ROOM_FULL', 38))   # from this frame the room covers all of the visible glass
WARM = np.array([0.55, 0.78, 1.0], np.float32)          # BGR amber glaze on the glass

def render_dive(t):
    """frames 27..59 (S1-02 and the first 15 frames of S1-03)"""
    Mr = room_cam(t)
    room, rcov, rg = warp_up('S1-03a', Mr, out_float=True)
    sig_r = 7.0 * (1 - smooth(ramp(t, 37, 46)))          # the room sharpens as the glass clears
    if sig_r > 0.05:
        room = cv2.GaussianBlur(room, (0, 0), sig_r)
    if t >= FACADE_DROP:
        return room, rg
    Mf, _, _ = facade_cam(t)
    fac, fcov, fg = warp_up('S1-02', Mf, out_float=True)
    hm = warp_mask(hole_mask(), Mf)[..., None]
    sig_d = 8.0 * smooth(ramp(t, 27, 33))                # the drawn interior hazes over
    drawn = cv2.GaussianBlur(fac, (0, 0), sig_d) if sig_d > 0.05 else fac
    x = smooth(ramp(t, 32, 37))                          # drawn interior -> the room, only inside the haze
    xr = x * rcov[..., None]                             # outside the room plane the haze stays (left panes, early)
    glass = drawn * (1 - xr) + room * xr
    glaze = 0.32 * smooth(ramp(t, 27, 33)) * (1 - smooth(ramp(t, 37, 45)))
    glass = glass * (1 - glaze) + (glass * WARM + 0.10) * glaze
    out = fac * (1 - hm) + glass * hm
    gaps = fg if t < FACADE_DROP else 0
    if t >= ROOM_FULL:
        gaps += int(((rcov < 0.995) & (hm[..., 0] > 0.01)).sum())
    return out, gaps

def render_dive_frame(t):
    out, gaps = render_dive(t)
    return np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8), gaps

# ---------------------------------------------------------------- the S3-05 tilt plate
# registrations measured on the originals (plate px = M * panel px); 05a: x 30-550, y 0-924; 05b: x 201-720, y 612-1535
def setup_plate():
    """the tall plate with 05a's and 05b's own pixels pasted where they differ from it (05b: his hand pulling the
    grey adapter), in the plate's upscaled space"""
    P, u = up('plate')
    Pf = P.astype(np.float32)
    info = {}
    for pnl in ('S3-05a', 'S3-05b'):
        M, inf = _plate_reg(pnl)
        info[pnl] = inf
        im, ui = up(pnl)
        Mu = M.copy(); Mu[:, :2] = Mu[:, :2] * u / ui; Mu[:, 2] *= u
        wp = cv2.warpAffine(im, Mu, (P.shape[1], P.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
        cov = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), Mu, (P.shape[1], P.shape[0]), flags=cv2.INTER_LINEAR)
        cov = cv2.erode(cov, np.ones((25, 25), np.uint8)).astype(np.float32) / 255
        dif = cv2.GaussianBlur(np.abs(wp.astype(np.float32) - Pf).max(2), (0, 0), 4)
        m = (dif > 22).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
        m = cv2.dilate(m, np.ones((31, 31), np.uint8))
        m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 6) * cov
        info[pnl]['pasted_pct'] = round(100 * float((m > 0.5).mean()), 2)
        Pf = Pf * (1 - m[..., None]) + wp.astype(np.float32) * m[..., None]
    _c['platecomp'] = (np.clip(Pf + 0.5, 0, 255).astype(np.uint8), u)
    _c['platereg'] = {k: _plate_reg(k)[0] for k in ('S3-05a', 'S3-05b')}
    return info

def _plate_reg(pnl):
    k = 'pr:' + pnl
    if k not in _c:
        kp1, d1 = feat(pnl); kp2, d2 = feat('plate')
        m = cv2.BFMatcher().knnMatch(d1, d2, k=2)
        g = [a for a, b in m if a.distance < 0.7 * b.distance]
        src = np.float32([kp1[a.queryIdx].pt for a in g]); dst = np.float32([kp2[a.trainIdx].pt for a in g])
        M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=2.0)
        _c[k] = (M, dict(inliers=int(inl.sum()), scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4),
                         rot=round(float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))), 3)))
    return _c[k]

def smoother(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)

def tilt_cam(t):
    """screen transform of the plate: from 05a's window to 05b's window (both drawn at 05a/05b's cover framing)"""
    MA = _c['platereg']['S3-05a']; MB = _c['platereg']['S3-05b']
    def win(Mp, pnl):
        # panel cover framing expressed on the plate: screen = cover(panel) o inverse(Mp)
        Mi = cv2.invertAffineTransform(Mp)
        return compose(affine(cover_scale(pnl), centre(pnl)), Mi)
    A = win(MA, 'S3-05a'); B = win(MB, 'S3-05b')
    A = A.copy(); A[1, 2] -= 1.5 * A[1, 1]          # start 1.5 plate px lower: the plate's top edge never shows
    e = smoother(ramp(t, TILT0, TILT1))
    return A * (1 - e) + B * e     # same scale (1.111 vs 1.110): a pure eased translation along the cord

# ---------------------------------------------------------------- per-cut camera for fixed and named moves
def cut_cam(name, t, a, b, panel):
    """2x3 mapping the cut REFERENCE panel's original px to screen"""
    ps = [p for p, _ in dict((c[0], c) for c in CUTS)[name][2] if p != 'tilt']
    ref = REF_OF.get(name, ps[0])
    z = CUT_ZOOM.get(name, 1.0)
    if name == 'S1-03':
        return affine(cover_scale('S1-03a') * ROOM_END, centre('S1-03a'))
    if name == 'S1-09':
        return affine(cover_scale(ref) * 1.125 * z, centre(ref), rot_deg=4.0)
    if name == 'S1-10':
        e = 0.5 - 0.5 * np.cos(np.pi * ramp(t, a, b - 1))
        return affine(cover_scale(ref) * z * (1 + (1 / 0.92 - 1) * e), centre(ref))
    return affine(cover_scale(ref) * z, centre(ref))

def setup_zooms():
    """smallest common zoom per fixed cut so every registered panel covers the frame"""
    for name, a, panels, cam in CUTS:
        if cam in ('push101', 'dive', 'tilt305') and name != 'S3-05':
            continue
        ps = [p for p, _ in panels if p != 'tilt']
        z = 1.0
        while True:
            CUT_ZOOM[name] = z
            bad = False
            for p in ps:
                M = compose(cut_cam(name, a, a, a + 10, p), REG[(name, p)][0])
                if warp_up(p, M)[1] > 0:
                    bad = True; break
            if name == 'S3-07' and not bad:
                M = cut_cam(name, a, a, a + 1, 'S3-07b')
                bad = warp_up('S3-07b', M)[1] > 0
            if not bad or z > 1.12:
                break
            z += 0.002
        evict(set())

_fixed = {}
def render(t):
    name, a, b, panel, cam = cut_of(t)
    if cam == 'push101':
        im, g = warp_up('S1-01', cam101(t)); return im, g, name, panel
    if name in ('S1-02', 'S1-03') and t < DIVE_STOP:
        im, g = render_dive_frame(t); return im, g, name, panel + (' (dive)' if name == 'S1-03' else '')
    if name == 'S3-05' and panel == 'tilt':
        if t < TILT1:
            im, g = warp_up('plate', tilt_cam(t)); return im, g, name, 'plate tilt'
    moving = cam in ('push110',)
    if name == 'S3-07':
        k = ('S3-07', 'a'); kb = ('S3-07', 'b')
        if k not in _fixed:
            M = cut_cam(name, a, a, b, 'S3-07a')
            _fixed[k] = warp_up('S3-07a', M, out_float=True)[::2]
            _fixed[kb] = warp_up('S3-07b', M, out_float=True)[::2]
        x = smooth(ramp(t, DISS0, DISS1))
        (A, ga), (B, gb) = _fixed[k], _fixed[kb]
        im = A * (1 - x) + B * x
        return np.clip(im * 255 + 0.5, 0, 255).astype(np.uint8), max(ga, gb), name, f'S3-07a/b dissolve {x:.2f}'
    key = (name, panel)
    if not moving and key in _fixed:
        return _fixed[key] + (name, panel)
    M = compose(cut_cam(name, t, a, b, panel), REG[(name, panel)][0])
    im, g = warp_up(panel, M)
    if not moving:
        _fixed[key] = (im, g)
    return im, g, name, panel

def mux(silent, out):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', WAV, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f'{N / FPS:.3f}',
                    '-movflags', '+faststart', out], check=True)

def setup():
    ensure_upscaled()
    reg = setup_registration()
    setup_dive()
    plate = setup_plate()
    setup_zooms()
    return reg, plate

def main():
    args = sys.argv[1:]
    reg, plate = setup()
    meta = dict(ROOM_END=ROOM_END, ZR=ZR, FACADE_DROP=FACADE_DROP, CUT_ZOOM=CUT_ZOOM,
                registration={k: v for k, v in reg.items()}, plate=plate)
    print(json.dumps(dict(ROOM_END=ROOM_END, ZR=ZR, FACADE_DROP=FACADE_DROP,
                          zooms={k: round(v, 3) for k, v in CUT_ZOOM.items() if v != 1.0}), indent=0))
    os.makedirs(OUT, exist_ok=True)
    if args[:1] == ['--stills']:
        sd = os.path.join(HERE, 'stills'); os.makedirs(sd, exist_ok=True)
        for s in args[1:]:
            t = int(s); im, g, name, p = render(t)
            cv2.imwrite(os.path.join(sd, f'f{t:04d}.png'), im); print(t, name, p, 'gaps', g)
        return
    silent = os.path.join(HERE, NAME + '-silent.mp4')
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow',
                            '-pix_fmt', 'yuv420p', '-r', str(FPS), silent], stdin=subprocess.PIPE)
    log = []; cur = None
    for t in range(N):
        name = cut_of(t)[0]
        if name != cur:            # free the previous cut's images
            _fixed.clear(); cur = name
            keep = {p for p, _ in dict((c[0], c) for c in CUTS)[name][2]} | {'S1-03a', 'S1-02', 'plate'}
            evict(keep)
        im, g, name, p = render(t)
        assert im.shape == (H, W, 3)
        enc.stdin.write(np.ascontiguousarray(im).tobytes())
        log.append(dict(f=t, cut=name, panel=p, gap_px=g))
        if t % 60 == 0:
            print(t, name, p, 'gaps', g, flush=True)
    enc.stdin.close(); enc.wait(); assert enc.returncode == 0
    meta['frames'] = log
    json.dump(meta, open(os.path.join(HERE, NAME + '-frames.json'), 'w'), indent=0, default=str)
    print('frames with gaps:', [x['f'] for x in log if x['gap_px'] > 0])
    mp4 = os.path.join(OUT, NAME + '.mp4')
    mux(silent, mp4)
    print('wrote', mp4)

if __name__ == '__main__':
    main()
