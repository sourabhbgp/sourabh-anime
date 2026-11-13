#!/usr/bin/env python3
"""cutcheck.py <cut.mp4 | folder of frame PNGs> [--spec <spec.json>] [--frames N] [--out <json>]
The machine gate for one cut. Prints PASS / FAIL / SKIP rows with 0-based frame numbers, writes <cut>-cutcheck.json,
exits 1 on any FAIL. Run: prod/lib/py prod/lib/cutcheck.py render/cuts/S1-26.mp4 --spec video/s1-prod/s1-26/spec.json

Always (picture only):  format, length (against --spec or --frames), black, flash, duplicate, dropped.
With --spec (the s1comp spec; layer files in assets/ beside it): planned swaps on screen, and per figure layer
(layers marked "figure": true): matte (holes, dead-straight outline, cut by its box), registration, centroid and scale
between drawings, tone step at swaps, held slide (a figure layer jumping as a whole with its drawing held), print (the
same character's consecutive drawings share line art, also when one sits in a door or sheet layer), plate changed
outside the mattes. Layers are measured where their own slide / scale / turn puts them; a travelling multiply layer is
measured under, not masked out. A spec with only cam + plate still gets the on-screen checks: the figure is then
measured as the picture's difference from the plate seen through the camera.
It measures; it does not judge drawing. The eye check (1:1 crops and one strip) stays."""
import glob, json, math, os, subprocess, sys
import numpy as np, cv2
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s1comp import cam_at, layer_box, states, pick, key, layer_tf
from s1lib import matte_report, inked

# ---- thresholds (analysis picture = 960x540, so 1 px here = 2 px of the render; plate px where said)
AW, AH = 960, 540
SIZE, FPS = (1920, 1080), 24.0
BLACK_LUMA = 3.0        # mean luma under this = black frame (allowed only inside a fade to or from black)
FLASH_LUMA = 6.0        # one frame brighter or darker than BOTH neighbours by this = flash
MOVE_MIN = 0.15         # block change under this = that block is not moving (no duplicate / drop verdict from it)
DUP_RATIO = 0.4         # whole-picture step under 0.4 x its neighbours' = duplicate frame (approved cuts: 0.85 and up)
DROP_RATIO = 1.4        # whole-picture step over 1.4 x its neighbours' = dropped frame or camera jerk (approved: up to 1.18; a real drop: 1.67)
FADE_STEP = 0.4         # luma step per frame over this = fade / dissolve / big swap: no duplicate or drop verdict there
SWAP_AREA = 400         # hard-changed px that count as a drawn swap on screen (whole picture)
SWAP_FRAC, SWAP_MIN = 0.01, 40   # a planned figure swap also counts when the px changed near the figure reach SWAP_FRAC x the figure's
                        # area on screen (never under SWAP_MIN): a head tip on a 520 px figure changes about 330 px
GLIDE_PX = 1.5          # a figure layer carried as a whole by over this (3 px of the render) in one frame, drawing held = a held slide
PRINT_SEARCH = 48       # px: how far from its own place a figure is looked for inside another layer's drawings
PRINT_FRAC = 0.6        # share of the figure's drawing found in the picture (blurred colour within 40 levels) over which it is "there"
FIG_DIFF = 22           # picture vs plate difference (0..255) that counts as figure
FIG_MIN = 80            # figure pieces under this many px are ignored
CENTROID_MAX = 0.12     # gross backstop: centroid jump between two drawings that share no line art / the figure's bbox diagonal
SCALE_MAX = 1.35        # gross backstop: figure area ratio between two drawings that share no line art
REG_PX, REG_RESP = 1.0, 0.30   # held line art displaced across a swap by over REG_PX px (2 px of the render); phase-correlation
                               # confidence under REG_RESP = the two drawings share no line art (approved edits 0.52 up, fresh drawings 0.19 down)
TONE_STEP = 4.0         # median colour step (0..255) of the held part of the figure across a swap
STRAIGHT_PX = 100       # dead-straight matte outline with no ink line along it, plate px (layer files); on screen: STRAIGHT_SCREEN px
STRAIGHT_SCREEN = 50
HOLE_PX = 100           # px in pinholes (enclosed transparent pieces under 150 px each) of a figure matte, where not plate (layer files, plate px)
PLATE_OUT = 150         # px of picture that differ from the plate away from every declared layer and kit zone
NEAR = 24               # px: how far from a figure / layer still counts as that layer

