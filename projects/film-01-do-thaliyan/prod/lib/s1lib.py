"""s1lib: the one shared library for Scene 1 cuts (wave 2 on). Merged from the three wave 1 toolkits, best code per job:
  register  g3tools.fit_sim (whole-image scale + shift by phase correlation on high-passed luminance; never a warp)
  matte     FIGURE ONLY. rembg first (isnet-anime, loaded by prod/lib/py), else the difference from the empty plate
            (g1lib.figmask: a shadow or a redrawn weave is not figure), or a matte made outside (pose matte=). A Codex
            mask image is never used. decontaminate() cleans the old background out of the soft edge.
  tone      g1lib.calibrate (per-channel linear fit) then g3tools.tone (low-frequency residual), fitted off the figure
  paste     through the figure outline only; everything else stays the plate
  shadow    g1lib.shadowmap: the soft shadow as a multiply layer over the plate, never inside the matte
  comp, render   s1comp (JSON spec -> HyperFrames -> MP4), see its docstring
  strips    g2 sheet / g3 strip: a contact strip of chosen frames, and 1:1 crops of a box for judging
Run with prod/lib/py <script> (numpy, pillow, scipy, opencv through uv). Images are float32 RGB arrays, 0..255; mattes
are float32 0..1; boxes are [x0, y0, x1, y1]."""
import os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s1comp import build as comp, render, probe, cam_at   # noqa: F401 (re-exported)
ESRGAN = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); ESRGAN_MODELS = os.path.expanduser('~/tools/realesrgan/models')

# ---- basics
def load(p, size=None):
    im = Image.open(p).convert('RGB')
    if size and im.size != tuple(size): im = im.resize(tuple(size), Image.LANCZOS)
    return np.asarray(im, np.float32)
def save(a, p, q=None):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); im.save(p, quality=q) if q else im.save(p)
def lum(a): return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11
def blur(a, s): return ndi.gaussian_filter(a, (s, s, 0) if a.ndim == 3 else s)
def boxmask(shape, boxes, value=True):
    """bool mask, `value` inside the boxes."""
    m = np.full(shape[:2], not value)
    for x0, y0, x1, y1 in boxes: m[y0:y1, x0:x1] = value
    return m
def up2(src, dst):
    """Real-ESRGAN anime 2x (masters 1672x941 -> plates 3344x1882), as in the pilots."""
    subprocess.run([ESRGAN, '-i', src, '-o', dst, '-m', ESRGAN_MODELS, '-n', 'realesr-animevideov3', '-s', '2'], check=True, capture_output=True); return dst

