"""Scene 1 (2026-11-04): the three weak pats and the pat that knocks the pill box, as drawn in-betweens (reel-art method).
One ChatGPT image per action (board/chatgpt/pats-s1/, from board/upl/pats-s1/sheet-*.png, the SAME crop 8 times). Each cell is
upscaled x4 (Real-ESRGAN animevideov3), scaled to the crop's plate size, aligned to the plate on what must not move (similarity,
RANSAC on SIFT: the moving hand is an outlier) and pasted over ONE fixed plate only inside the moving zone, feathered by where
the aligned cell differs from the plate. Frame 1 is the plate itself unless the set says otherwise.
Writes build/up/<name>1..8.png (plate size) and board/ekonte/<name>1..8.png (plate size / UPK, the builder's size bookkeeping),
build/fall/pats/<name>-strip.jpg, <name>.json (per frame: fit, pasted area, change outside the zone).
Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_pats.py P1 [P2 P3 F1]
"""
import os, sys, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
TMP = os.path.join(HERE, 'pats'); os.makedirs(TMP, exist_ok=True)
UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte'); RAW = os.path.join(PRJ, 'board/chatgpt/pats-s1')
SHEETS = json.load(open(os.path.join(PRJ, 'board/upl/pats-s1/sheets.json')))
CFG = json.load(open(os.path.join(HERE, 'pats.json')))    # per set: name, raw, plate, up_k, zones (fractions of the crop), order
sift = cv2.SIFT_create(12000)


def skin(im):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    return ((h[..., 0] >= 9) & (h[..., 0] <= 24) & (h[..., 1] > 70) & (h[..., 2] > 130)).astype(np.uint8)


def find_cells(g, cols, rows=2):
    """cut the grid on its white gutters (the drawn gutters drift a little from the uploaded ones)"""
    H, W = g.shape[:2]
    white = (g.min(2) > 235)

    def bands(frac, n, L):
        idx = np.where(frac > 0.93)[0]
        runs = []
        for i in idx:
            if runs and i - runs[-1][1] <= 1:
                runs[-1][1] = i
            else:
                runs.append([i, i])
        mids = [r for r in runs if r[0] > 0.1 * L / n and r[1] < L - 0.1 * L / n]
        edges = [0] + [v for r in mids for v in r] + [L - 1]
        out = [(edges[i], edges[i + 1]) for i in range(0, len(edges) - 1, 2)]
        return out
    xs = bands(white.mean(0), cols, W); ys = bands(white.mean(1), rows, H)
    def inner(seq, frac):                                   # trim the outer white margins too
        nz = np.where(frac < 0.93)[0]
        seq = list(seq); seq[0] = (max(seq[0][0], int(nz[0])), seq[0][1]); seq[-1] = (seq[-1][0], min(seq[-1][1], int(nz[-1]))); return seq
    xs = inner(xs, white.mean(0)); ys = inner(ys, white.mean(1))
    if len(xs) != cols or len(ys) != rows:
        cw, ch = W / cols, H / rows
        xs = [(int(i * cw) + 8, int((i + 1) * cw) - 8) for i in range(cols)]; ys = [(int(j * ch) + 8, int((j + 1) * ch) - 8) for j in range(rows)]
        print('gutters not found, even split', xs, ys)
    T = 3
    return [g[y0 + T:y1 - T, x0 + T:x1 - T] for y0, y1 in ys for x0, x1 in xs], xs, ys


def upscale(src, dst):
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', dst, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'],
                       cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)