def load(p):
    """-> frames uint8 [N, 540, 960, 3], meta (None for a folder)."""
    if os.path.isdir(p):
        fs = sorted(glob.glob(os.path.join(p, '*.png')))
        return np.stack([cv2.cvtColor(cv2.resize(cv2.imread(f), (AW, AH), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB) for f in fs]), None
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate,nb_frames', '-of', 'json', p], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]; a, b = s['r_frame_rate'].split('/')
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=%d:%d:flags=area' % (AW, AH), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, AH, AW, 3), {'size': (s['width'], s['height']), 'fps': int(a) / int(b), 'nb_frames': int(s.get('nb_frames', 0))}
def spans(fs):
    """[3,4,5,9] -> '3-5, 9'"""
    fs = sorted(set(fs)); out = []; i = 0
    while i < len(fs):
        j = i
        while j + 1 < len(fs) and fs[j + 1] == fs[j] + 1: j += 1
        out.append('%d' % fs[i] if i == j else '%d-%d' % (fs[i], fs[j])); i = j + 1
    return ', '.join(out)
def project(img, per_plate_px, S, f, interp=cv2.INTER_LINEAR):
    """a plate-space image (per_plate_px = its px per plate px) seen through the camera at frame f, at analysis size."""
    s, cx, cy, rot = cam_at(S, f); r = math.radians(rot); k = AW / SIZE[0]
    R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]) * s * k
    t = np.array([AW / 2, AH / 2]) - R @ np.array([cx, cy])
    return cv2.warpAffine(img, np.float32(np.hstack([R / per_plate_px, t[:, None]])), (AW, AH), flags=interp)
def camM(S, g):
    """camera at frame g as (R, t): analysis px = R @ plate px + t."""
    s, cx, cy, rot = cam_at(S, g); r = math.radians(rot); k = AW / SIZE[0]
    R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]) * s * k; return R, np.array([AW / 2, AH / 2]) - R @ np.array([cx, cy])
def cam_shift(S, f, x, y):
    """how far the camera alone carries the picture point at analysis px (x, y) from frame f-1 to frame f."""
    (Ra, ta), (Rb, tb) = camM(S, f - 1), camM(S, f); p = np.linalg.solve(Ra, np.array([x, y]) - ta); return Rb @ p + tb - np.array([x, y])
def clean(m, minsize=FIG_MIN):
    m = ndi.binary_opening(m, iterations=1); lab, k = ndi.label(m)
    return np.isin(lab, 1 + np.where(ndi.sum(m, lab, range(1, k + 1)) > minsize)[0]) if k else m
def straight_screen(m, rot, lum):
    """longest near-vertical or near-horizontal straight outline segment of a screen mask that has no ink line along it
    (Hough; the camera turn allowed for)."""
    e = ((m ^ ndi.binary_erosion(m)) & ~inked(lum, 5)).astype(np.uint8) * 255
    L = cv2.HoughLinesP(e, 1, np.pi / 720, int(STRAIGHT_SCREEN * 0.8), minLineLength=STRAIGHT_SCREEN, maxLineGap=1); best = (0, None)
    for x0, y0, x1, y1 in (L.reshape(-1, 4) if L is not None else []):
        if min(x0, x1) < 3 or max(x0, x1) > AW - 4 or min(y0, y1) < 3 or max(y0, y1) > AH - 4: continue      # the frame edge is not a matte
        a = (math.degrees(math.atan2(y1 - y0, x1 - x0)) - rot) % 90; n = math.hypot(x1 - x0, y1 - y0)
        if min(a, 90 - a) < 1.5 and n > best[0]: best = (int(n), (int(x0), int(y0), int(x1), int(y1)))
    return best