# ---- register: put a drawing on its base
def register(X, base, exclude=(), scales=np.arange(0.985, 1.0151, 0.0025)):
    """X (an edit of base, same size) -> X on base. Fitted on everything OUTSIDE the exclude boxes (where the drawing
    changed). Returns (registered X, {'scale', 'dx', 'dy', 'err', 'M'}); err = mean high-pass difference left in the
    zone, M = the 2x3 matrix used (to carry a matte made on the unregistered picture: cv2.warpAffine(m, M, size))."""
    h, w = base.shape[:2]; zone = boxmask(base.shape, exclude, False); zone[:8] = zone[-8:] = False; zone[:, :8] = zone[:, -8:] = False
    hp = lambda a: lum(a) - ndi.gaussian_filter(lum(a), 5)
    A = hp(base); best = None
    for s in scales:
        M = np.float32([[s, 0, (1 - s) * w / 2], [0, s, (1 - s) * h / 2]])
        (dx, dy), _ = cv2.phaseCorrelate((hp(cv2.warpAffine(X, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)) * zone).astype(np.float32), (A * zone).astype(np.float32))
        M[0, 2] += dx; M[1, 2] += dy
        Xs = cv2.warpAffine(X, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        e = float(np.abs(hp(Xs) - A)[zone].mean())
        if best is None or e < best[0]: best = (e, float(s), float(dx), float(dy), Xs)
    e, s, dx, dy, Xs = best
    M = np.float32([[s, 0, (1 - s) * w / 2 + dx], [0, s, (1 - s) * h / 2 + dy]])
    return Xs, {'scale': s, 'dx': dx, 'dy': dy, 'err': e, 'M': M}

# ---- tone: match the drawing to the plate
def tone(X, base, exclude=(), sig=40, lim=18, inside=(), fade=25):
    """per-channel linear fit, then the low-frequency residual, both measured outside the exclude boxes. Differences
    over `lim` are drawn changes and are left alone.
    inside = [(box, ref box)]: the inside of an exclude box is matched from a named reference region instead, a box
    where X should equal base (a patch of the room seen in both). The fit is applied in `box` to colours like the
    reference (within `fade` levels of its range: the room), not to the figure standing in it; fade=0 = the whole box."""
    zone = boxmask(base.shape, exclude, False); lpX, lpB = blur(X, 4), blur(base, 4); o = X.copy()
    for c in range(3):
        p = np.polyfit(lpX[..., c][zone][::7], lpB[..., c][zone][::7], 1); o[..., c] = np.clip(X[..., c] * p[0] + p[1], 0, 255)
    wz = zone.astype(np.float32); D = np.clip(base - o, -lim, lim) * wz[..., None]
    o = np.clip(o + blur(D, sig) / np.maximum(ndi.gaussian_filter(wz, sig)[..., None], 0.25), 0, 255)
    for (x0, y0, x1, y1), (rx0, ry0, rx1, ry1) in inside:
        a, b = lpX[ry0:ry1, rx0:rx1].reshape(-1, 3), lpB[ry0:ry1, rx0:rx1].reshape(-1, 3); sub = X[y0:y1, x0:x1]; lo, hi = np.percentile(lum(a), [1, 99])
        w = np.clip(1 - np.maximum(lo - lum(sub), lum(sub) - hi) / fade, 0, 1)[..., None] if fade else 1.0
        fit = np.stack([sub[..., c] * p[0] + p[1] for c in range(3) for p in [np.polyfit(a[:, c], b[:, c], 1) if np.ptp(a[:, c]) > 20 else (b[:, c].mean() / max(a[:, c].mean(), 1.0), 0.0)]], -1)
        o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * (1 - w) + np.clip(fit, 0, 255) * w
    return o

# ---- matte: the figure and nothing else
def _keep(c, minsize, near):
    lab, k = ndi.label(c)
    if not k: return c
    sz = ndi.sum(c, lab, range(1, k + 1)); c = np.isin(lab, 1 + np.where(sz > minsize)[0])
    if near and c.any():       # the biggest piece and pieces within `near` px of it: a stray redrawn patch far away is dropped
        lab, k = ndi.label(c); sz = ndi.sum(c, lab, range(1, k + 1)); zone = ndi.binary_dilation(lab == 1 + int(np.argmax(sz)), iterations=near)
        c = np.isin(lab, [i for i in range(1, k + 1) if (zone & (lab == i)).any()])
    return c
def matte_diff(X, plate, thr=24, minsize=600, near=0, feather=0.8, grow=0, spread=0.14):
    """figure = where the registered, tone-matched drawing X differs from the EMPTY plate, minus shadows (a shadow keeps
    the hue and the texture of what it falls on) plus textured ground gone flat (cel skin over the painted mat)."""
    def tex(a): l = lum(a); return np.sqrt(ndi.gaussian_filter((l - ndi.gaussian_filter(l, 1.5)) ** 2, 3.0))
    tX, tR = tex(X), tex(plate); r = (blur(X, 3.0) + 2) / (blur(plate, 3.0) + 2)
    shadow = ((r.max(2) - r.min(2)) < spread) & (r.mean(2) < 0.98) & (r.mean(2) > 0.04) & ((tX > 0.55 * tR) | (tR < 3.0))
    c = ((np.abs(blur(X, 3.0) - blur(plate, 3.0)).max(2) > thr) & ~shadow) | ((tR > 5.0) & (tX < 0.45 * tR))
    c = ndi.binary_opening(ndi.binary_fill_holes(ndi.binary_closing(c, iterations=3)), iterations=2)
    c = _keep(c, minsize, near)
    if grow: c = ndi.binary_dilation(c, iterations=grow)
    return np.clip(ndi.gaussian_filter(c.astype(np.float32), feather), 0, 1)
def matte_rembg(X):
    from rembg import new_session, remove
    s = getattr(matte_rembg, 's', None) or new_session('isnet-anime'); matte_rembg.s = s
    return np.asarray(remove(Image.fromarray(np.clip(X, 0, 255).astype(np.uint8)), session=s, only_mask=True), np.float32) / 255
def figmatte(X, plate, inbox=None, method='auto', **kw):
    """figure matte of drawing X over the empty plate. method: 'rembg' (run on the inbox, so a small figure fills the
    model's picture), 'diff' (difference from the empty plate), 'auto' = rembg first, then the difference matte: alone
    when rembg cannot be loaded or finds nothing, added to it when rembg kept under 90% of what the difference found
    (S1-05: rembg lost 20% of a kneeling figure; S1-29: the difference lost a dark bun on a dark room). A difference
    over 1.5x the rembg figure is no figure (no empty plate for this state): rembg alone, with a warning.
    inbox (one box) only LIMITS where a figure may be; a matte that touches the box side is clipped and matte_report
    fails it, so make the box generous. Returns (matte, method used)."""
    m = None; x0, y0, x1, y1 = inbox or [0, 0, X.shape[1], X.shape[0]]
    if method in ('auto', 'rembg'):
        try: m = np.zeros(X.shape[:2], np.float32); m[y0:y1, x0:x1] = matte_rembg(X[y0:y1, x0:x1])
        except Exception as e:
            if method == 'rembg': raise
            print('rembg not usable (%s): difference matte' % type(e).__name__); m = None
        if method == 'rembg': return m, 'rembg'
    d = matte_diff(X, plate, **kw); d = d * boxmask(d.shape, [inbox]) if inbox else d
    if m is None or (m > 0.5).sum() < kw.get('minsize', 600): return d, 'diff'
    am, ad, both = (m > 0.5).sum(), (d > 0.5).sum(), ((m > 0.5) & (d > 0.5)).sum()
    if both >= 0.9 * ad: return m, 'rembg'
    if ad > 1.5 * am: print('difference matte is %.1fx the rembg figure (no empty plate for this state?): rembg alone' % (ad / am)); return m, 'rembg'
    return np.maximum(m, d), 'rembg+diff'
matte = figmatte
def decontaminate(X, m, lo=0.03, hi=0.97, s=6, thr=24, deep=0):
    """remove the old background from the soft edge of a matte (the base drawing's brown room left around loose hair:
    a halo once she stands on a dark room). In the edge (lo < m < hi): where the picture IS the old background (within
    `thr` levels of the background next to it) the matte is cut back; the rest is un-mixed, X = m F + (1 - m) B. The
    matte is never raised, so over a new background N the edge reads at most X + (1 - m)(N - B): never brighter than
    drawn. deep = N px: also cut SOLID matte px within N px of the outline that are the old background (a matte that
    took a patch of room between hair strands, the S1-29 halo). Off by default: a part of the figure coloured like the
    room (a dark bun on a dark room) goes with it, so look at the 1:1 crop when you use it.
    Returns (X with clean edge colours, the matte). Save layer files from these, not from the pasted frame."""
    out = m <= lo; edge = (m > lo) & ((m < hi) | (ndi.binary_dilation(out, iterations=deep) if deep else False))
    if not edge.any(): return X, m
    s = max(s, deep / 2); w = out.astype(np.float32); B = blur(X * w[..., None], s) / np.maximum(ndi.gaussian_filter(w, s), 1e-6)[..., None]
    need = np.maximum((X - B) / np.maximum(255 - B, 1), (B - X) / np.maximum(B, 1)).max(2)          # least matte that explains the colour
    mc = np.where(edge, np.minimum(m, np.clip(np.maximum(np.abs(X - B).max(2) / thr, need), 0, 1)), m); a = mc[..., None]
    o = X.copy(); o[edge] = np.clip((X - (1 - a) * B) / np.maximum(a, 1e-3), 0, 255)[edge]; return o, mc
INK = 0.40  # an ink line: a THIN dark line under INK x the brightness on both its sides (relative, so it holds in night scenes)
def inked(l, near=7):
    """bool map: a drawn ink line runs within `near` px (l = luminance). A tone step (dark on one side only) is not ink."""
    c = ndi.grey_closing(l, size=near); return ndi.binary_dilation(l < INK * c, iterations=near // 2)
def matte_report(m, inbox=None, X=None, plate=None, straight=100, hole=100, rigid=False, pin=150, diff=22):
    """machine check of one matte (also used by cutcheck). X = the drawing, plate = the empty plate (same size as m).
    Returns {'area', 'holes', 'straight', 'at', 'clipped', 'ok'}:
    holes    = px in pinholes: enclosed transparent pieces under `pin` px each (a real gap between arm and body is
               bigger), counted only where the drawing is visibly not the plate when X and plate are given.
    straight = the longest dead-straight horizontal or vertical outline run in px that has no ink line along it (a box
               side cutting the picture; a level forearm has its ink line and does not count). at = (x, y, 'v' or 'h').
    clipped  = matte px lying on a side of inbox (the box cut the figure).
    Fails over `hole`, over `straight` (unless rigid: a door leaf, a post) or on any clipped px."""
    b = m > 0.5; gaps = ndi.binary_fill_holes(b) & ~b; lab, k = ndi.label(gaps)
    if k: gaps = np.isin(lab, 1 + np.where(ndi.sum(gaps, lab, range(1, k + 1)) < pin)[0])
    if X is not None and plate is not None: gaps = gaps & (np.abs(blur(X, 2) - blur(plate, 2)).max(2) > diff)
    holes = int(gaps.sum())
    ink = inked(lum(X)) if X is not None else np.zeros_like(b)
    def run(e):   # longest run down the columns of an edge map -> (length, column, last row)
        best = (0, 0, 0); acc = np.zeros(e.shape[1], np.int32)
        for y, r in enumerate(e):
            acc = (acc + 1) * r; c = int(acc.argmax())
            if acc[c] > best[0]: best = (int(acc[c]), c, y)
        return best
    v = run((b[:, 1:] != b[:, :-1]) & ~ink[:, 1:]); h = run(((b[1:] != b[:-1]) & ~ink[1:]).T)
    st, at = (v[0], (v[1], v[2], 'v')) if v[0] >= h[0] else (h[0], (h[2], h[1], 'h'))
    clipped = 0
    if inbox:
        x0, y0, x1, y1 = inbox; side = np.zeros_like(b); side[y0:y1, [x0, x1 - 1]] = True; side[[y0, y1 - 1], x0:x1] = True; clipped = int((b & side).sum())
    return {'area': int(b.sum()), 'holes': holes, 'straight': st, 'at': at, 'clipped': clipped,
            'ok': bool(holes <= hole and (rigid or st <= straight) and clipped == 0)}

# ---- paste, shadow, layer files
def paste(base, X, m): return base * (1 - m[..., None]) + X * m[..., None]
def shadow(X, plate, fig, reach=110, s=7.0, floor=0.25):
    """multiply map (H, W; 1 = no change) of the soft shadow drawing X casts on the plate, outside the figure. Low
    frequency only, so the plate's own texture stays under it. Save with save_shadow, comp it as a 'multiply' layer."""
    w = (1 - ndi.binary_dilation(fig > 0.05, iterations=3).astype(np.float32))[..., None]
    S = np.clip(((blur(X * w, s) + 1e-3) / (blur(plate * w, s) + 1e-3)).mean(2), floor, 1.0)
    S = 1 - np.clip((1 - S - 0.035) / 0.965, 0, 1)                                           # under 3.5% is redraw noise
    zone = ndi.gaussian_filter(ndi.binary_dilation(fig > 0.3, iterations=reach // 2).astype(np.float32), reach / 5)
    S = np.where(blur(np.repeat(w, 3, 2), s)[..., 0] > 0.05, S, 1.0)
    return 1 - (1 - S) * np.clip(zone * 1.6, 0, 1)
def bbox(m, pad=12, mult=4):
    ys, xs = np.where(m > 0.004); H, W = m.shape
    return [max(0, (int(xs.min()) - pad) // mult * mult), max(0, (int(ys.min()) - pad) // mult * mult), min(W, -(-(int(xs.max()) + pad) // mult) * mult), min(H, -(-(int(ys.max()) + pad) // mult) * mult)]
def save_rgba(X, m, box, p):
    """the layer file: X inside box with the matte as alpha. Returns the comp box [x, y, w, h]."""
    x0, y0, x1, y1 = box
    Image.fromarray(np.dstack([np.clip(X[y0:y1, x0:x1], 0, 255), np.clip(m[y0:y1, x0:x1], 0, 1) * 255]).astype(np.uint8), 'RGBA').save(p)
    return [x0, y0, x1 - x0, y1 - y0]
def save_shadow(S, box, p):
    x0, y0, x1, y1 = box; save(np.repeat(S[y0:y1, x0:x1, None] * 255, 3, 2), p); return [x0, y0, x1 - x0, y1 - y0]
MASTER_W = 1672
def pose(path, base, plate, exclude, inbox=None, crop=None, matte=None, inside=(), decon=True, **kw):
    """the whole road for one drawing: load, register on the base, tone match, figure matte against the empty plate,
    edge decontamination, paste through the outline. Returns (pasted full frame, matte, info), all in plate px.
    `base` = the base drawing this pose edits (or the plate for the base itself); exclude = boxes where the pose
    differs from the base; exclude, inbox and inside are in plate px.
    crop   = [x0, y0, x1, y1] in MASTER px when the picture is a crop of the master drawn bigger (a 1.5x crop): it is
             brought to plate px and worked on that window of base and plate; the layer comes out in plate px.
    matte  = a matte made outside (a file or an array the size of the picture, as drawn): it is carried by the same
             registration and used as it is. Without it: rembg, then the difference matte (figmatte).
    inside = [(box, ref box)] for tone(): match the inside of an exclude box from a reference region.
    decon  = True: decontaminate() the soft edge; a number N: also its deep cut over N px; False: off.
    info['fg'] = the drawing with clean edges, full frame: save layer files from it, L.save_rgba(info['fg'], m, box, p)."""
    H, W = base.shape[:2]; k = W / MASTER_W; cx0, cy0, cx1, cy1 = [int(round(v * k)) for v in crop] if crop else (0, 0, W, H)
    B, P = base[cy0:cy1, cx0:cx1], plate[cy0:cy1, cx0:cx1]; size = B.shape[1::-1]
    loc = lambda b: [min(max(b[0] - cx0, 0), size[0]), min(max(b[1] - cy0, 0), size[1]), min(max(b[2] - cx0, 0), size[0]), min(max(b[3] - cy0, 0), size[1])]
    ex = [loc(b) for b in exclude]; ib = loc(inbox) if inbox else None
    X, reg = register(load(path, size), B, ex); X = tone(X, B, ex, inside=[(loc(a), loc(r)) for a, r in inside])
    if matte is not None:
        m = np.asarray(Image.open(matte).convert('L'), np.float32) / 255 if isinstance(matte, str) else np.asarray(matte, np.float32)
        m = np.clip(cv2.warpAffine(cv2.resize(m, size, interpolation=cv2.INTER_AREA), reg['M'], size, flags=cv2.INTER_LINEAR), 0, 1); how = 'given'
        if ib: m = m * boxmask(m.shape, [ib])
    else: m, how = figmatte(X, P, ib, **kw)
    fg, m = decontaminate(X, m, deep=0 if decon is True else decon) if decon else (X, m); rep = matte_report(m, ib, X, P)
    print('%s: scale %.4f shift %.2f,%.2f err %.2f | matte %s area %d holes %d straight %d clipped %d %s' % (
        os.path.basename(path), reg['scale'], reg['dx'], reg['dy'], reg['err'], how, rep['area'], rep['holes'], rep['straight'], rep['clipped'], 'ok' if rep['ok'] else 'MATTE FAIL'))
    full, M, FG = plate.copy(), np.zeros((H, W), np.float32), plate.copy()
    full[cy0:cy1, cx0:cx1] = paste(P, fg, m); M[cy0:cy1, cx0:cx1] = m; FG[cy0:cy1, cx0:cx1] = fg
    return full, M, dict(reg, matte=how, fg=FG, **rep)

# ---- strips: what a builder looks at (1:1 crops of the changed region plus one strip; never thumbnails)
def frames(mp4, fs=None):
    """decoded frames of an MP4 as uint8 arrays {frame number: array}; fs = the 0-based frames wanted (default all)."""
    p = probe(mp4); raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, p['h'], p['w'], 3)
    return {f: a[f] for f in (range(len(a)) if fs is None else fs)}
def strip(mp4, fs, out, box=None, k=0.5, cols=6):
    """one contact strip of frames fs (box = screen region, k = scale), frame numbers burnt in."""
    F = frames(mp4, fs); x0, y0, x1, y1 = box or [0, 0, 1920, 1080]; w, h = int((x1 - x0) * k), int((y1 - y0) * k)
    S = Image.new('RGB', (cols * w, ((len(fs) + cols - 1) // cols) * h))
    for i, f in enumerate(fs):
        im = Image.fromarray(F[f][y0:y1, x0:x1]).resize((w, h), Image.LANCZOS); ImageDraw.Draw(im).text((6, 4), 'f%d' % f, fill=(255, 255, 0))
        S.paste(im, ((i % cols) * w, (i // cols) * h))
    S.save(out, quality=90); return out
def crops(mp4, fs, box, out, cols=4):
    """1:1 crops (no scaling) of one screen box at frames fs, side by side: the judging image."""
    return strip(mp4, fs, out, box, 1.0, cols)