def run(key):
    c = CFG[key]; s = SHEETS[key]; name = c['name']
    P = cv2.imread(os.path.join(PRJ, c['plate'])); PH, PW = P.shape[:2]
    k = c.get('region_k', 1)                                   # plate px per sheet-region px
    RX0, RY0, RX1, RY1 = [int(round(v * k)) for v in s['region']]
    RW, RH = RX1 - RX0, RY1 - RY0
    g = cv2.imread(os.path.join(RAW, c['raw']))
    cells, xs, ys = find_cells(g, s['cols'], 8 // s['cols'])
    print(key, 'cells', xs, ys)
    half = 0.5 if RW > 900 else 1.0
    Rg = cv2.resize(P[RY0:RY1, RX0:RX1], None, fx=half, fy=half, interpolation=cv2.INTER_AREA)
    fm = None
    if c.get('fixed'):
        fm = np.zeros(Rg.shape[:2], np.uint8)
        for a, b, cc, d in c['fixed']:
            fm[int(b * Rg.shape[0]):int(d * Rg.shape[0]), int(a * Rg.shape[1]):int(cc * Rg.shape[1])] = 255
    kp_p, d_p = sift.detectAndCompute(cv2.cvtColor(Rg, cv2.COLOR_BGR2GRAY), fm)
    zmap = np.zeros((PH, PW), np.float32)
    for a, b, cc, d in c['zones']:
        zmap[RY0 + int(b * RH):RY0 + int(d * RH), RX0 + int(a * RW):RX0 + int(cc * RW)] = 1
    zone = cv2.GaussianBlur(zmap, (0, 0), 10)
    T = c.get('thresh', 30); log = {}; frames = []
    for n, ci in enumerate(c.get('order', list(range(1, 9))), start=1):
        src = os.path.join(TMP, f'{key}-cell{ci}.png'); up = os.path.join(TMP, f'{key}-cell{ci}-x4.png')
        cv2.imwrite(src, cells[ci - 1]); upscale(src, up)
        im = cv2.imread(up)
        im = cv2.resize(im, (RW, int(round(im.shape[0] * RW / im.shape[1]))), interpolation=cv2.INTER_AREA)
        ih = cv2.resize(im, None, fx=half, fy=half, interpolation=cv2.INTER_AREA)
        kc, dc = sift.detectAndCompute(cv2.cvtColor(ih, cv2.COLOR_BGR2GRAY), None)
        m = cv2.BFMatcher().knnMatch(dc, d_p, k=2)
        gg = [a for a, b in m if a.distance < 0.8 * b.distance]
        S = np.float32([kc[a.queryIdx].pt for a in gg]); D = np.float32([kp_p[a.trainIdx].pt for a in gg])
        Mh, inl = cv2.estimateAffinePartial2D(S, D, ransacReprojThreshold=3.0, maxIters=20000)
        M = Mh.copy(); M[:, 2] = Mh[:, 2] / half + np.array([RX0, RY0])
        wp = cv2.warpAffine(im, M, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        cov = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), M, (PW, PH), flags=cv2.INTER_LINEAR)
        cov = np.ones((PH, PW), np.float32)               # replicated edge: the cell is a few px short of the plate's left border
        dif = cv2.GaussianBlur(np.abs(wp.astype(np.float32) - P.astype(np.float32)).max(2), (0, 0), 3)
        mk = cv2.dilate((dif > T).astype(np.uint8), np.ones((41, 41), np.uint8))
        if c.get('skin'):                                  # only near the arm: the bedsheet elsewhere is redrawn and would shimmer
            sk = cv2.morphologyEx(skin(wp) | skin(P), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)) * (zmap > 0)
            near = cv2.dilate(sk.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (c.get('near', 241),) * 2))
            mk = (mk & near) | cv2.dilate(sk.astype(np.uint8), np.ones((31, 31), np.uint8))
            for a, b, cc, d in c.get('keep', []):          # props that stay: never taken from the cell, unless her skin is there
                kx = np.zeros_like(mk); kx[RY0 + int(b * RH):RY0 + int(d * RH), RX0 + int(a * RW):RX0 + int(cc * RW)] = 1
                mk = mk * (1 - kx) | (mk & cv2.dilate(sk.astype(np.uint8), np.ones((15, 15), np.uint8)))
        mk = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 10) * zone * cov
        if (n == 1 and c.get('first_is_plate', True)) or (n == 8 and c.get('last_is_plate')):
            mk = mk * 0                                     # rest = the plate itself, so holds and the shot's other cuts match
        comp = np.clip(P.astype(np.float32) * (1 - mk[..., None]) + wp.astype(np.float32) * mk[..., None] + 0.5, 0, 255).astype(np.uint8)
        frames.append(comp)
        out_zone = (zmap == 0)
        log[f'{name}{n}'] = dict(cell=ci, inliers=int(inl.sum()), scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4),
                                 pasted_pct=round(100 * float((mk > 0.5).mean()), 2),
                                 changed_outside_zone_px=int((np.abs(comp.astype(int) - P).max(2)[cv2.dilate(out_zone.astype(np.uint8), np.ones((81, 81), np.uint8)).astype(bool) & out_zone] > 2).sum()))
    if c.get('deglow'):                                     # the pink halo the wiggle marks left on the sheet: soften it, never over her skin
        cx, cy, ax, ay = c['deglow']
        gm = np.zeros((PH, PW), np.float32); cv2.ellipse(gm, (cx, cy), (ax, ay), 0, 0, 360, 1, -1); gm = cv2.GaussianBlur(gm, (0, 0), 12)
        for n, f in enumerate(frames):
            ff = f.astype(np.float32); w = 1 - (gm > .05).astype(np.float32)
            sm = cv2.GaussianBlur(ff * w[..., None], (0, 0), 28) / np.maximum(cv2.GaussianBlur(w, (0, 0), 28), 1e-3)[..., None]
            a = (gm * (1 - cv2.GaussianBlur(cv2.dilate(skin(f), np.ones((21, 21), np.uint8)).astype(np.float32), (0, 0), 5)))[..., None]
            frames[n] = np.clip(ff * (1 - a) + sm * a + .5, 0, 255).astype(np.uint8)
    uk = c['up_k']
    for n, f in enumerate(frames, start=1):
        cv2.imwrite(os.path.join(UP, f'{name}{n}.png'), f)
        cv2.imwrite(os.path.join(EK, f'{name}{n}.png'), cv2.resize(f, (round(PW / uk), round(PH / uk)), interpolation=cv2.INTER_AREA))
    # proof: outside the moving zone every frame equals frame 1
    base = frames[0]
    proof = {}
    for n, f in enumerate(frames, start=1):
        d = np.abs(f.astype(int) - base).max(2) > 2
        ys_, xs_ = np.where(d)
        proof[f'{name}{n}'] = dict(changed_pct=round(100 * float(d.mean()), 2),
                                   bbox=[int(xs_.min()), int(ys_.min()), int(xs_.max()), int(ys_.max())] if len(xs_) else None)
    print(json.dumps(log)); print(json.dumps(proof))
    json.dump(dict(align=log, diff_vs_frame1=proof), open(os.path.join(TMP, f'{name}.json'), 'w'), indent=1)
    crops = [cv2.resize(f[RY0:RY1, RX0:RX1], (360, int(360 * RH / RW)), interpolation=cv2.INTER_AREA) for f in frames]
    cv2.imwrite(os.path.join(TMP, f'{name}-strip.jpg'), np.vstack([np.hstack(crops[:4]), np.hstack(crops[4:])]), [cv2.IMWRITE_JPEG_QUALITY, 92])


for key in sys.argv[1:]:
    run(key)