def check(path, spec=None, plan=None):
    F, meta = load(path); N = len(F); rows = []
    def row(name, ok, detail, frames=()): rows.append({'check': name, 'result': 'SKIP' if ok is None else 'PASS' if ok else 'FAIL', 'detail': detail, 'frames': [int(f) for f in frames]})
    S = json.load(open(spec)) if spec else None; adir = os.path.join(os.path.dirname(os.path.abspath(spec)), 'assets') if spec else None
    L = F.astype(np.float32) @ np.float32([.3, .59, .11]); lum = L.mean((1, 2)); D = np.abs(np.diff(L, axis=0)); dl = np.abs(np.diff(lum))
    # ---- format, length
    if meta: row('format', meta['size'] == SIZE and meta['fps'] == FPS and meta['nb_frames'] in (0, N), '%dx%d, %g fps, %d frames decoded (header says %d)' % (*meta['size'], meta['fps'], N, meta['nb_frames']))
    else: row('format', None, 'a folder of frames: size and rate not checked')
    plan = S['frames'] if S else plan
    row('length', None if plan is None else N == plan, '%d frames = %.3f s%s' % (N, N / FPS, '' if plan is None else ', plan %d' % plan))
    # ---- black, flash
    fade = set()
    if S and (S.get('kit') or {}).get('fade_black'): fade = set(range(S['kit']['fade_black'][0], N))
    blk = [f for f in range(N) if lum[f] < BLACK_LUMA]
    if blk and not S:      # no spec: black is fine only as a head or tail the picture fades into
        tail = [f for f in blk if all(lum[g] < BLACK_LUMA for g in range(f, N))]; head = [f for f in blk if all(lum[g] < BLACK_LUMA for g in range(0, f + 1))]
        if tail and tail[0] >= 4 and all(lum[g] >= lum[g + 1] - 0.05 for g in range(tail[0] - 4, tail[0])): fade |= set(tail)
        if head and head[-1] + 4 < N and all(lum[g] <= lum[g + 1] + 0.05 for g in range(head[-1], head[-1] + 4)): fade |= set(head)
    bad = [f for f in blk if f not in fade]
    row('black', not bad, 'black frames: %s%s' % (spans(blk) or 'none', ' (fade)' if blk and not bad else ''), bad)
    fl = [f for f in range(1, N - 1) if min(lum[f] - lum[f - 1], lum[f] - lum[f + 1]) > FLASH_LUMA or max(lum[f] - lum[f - 1], lum[f] - lum[f + 1]) < -FLASH_LUMA]
    row('flash', not fl, 'one-frame luma spikes: %s (largest luma step in the cut %.1f)' % (spans(fl) or 'none', dl.max(initial=0)), fl)
    # ---- duplicate, dropped: each 60 px block's step against the same block in the 6 neighbouring steps; the median over moving blocks
    B = D.reshape(N - 1, AH // 60, 60, AW // 60, 60).mean((2, 4)).reshape(N - 1, -1); ratio = np.ones(N - 1)
    for i in range(N - 1):
        nb = [j for j in range(max(0, i - 3), min(N - 1, i + 4)) if j != i and dl[j] <= FADE_STEP]      # fade steps are no baseline
        if len(nb) < 3 or dl[i] > FADE_STEP: continue
        base = np.median(B[nb], 0); mv = base > MOVE_MIN
        if mv.sum() >= 20: ratio[i] = np.median(B[i][mv] / base[mv])
    dup = [i + 1 for i in range(N - 1) if ratio[i] < DUP_RATIO]; drop = [i + 1 for i in range(N - 1) if ratio[i] > DROP_RATIO]
    moving = 'picture moves' if (np.median(B, 0) > MOVE_MIN).sum() >= 20 else 'locked picture: nothing to judge'
    row('duplicate', not dup, 'step ratio min %.2f at f%d (%s)' % (ratio.min(), ratio.argmin() + 1, moving), dup)
    row('dropped', not drop, 'step ratio max %.2f at f%d' % (ratio.max(), ratio.argmax() + 1), drop)
    # ---- drawn swaps seen on screen (hard local change over the camera's own baseline)
    def changed(i):
        nb = [j for j in range(max(0, i - 4), min(N - 1, i + 5)) if j != i]
        return ndi.binary_opening((D[i] > 24) & (D[i] > 3 * ndi.maximum_filter(np.percentile(D[nb], 25, axis=0), 5) + 6), iterations=1)
    seen = {i + 1: a for i in range(N - 1) if (a := int(changed(i).sum())) >= SWAP_AREA}
    if not S:
        row('swaps', None, 'seen at f%s; figure checks need --spec' % (spans(seen) or ' none'))
        return rows
    # ---- with the spec
    figs = [l for l in S['layers'] if l.get('figure')]; plate = S['layers'][0]
    planned = sorted({f for l in S['layers'] if 'sched' in l for f, _ in l['sched'] if 0 < f < N})
    figswaps = sorted({f for l in figs for f, n in l['sched'] if 0 < f < N}) if figs else sorted(seen)
    free = {f for l in figs if l.get('free') for f, _ in l['sched']} | set(S.get('free') or [])
    swaps_at = len(rows); files = {}
    def img(l, n):
        k = states(l)[n][0]
        if k not in files: files[k] = cv2.imread(os.path.join(adir, k), cv2.IMREAD_UNCHANGED)
        return files[k]
    def rgba(l, n):
        im = img(l, n); return None if im is None or im.ndim < 3 or im.shape[2] < 4 else im
    def state(l, f): return '' if 'src' in l else pick(l['sched'], f)
    def trav(l): return any(l.get(k) for k in ('slide', 'scale', 'rot', 'par', 'breath'))
    def lmat(l, n, f):
        """2x3 matrix: px of state n's file -> plate px at frame f (box, state offset, the layer's own slide, scale, turn)."""
        x, y, w, h = layer_box(S, l); _, sx, sy = states(l)[n]; im = img(l, n)
        ih_, iw_ = im.shape[:2] if im is not None else (h or S['ih'], w or S['iw']); w, h = w or iw_, h or ih_
        dx, dy, r, sc = layer_tf(S, l, f); r = math.radians(r); ox, oy = l.get('origin') or [x + w / 2, y + h / 2]
        A = sc * np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]); O = np.array([ox + sx, oy + sy])
        return np.hstack([A * [w / iw_, h / ih_], (A @ (np.array([x + sx, y + sy]) - O) + O + [dx, dy])[:, None]]), (int(iw_), int(ih_))
    def alpha(l, n):
        im = img(l, n)
        if im is None: return None
        if l.get('blend') == 'multiply': return ((im if im.ndim == 2 else cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY)) < 235).astype(np.float32)
        return im[..., 3].astype(np.float32) / 255 if im.ndim == 3 and im.shape[2] == 4 else None
    Q = (S['ih'] // 4 + 1, S['iw'] // 4 + 1)                     # quarter-size plate canvas for layer zones
    def put(c, a, x, y):
        """max a plate-px mask a (top left at x, y) into the quarter canvas c."""
        a = a[max(0, -int(y)):, max(0, -int(x)):]; x, y = max(0, int(x)) // 4, max(0, int(y)) // 4
        q = cv2.resize(a, (max(1, a.shape[1] // 4), max(1, a.shape[0] // 4)), interpolation=cv2.INTER_AREA)[:Q[0] - y, :Q[1] - x]
        c[y:y + q.shape[0], x:x + q.shape[1]] = np.maximum(c[y:y + q.shape[0], x:x + q.shape[1]], q)
    def canvas(f, want):
        """the layers picked by want(layer), as they stand at frame f (their own slide, scale, turn applied), on the quarter canvas."""
        c = np.zeros(Q, np.float32)
        for l in S['layers'][1:]:
            n = state(l, f)
            if n is None or not want(l): continue
            M, (iw_, ih_) = lmat(l, n, f); a = alpha(l, n)
            if a is None: a = np.ones((ih_, iw_), np.float32)                  # no alpha: its whole box
            a = cv2.resize(a, (max(1, iw_ // 4), max(1, ih_ // 4)), interpolation=cv2.INTER_AREA)
            M = 0.25 * M; M[:, 0] *= iw_ / a.shape[1]; M[:, 1] *= ih_ / a.shape[0]
            c = np.maximum(c, cv2.warpAffine(a, np.float32(M), (Q[1], Q[0]), flags=cv2.INTER_LINEAR))
        return c
    def declared(f):
        """screen zone of every non-figure layer and kit item at frame f, dilated by NEAR. A travelling multiply layer is
        not a zone: the picture is measured under it (plate_at)."""
        c = canvas(f, lambda l: not l.get('figure') and not (l.get('blend') == 'multiply' and trav(l))); K = S.get('kit') or {}
        for b in [[m['x'] - m['w'] / 2, m['y'] - m['h'], m['x'] + m['w'] / 2, m['y']] for m in K.get('steam') or []] + (S.get('ignore') or []):
            put(c, np.ones((int(b[3] - b[1]), int(b[2] - b[0])), np.float32), b[0], b[1])
        return ndi.binary_dilation(project(c, 0.25, S, f) > 0.02, iterations=NEAR)
    P = cv2.cvtColor(cv2.imread(os.path.join(adir, plate['src'])), cv2.COLOR_BGR2RGB); P = cv2.resize(P, (S['iw'] // 2, S['ih'] // 2), interpolation=cv2.INTER_AREA)
    def plate_at(f):
        """the plate (half size) with every travelling multiply layer on it as it stands at frame f."""
        o = P
        for l in S['layers'][1:]:
            n = state(l, f)
            if n is None or l.get('blend') != 'multiply' or not trav(l) or img(l, n) is None: continue
            g = img(l, n); g = (cv2.cvtColor(g, cv2.COLOR_GRAY2RGB) if g.ndim == 2 else g[..., 2::-1]).astype(np.float32) / 255
            m = cv2.warpAffine(g, np.float32(0.5 * lmat(l, n, f)[0]), (P.shape[1], P.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(1, 1, 1))
            o = o * (1 - (key(l['op'], f) if l.get('op') else 1.0) * (1 - m))
        return o
    memo = {}; fmemo = {}
    def observed(f):
        """where the picture at frame f is not the plate (hard difference)."""
        if f not in memo:
            a = ndi.gaussian_filter(F[f].astype(np.float32), (1, 1, 0)); b = ndi.gaussian_filter(project(plate_at(f), 0.5, S, f).astype(np.float32), (1, 1, 0))
            memo[f] = clean(np.abs(a - b).max(2) > FIG_DIFF)
        return memo[f]
    have = any(rgba(l, n) is not None for l in figs for _, n in l['sched'] if n is not None)
    def figure(f):
        """the figure on screen at frame f: the figure layers' own mattes when the files are there, else what is not
        plate and not a declared non-figure layer or kit zone."""
        if f not in fmemo: fmemo[f] = project(canvas(f, lambda l: l.get('figure')), 0.25, S, f) > 0.5 if have else observed(f) & ~declared(f)
        return fmemo[f]
    def carry(l, f, x, y):
        """shift of the picture point at analysis px (x, y) from frame f-1 to f: the camera, plus layer l's own move when given."""
        (Ra, ta), (Rb, tb) = camM(S, f - 1), camM(S, f); p = np.linalg.solve(Ra, np.array([x, y]) - ta); n = state(l, f - 1) if l else None
        if n is not None:
            A, B = lmat(l, n, f - 1)[0], lmat(l, n, f)[0]; p = B[:, :2] @ np.linalg.solve(A[:, :2], p - A[:, 2]) + B[:, 2]
        return Rb @ p + tb - np.array([x, y])
    def shown(f): return next((l for l in figs if state(l, f - 1) is not None and state(l, f) is not None), None) if have else None
    # ---- a figure layer that jumps as a whole with the drawing held (a step done as a slide: reads as a glide)
    jumps = []
    for l in figs:
        if not have or not trav(l) or l.get('free'): continue
        x, y, w, h = layer_box(S, l); q = np.array([x + (w or 0) / 2, y + (h or 0) / 2])
        for f in range(1, N):
            if state(l, f) is not None and state(l, f) == state(l, f - 1) and f not in free:
                Ra, ta = camM(S, f - 1); pa = Ra @ q + ta
                if np.hypot(*(carry(l, f, *pa) - cam_shift(S, f, *pa))) > GLIDE_PX: jumps.append(f)
    checks = sorted(set(figswaps) | set(jumps))
    # ---- planned swaps: seen in the whole picture, or near the figure over a floor that scales with the figure's size on screen
    sn_ = []; missing = []
    for f in (figswaps if figs else []):
        a = int((changed(f - 1) & ndi.binary_dilation(figure(f) | figure(f - 1), iterations=NEAR)).sum())
        fl = int(min(SWAP_AREA, max(SWAP_MIN, SWAP_FRAC * max(figure(f).sum(), figure(f - 1).sum())))); sn_.append('f%d %d/%d' % (f, a, fl))
        if f not in seen and a < fl: missing.append(f)
    rows.insert(swaps_at, None); row('planned swaps', not missing, 'planned %s; seen in the whole picture (%d px up) %s; figure swaps, changed px near the figure / floor for its size: %s' % (spans(planned) or 'none', SWAP_AREA, spans(seen) or 'none', '; '.join(sn_) or 'none'), missing)
    rows[swaps_at] = rows.pop()
    PF = None
    # ---- layer files: matte (dead-straight outline, cut by its box, pinholes)
    mfail = []; mnote = []
    for l in figs:
        done = set()
        for f, n in l['sched']:
            if n is None or n in done or (im := rgba(l, n)) is None: continue
            if PF is None: PF = cv2.resize(cv2.imread(os.path.join(adir, plate['src'])), (S['iw'], S['ih'])).astype(np.float32)
            done.add(n); h, w = im.shape[:2]; x, y, bw, _ = layer_box(S, l); x = int(x + states(l)[n][1]); y = int(y + states(l)[n][2]); a = im[..., 3].astype(np.float32) / 255
            pl = PF[max(0, y):y + h, max(0, x):x + w]; ok_size = not bw or int(bw) == w      # a layer drawn at its own size can be held against the plate
            X = im[max(0, -y):, max(0, -x):, :3].astype(np.float32)[:pl.shape[0], :pl.shape[1]]; a2 = a[max(0, -y):, max(0, -x):][:pl.shape[0], :pl.shape[1]]
            r = matte_report(a2, None, X[..., ::-1], pl[..., ::-1], STRAIGHT_PX, HOLE_PX, l.get('rigid', False)) if ok_size else matte_report(a, None, None, None, STRAIGHT_PX, HOLE_PX, l.get('rigid', False))
            b = a > 0.5; side = np.zeros_like(b)                  # a box side that is not the picture edge must not cut the figure
            if x > 0: side[:, 0] = True
            if y > 0: side[0] = True
            if x + w < S['iw']: side[:, -1] = True
            if y + h < S['ih']: side[-1] = True
            cl = int((b & side).sum()); mnote.append('%s:%s holes %d straight %d cut %d' % (l['id'], n, r['holes'], r['straight'], cl))
            if not r['ok'] or cl: mfail += [g for a2_, n2 in l['sched'] if n2 == n for g in range(a2_, next((a3 for a3, _ in l['sched'] if a3 > a2_), N))]
    # ---- on screen, at every figure swap: registration (line art of the held figure), centroid and scale when the two
    # drawings share no line art, straight outline when there are no layer files, tone of the held figure
    rfail, cfail, sfail, tfail, stfail, bfail = [], [], [], [], [], []; rn, cn, sn, tn, stn = [], [], [], [], []
    hp = lambda g: g - ndi.gaussian_filter(g, 3)
    for f in [0] + checks:
        m = figure(f); s_, _, _, rot = cam_at(S, f)
        if not have and m.sum() >= FIG_MIN:
            n, seg = straight_screen(m, rot, L[f]); stn.append('f%d %d' % (f, n))
            if n >= STRAIGHT_SCREEN: stfail += list(range(f, next((h for h in checks if h > f), N)))
        if f == 0: continue
        pm = figure(f - 1); both = pm & m
        if both.sum() < 400 or m.sum() < FIG_MIN or pm.sum() < FIG_MIN: continue
        w = ndi.gaussian_filter(ndi.binary_erosion(both, iterations=2).astype(np.float32), 2)
        (dx, dy), resp = cv2.phaseCorrelate((hp(L[f - 1]) * w).astype(np.float32), (hp(L[f]) * w).astype(np.float32))
        ya, xa = np.where(pm); yb, xb = np.where(m); diag = math.hypot(np.ptp(xa), np.ptp(ya)); cs = carry(shown(f), f, xa.mean(), ya.mean()); d = math.hypot(dx - cs[0], dy - cs[1])
        c = math.hypot(xb.mean() - xa.mean(), yb.mean() - ya.mean()) / max(diag, 1); sc = m.sum() / pm.sum()
        rn.append('f%d %.1f px r%.2f' % (f, d, resp)); cn.append('f%d %.3f' % (f, c)); sn.append('f%d %.2f' % (f, sc))
        if resp >= REG_RESP and d > REG_PX and f not in free: rfail.append(f)
        if resp < REG_RESP:                                      # no shared line art: a new drawing, not an edit of the base
            if f not in free: bfail.append(f)
            if c > CENTROID_MAX: cfail.append(f)
            if not 1 / SCALE_MAX <= sc <= SCALE_MAX: sfail.append(f)
        hard = np.abs(F[f].astype(np.float32) - F[f - 1]).max(2) > 24
        held = ndi.binary_erosion(both, iterations=3) & ~ndi.binary_dilation(hard, iterations=4)
        if held.sum() >= 400:
            step = float(np.abs(np.median((F[f].astype(np.float32) - F[f - 1])[held], 0)).max()); tn.append('f%d %.1f' % (f, step))
            if step > TONE_STEP: tfail.append(f)
    if have: row('matte', not mfail, '; '.join(mnote), mfail)
    else: row('matte', not stfail, 'no figure layer files: straight outline on screen (px, limit %d): %s. Pinholes and box cuts not checked' % (STRAIGHT_SCREEN, '; '.join(stn) or 'no figure'), stfail)
    fr = ' (swaps marked free: %s)' % spans(free) if free else ''
    row('registration', not rfail, 'shift of the held line art at swaps beyond the camera move, px at 960 wide, and confidence (limit %.1f px at r %.2f up): %s%s' % (REG_PX, REG_RESP, '; '.join(rn) or 'no swap', fr), rfail)
    row('one base', not bfail, 'swaps where the two drawings share no line art (r under %.2f), so the new one is not an edit of the base: %s%s' % (REG_RESP, spans(bfail) or 'none', fr), bfail)
    row('centroid', not cfail, 'gross backstop, judged where r is under %.2f: figure centroid jump / figure diagonal (limit %.2f): %s' % (REG_RESP, CENTROID_MAX, '; '.join(cn) or 'no swap'), cfail)
    row('scale', not sfail, 'gross backstop, judged where r is under %.2f: figure area ratio (limit %.2f): %s' % (REG_RESP, SCALE_MAX, '; '.join(sn) or 'no swap'), sfail)
    row('tone step', not tfail, 'median colour step of the held figure at swaps (limit %.1f): %s' % (TONE_STEP, '; '.join(tn) or 'no held figure'), tfail)
    row('held slide', not jumps, 'a figure layer carried as a whole by over %.1f px (at 960 wide) in one frame with its drawing held; a step is a part edit, not a slide: %s' % (GLIDE_PX, spans(jumps) or 'none'), jumps)
    # ---- print: consecutive drawings of one character share the held line art, whichever layer they are drawn in
    prfail = []; prn = []
    for l in figs:
        first = next(((f, n) for f, n in l['sched'] if n is not None and rgba(l, n) is not None), None)
        if l.get('free') or not first: continue
        li = S['layers'].index(l)
        def place(f, f0=first[0], n0=first[1], l=l, li=li):
            """the character's matte on screen at frame f. Its own layer shown: that matte (less what lies over it). Layer
            off: its first drawing is looked for in the picture up to PRINT_SEARCH px from its place (it may sit in a door
            or sheet layer); None when it is not there."""
            if state(l, f) is not None:
                over = canvas(f, lambda x: S['layers'].index(x) > li and not x.get('figure') and x.get('blend') != 'multiply' and alpha(x, state(x, f)) is not None)
                return (project(canvas(f, lambda x: x is l), 0.25, S, f) > 0.5) & ~(project(over, 0.25, S, f) > 0.3)
            im = rgba(l, n0); M = 0.5 * lmat(l, n0, max(f, f0))[0]
            t = project(cv2.warpAffine(im, np.float32(M), (S['iw'] // 2, S['ih'] // 2), flags=cv2.INTER_AREA), 0.5, S, f); m = t[..., 3] > 127
            if m.sum() < FIG_MIN: return None
            ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; R = PRINT_SEARCH
            m = ndi.binary_erosion(m, iterations=2); mk = np.repeat(m[y0:y1, x0:x1, None], 3, 2).astype(np.float32)
            T = cv2.GaussianBlur(t[y0:y1, x0:x1, 2::-1].astype(np.float32), (0, 0), 4)
            I = cv2.copyMakeBorder(cv2.GaussianBlur(F[f].astype(np.float32), (0, 0), 4), R, R, R, R, cv2.BORDER_REPLICATE)[y0:y1 + 2 * R, x0:x1 + 2 * R]
            res = cv2.matchTemplate(I, T, cv2.TM_SQDIFF, mask=mk); j = np.unravel_index(res.argmin(), res.shape); rms = math.sqrt(max(res[j], 0) / mk.sum())
            fr = float(((np.abs(I[j[0]:j[0] + T.shape[0], j[1]:j[1] + T.shape[1]] - T).max(2) < 40) & m[y0:y1, x0:x1]).sum() / max(m.sum(), 1))
            place.rms[f] = fr
            return None if fr < PRINT_FRAC else np.roll(m, (j[0] - R, j[1] - R), (0, 1))
        place.rms = {}; marks = [first[0]] if first[0] > 0 else []
        for f in planned:
            a, b = place(f - 1), place(f)
            if a is None or b is None: continue
            both = ndi.binary_erosion(a & b, iterations=2); marks.append(f)
            if both.sum() < 200:
                prn.append('f%d apart' % f); prfail += [] if f in free else [f]; continue
            w = ndi.gaussian_filter(both.astype(np.float32), 2)
            (dx, dy), resp = cv2.phaseCorrelate((hp(L[f - 1]) * w).astype(np.float32), (hp(L[f]) * w).astype(np.float32))
            ys, xs = np.where(a); cs = carry(l if state(l, f) is not None else None, f, xs.mean(), ys.mean()); d = math.hypot(dx - cs[0], dy - cs[1])
            prn.append('f%d %.1f px r%.2f' % (f, d, resp))
            if (resp < REG_RESP or d > REG_PX) and f not in free: prfail.append(f)
        if place.rms: prn.append('%s looked for outside its layer (share found, there from %.2f): %s' % (l['id'], PRINT_FRAC, ', '.join('f%d %.2f' % kv for kv in sorted(place.rms.items()))))
    bad = sorted(set(prfail)); runs = spans(bad).split(', ') if bad else []
    row('print', not bad, 'every swap of any layer with the character on screen before and after: shift and confidence of its held line art (limit %.1f px, r %.2f up): %s%s' % (
        REG_PX, REG_RESP, '; '.join(prn) or 'no swap with a figure', ('. New prints at f%s: %d prints in %d frames' % (spans(bad), len(bad) + 1, bad[-1] - bad[0] + (bad[0] - max([m for m in planned if m < bad[0]] or [0])))) if bad else ''), bad)
    # ---- plate changed outside every matte (no figure layer declared: outside the main figure seen on screen)
    pfail = []; pn = []; pf = [0] + checks
    if any(l.get('blend') == 'multiply' and trav(l) for l in S['layers']): pf = sorted(set(pf + [g for g in (N // 2, N - 1) if g not in fade]))   # measured under a travelling multiply layer
    for f in pf:
        m = observed(f) & ~declared(f) & ~(ndi.binary_dilation(figure(f), iterations=NEAR) if have else False); lab, k = ndi.label(m)
        if k and not have: m &= ~ndi.binary_dilation(lab == 1 + int(np.argmax(ndi.sum(m, lab, range(1, k + 1)))), iterations=NEAR)
        out = int(m.sum()); pn.append('f%d %d' % (f, out))
        if out > PLATE_OUT: pfail += list(range(f, next((h for h in pf if h > f), N)))
    row('plate outside mattes', not pfail, 'px unlike the plate away from every layer, kit zone%s, travelling multiply layers measured under (limit %d): %s' % ('' if have else ' and the main figure', PLATE_OUT, '; '.join(pn)), pfail)
    return rows

if __name__ == '__main__':
    a = sys.argv[1:]; opt = {a[i]: a[i + 1] for i in range(len(a) - 1) if a[i].startswith('--')}; pos = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or not a[i - 1].startswith('--'))]
    if len(pos) != 1: sys.exit(__doc__)
    rows = check(pos[0], opt.get('--spec'), int(opt['--frames']) if '--frames' in opt else None)
    ok = not any(r['result'] == 'FAIL' for r in rows); name = os.path.basename(pos[0].rstrip('/'))
    for r in rows: print('%-4s %-20s %s%s' % (r['result'], r['check'], r['detail'], (' | frames ' + spans(r['frames'])) if r['frames'] and r['result'] == 'FAIL' else ''))
    print('%s: %s' % (name, 'PASS' if ok else 'FAIL'))
    out = opt.get('--out') or (pos[0][:-4] if pos[0].endswith('.mp4') else pos[0].rstrip('/')) + '-cutcheck.json'
    json.dump({'cut': name, 'result': 'PASS' if ok else 'FAIL', 'spec': opt.get('--spec'), 'rows': rows}, open(out, 'w'), indent=1)
    sys.exit(0 if ok else 1)
