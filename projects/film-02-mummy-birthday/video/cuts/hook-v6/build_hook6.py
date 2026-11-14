"""Film 02 hook v6 build (0 to 13.90 s, 334 frames at 24 fps) on the locked hook audio (audio/film-audio-v5.wav).

Exactly per director/HOOK-v6-CUTS.md: one locked plate per shot, whole drawn frames hard-swapped (never mixed, no
feathered feature pastes, no dissolves between face states, no video models). Alive layers are code overlays only:
steam (gaussian ribbons rising, driven by the film clock so they never loop), gas flame flicker (brightness and a
jittering blue glow on the detected flame), a very small warm light breath. Camera: eased pushes only.

New drawings come from frames/A-hook-s1-s2/h5/v6/ when present; each missing one falls back as the cut table says.
Run: .venv-parler/bin/python projects/film-02-mummy-birthday/video/cuts/hook-v6/build_hook6.py
Writes render/hook-v6.mp4 and render/hook-v6-cuts.png (first and last frame of each cut), plus a QA line per check.
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path.insert(0, os.path.join(PROJ, 'video/lib'))
import motion as M                                                     # noqa: E402

H5 = os.path.join(PROJ, 'frames/A-hook-s1-s2/h5')
V4, V6 = os.path.join(H5, 'v4'), os.path.join(H5, 'v6')
RENDER = os.path.join(PROJ, 'render')
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
AUDIO = os.path.join(PROJ, 'audio/film-audio-v5.wav')
FPS, W, H, PW, PH = 24, 1920, 1080, 1672, 941
N_FRAMES = 334
CUTS = [('K1', 0, 65), ('K2', 66, 119), ('K3', 120, 148), ('K3b', 149, 177), ('K4', 178, 214), ('K5', 215, 261),
        ('K6', 262, 309), ('K7', 310, 333)]
CONTACT = 202                                                          # 8.412 s, the clang
USED = {}                                                              # cut -> files used (printed at the end)


# ------------------------------------------------------------------ io
def load(path, size=(PW, PH)):
    im = Image.open(path).convert('RGB')
    if size and im.size != size: im = im.resize(size, Image.LANCZOS)
    return np.asarray(im).astype(np.float32)

def v6(name):
    p = os.path.join(V6, name)
    return p if os.path.exists(p) else None

def outside_diff(a, b, box):
    """mean abs diff of two plates outside box (x0, y0, x1, y1)."""
    m = np.ones(a.shape[:2], bool); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = False
    return float(np.abs(a - b).mean(axis=2)[m].mean())


# ------------------------------------------------------------------ camera: eased push, zoom in log space
def cam(img, f, f0, f1, z0, z1, c0, c1):
    u = M.ease((f - f0) / max(1, f1 + 4 - f0))                       # +4: still moving into the hard cut
    z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * u)
    cx = (c0[0] + (c1[0] - c0[0]) * u) / img.shape[1]; cy = (c0[1] + (c1[1] - c0[1]) * u) / img.shape[0]
    return np.asarray(M.view(img, z, cx, cy)).astype(np.float32)


# ------------------------------------------------------------------ alive layers
def _h(a, b=0.0): return M._hash(a, b)

def steam(img, f, x0, y0, sc=1.0, amt=0.30, soft=1.0, seed=1.0):
    """Two sinuous ribbons of soft puffs rising from (x0, y0). Each puff is born on the film clock (k * dt), rises
    slowly, widens and fades; its sideways offset follows a travelling wave plus per-puff noise, so the shape never
    repeats. Screen-blended warm white, in place."""
    t = f / FPS; dt, life = 0.07, 2.8
    bw, bh = int(110 * sc), int(230 * sc)
    xa, xb = max(0, int(x0 - bw)), min(img.shape[1], int(x0 + bw))
    ya, yb = max(0, int(y0 - bh)), min(img.shape[0], int(y0 + 20 * sc))
    if xb <= xa or yb <= ya: return img
    yy, xx = np.mgrid[ya:yb, xa:xb].astype(np.float32)
    acc = np.zeros_like(xx)
    for s in range(2):
        k0 = int(math.floor((t - life) / dt)) - 1; k1 = int(math.floor(t / dt)) + 1
        for k in range(k0, k1 + 1):
            tb = k * dt + 0.5 * dt * _h(k, seed + s)
            a = t - tb
            if a < 0 or a > life: continue
            u = a / life
            hgt = 175 * sc * (u ** 0.85)
            wave = math.sin(0.045 / sc * hgt - 1.3 * t + 2.4 * s + seed) + 0.5 * math.sin(0.021 / sc * hgt + 0.7 * t + s)
            x = x0 + sc * ((s - 0.5) * 16 + wave * 22 * u + (_h(k, 7 + s) - 0.5) * 10 * u)
            y = y0 - hgt
            r = sc * soft * (5 + 20 * u); ry = r * 1.5
            al = 0.42 * math.sin(math.pi * u) ** 1.7 * (0.7 + 0.3 * _h(k, 3 + s))
            acc += al * np.exp(-(((xx - x) / r) ** 2 + ((yy - y) / ry) ** 2))
    L = np.clip(acc, 0, 1)[..., None]
    c = np.array([255, 246, 232], np.float32) / 255
    reg = img[ya:yb, xa:xb]
    img[ya:yb, xa:xb] = 255 - (255 - reg) * (1 - L * amt * c)
    return img

def find_flame(img):
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    m = (b > 150) & (b - r > 50) & (b - g > 10)
    lab, n = ndimage.label(m)
    best = None
    for i, s in enumerate(ndimage.find_objects(lab)):
        sz = (lab[s] == i + 1).sum()
        if sz > 30 and (best is None or sz > best[0]): best = (sz, s, i + 1)
    if best is None: return None
    _, s, idx = best
    box = (s[1].start, s[0].start, s[1].stop, s[0].stop)
    mask = ndimage.binary_dilation(lab == idx, iterations=3).astype(np.float32)
    mask = ndimage.gaussian_filter(mask, 1.5)[..., None]
    return box, mask

def flame(img, f, fl, seed=3.0):
    """Gas flame flicker: stepped on twos, small brightness change on the flame pixels plus a blue glow whose size and
    strength jitter (an overlay: the drawing itself is never scaled)."""
    if fl is None: return img
    (x0, y0, x1, y1), mask = fl
    lv = M.flame_level(f, depth=0.12, seed=seed)
    img += mask * img * (lv - 1) * 0.9
    sj = 1 + 0.14 * (2 * _h(f // 2, seed + 5) - 1)
    rx = (x1 - x0) * 0.62 * sj
    M.pool(img, (x0 + x1) / 2, (y0 + y1) / 2 - 2, rx, rx * 0.42, colour=(110, 165, 255), amt=0.22 * lv, mode='screen')
    return img

def breath(img, f, x, y, r, amt=0.035):
    """A very small warm light breathing around the practical light."""
    a = amt * (0.5 + 0.5 * math.sin(2 * math.pi * f / FPS / 3.9 + 0.6))
    return M.pool(img, x, y, r, r * 0.8, colour=(255, 205, 150), amt=a, mode='screen')

def alive(img, f, cfg):
    p = img.copy()
    if 'light' in cfg: breath(p, f, *cfg['light'])
    for st in cfg.get('steam', []): steam(p, f, *st)
    flame(p, f, cfg.get('flame'))
    return p


# ------------------------------------------------------------------ sprites
def sprite_from_diff(full, clean, box, thr=28, grow=5, soft=2):
    x0, y0, x1, y1 = box
    d = np.abs(full[y0:y1, x0:x1] - clean[y0:y1, x0:x1]).mean(axis=2)
    m = ndimage.binary_opening(d > thr, iterations=1)
    m = ndimage.binary_dilation(m, iterations=grow // 2 + 1)
    m = ndimage.binary_fill_holes(m).astype(np.float32)
    m = ndimage.gaussian_filter(m, soft)
    return full[y0:y1, x0:x1].copy(), m

def place_sprite(plate, rgb, alpha, cx, cy, angle=0.0, scale=1.0):
    h, w = alpha.shape
    im = Image.fromarray(np.dstack([rgb, alpha * 255]).clip(0, 255).astype(np.uint8), 'RGBA')
    if scale != 1.0: im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)
    if angle: im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    base = Image.fromarray(np.clip(plate, 0, 255).astype(np.uint8)).convert('RGBA')
    base.alpha_composite(im, (int(round(cx - im.width / 2)), int(round(cy - im.height / 2))))
    return np.asarray(base.convert('RGB')).astype(np.float32)

def drops(img, pts, colour=(246, 242, 232)):
    """milk drops: list of (x, y, r, stretch). Drawn at 2x then reduced, so edges are smooth."""
    if not pts: return img
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; R = max(p[2] * p[3] for p in pts) + 6
    x0, y0 = int(max(0, min(xs) - R)), int(max(0, min(ys) - R))
    x1, y1 = int(min(img.shape[1], max(xs) + R)), int(min(img.shape[0], max(ys) + R))
    if x1 <= x0 or y1 <= y0: return img
    lay = Image.new('L', ((x1 - x0) * 2, (y1 - y0) * 2), 0); d = ImageDraw.Draw(lay)
    for x, y, r, s in pts:
        cx, cy = (x - x0) * 2, (y - y0) * 2
        d.ellipse([cx - 2 * r, cy - 2 * r * s, cx + 2 * r, cy + 2 * r], fill=255)
    a = np.asarray(lay.resize((x1 - x0, y1 - y0), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6)),
                   np.float32)[..., None] / 255.0
    reg = img[y0:y1, x0:x1]
    img[y0:y1, x0:x1] = reg * (1 - a * 0.95) + np.array(colour, np.float32) * a * 0.95
    return img

def register(a, b, box, rng=12):
    """integer shift (dx, dy) moving A onto B, best normalised correlation over box."""
    ga, gb = a.mean(axis=2), b.mean(axis=2); x0, y0, x1, y1 = box
    t = gb[y0:y1, x0:x1]; t = t - t.mean(); tn = np.sqrt((t * t).sum()) + 1e-6
    best = (-2, 0, 0)
    for dy in range(-rng, rng + 1, 2):
        for dx in range(-rng, rng + 1, 2):
            q = ga[y0 - dy:y1 - dy, x0 - dx:x1 - dx]; q = q - q.mean()
            s = (q * t).sum() / ((np.sqrt((q * q).sum()) + 1e-6) * tn)
            if s > best[0]: best = (s, dx, dy)
    return best

def shift(img, dx, dy):
    return ndimage.shift(img, (dy, dx, 0), order=1, mode='nearest') if (dx or dy) else img


# ------------------------------------------------------------------ build
frames = [None] * N_FRAMES

# ---- K1: 0..65, ARCH wide calling; push 1.00 -> 1.20 toward her
# Mouth: v6/K1-MOUTH-TIMING.md (face drawer). Shapes M, E, A pasted onto K1b through ONE fixed mouth mask (nose
# bottom to above the chin, inside the face outline), each registered on the plate by shift + scale on a band around
# the mask edge; O = K1b itself. Hard swaps, held 2 to 3 frames.
k1 = load(os.path.join(V4, 'K1b.png'))
cfg1 = {'light': (556, 45, 260), 'steam': [(545, 478, 0.85, 0.30, 1.0, 1.0)], 'flame': find_flame(k1)}
MOUTH_POLY = [(861, 313), (889, 310), (898, 316), (900, 329), (895, 342), (880, 348), (863, 345), (855, 334), (856, 320)]
def masked_state(plate, st, poly, centre, feather=1.6, rng=6, tag=''):
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    hard = np.asarray(m) > 127
    soft = ndimage.gaussian_filter(hard.astype(np.float32), feather)[..., None]
    band = ndimage.binary_dilation(hard, iterations=4) & ~ndimage.binary_erosion(hard, iterations=4)
    by, bx = np.nonzero(band); ys, xs = np.nonzero(hard)
    x0, y0, x1, y1 = xs.min() - 30, ys.min() - 30, xs.max() + 30, ys.max() + 30
    pc, sc_ = plate[y0:y1, x0:x1], st[y0:y1, x0:x1]
    def aff(img, s, dx, dy):
        a = 1 / s; cx, cy = centre[0] - x0, centre[1] - y0
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        return np.asarray(im.transform((x1 - x0, y1 - y0), Image.AFFINE, (a, 0, cx - a * (cx + dx), 0, a, cy - a * (cy + dy)),
                                       resample=Image.BICUBIC)).astype(np.float32)
    def err(img): return float(np.abs(img[by - y0, bx - x0] - pc[by - y0, bx - x0]).mean())
    best = (err(sc_), 1.0, 0.0, 0.0); e0 = best[0]
    for s in (0.97, 0.985, 1.0, 1.015, 1.03):
        for dy in np.arange(-rng, rng + 0.1, 1.0):
            for dx in np.arange(-rng, rng + 0.1, 1.0):
                e = err(aff(sc_, s, dx, dy))
                if e < best[0]: best = (e, s, dx, dy)
    e, s, dx, dy = best
    out = plate.copy(); sm = soft[y0:y1, x0:x1]
    out[y0:y1, x0:x1] = pc * (1 - sm) + aff(sc_, s, dx, dy) * sm
    print(f'  {tag}: registered scale {s:.3f} shift {dx:.0f},{dy:.0f}; band error {e0:.2f} -> {e:.2f}')
    return out
MOUTH_SEQ = [(0, 'M'), (2, 'E'), (6, 'A'), (9, 'O'), (16, 'A'), (19, 'O'), (22, 'E'), (25, 'O'), (28, 'E'), (31, 'O'),
             (34, 'M'), (36, 'A'), (38, 'E'), (40, 'A'), (43, 'O'), (45, 'E'), (48, 'A'), (51, 'O'), (53, 'E'),
             (56, 'M'), (58, 'A'), (60, 'O')]
mouth = {'O': k1}
for k in 'MEA':
    p_ = v6(f'K1-m{k}.png')
    if p_: mouth[k] = masked_state(k1, load(p_), MOUTH_POLY, (878, 330), tag=f'K1-m{k}')
if len(mouth) == 4:
    USED['K1'] = ['v4/K1b.png', 'v6/K1-mM/mE/mA.png (mouth mask, K1-MOUTH-TIMING.md)']
    for k in 'MEA':
        Image.fromarray(np.clip(mouth[k][270:390, 820:940], 0, 255).astype(np.uint8)).resize((480, 480), Image.LANCZOS) \
            .save(os.path.join(OUT, f'edge4x-K1-m{k}.png'))
else:
    MOUTH_SEQ = [(0, 'O')]; USED['K1'] = ['v4/K1b.png']
for f in range(0, 66):
    shape = [s for s in MOUTH_SEQ if s[0] <= f][-1][1]
    frames[f] = cam(alive(mouth[shape], f, cfg1), f, 0, 65, 1.0, 1.20, (PW / 2, PH / 2), (820, 400))

# ---- K2: 66..119, ARCH medium close; hard swaps only
smile = load(os.path.join(V4, 'K2a-stove.png'))
# The v6 face states are good faces but their saree weave and hair drift (diff 3 to 5 outside the face), so the plate
# stays K2a-stove and ONLY the face (forehead to chin, inside the hairline and inside the face outline) comes from each
# state through ONE fixed mask. Each state is registered on the plate (scale about the face centre + shift) by the
# error on a band around the mask edge, so the seam lands on matching skin. Hard swaps, no dissolves.
FACE_POLY = [(885, 162), (940, 170), (990, 192), (1022, 226), (1038, 262), (1050, 312), (1060, 362), (1062, 420),
             (1050, 478), (1026, 518), (982, 532), (912, 524), (852, 506), (806, 482), (786, 452), (784, 400),
             (786, 340), (792, 284), (802, 236), (818, 198), (848, 174)]
_m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(_m).polygon(FACE_POLY, fill=255)
FACE_MASK = ndimage.gaussian_filter(np.asarray(_m, np.float32) / 255, 3.0)[..., None]
_hard = np.asarray(_m) > 127
BAND = ndimage.binary_dilation(_hard, iterations=6) & ~ndimage.binary_erosion(_hard, iterations=10)
FC = (920.0, 350.0)
def _affine(img, s, dx, dy):
    """scale s about the face centre, then shift: applied to the SOURCE state only, the plate is never warped."""
    a = 1 / s; c0 = FC[0] - a * (FC[0] + dx); c1 = FC[1] - a * (FC[1] + dy)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return np.asarray(im.transform((PW, PH), Image.AFFINE, (a, 0, c0, 0, a, c1), resample=Image.BICUBIC)).astype(np.float32)
_BY, _BX = np.nonzero(BAND)
def _band_err(img):
    return float(np.abs(img[_BY, _BX] - smile[_BY, _BX]).mean())
def face_state(name):
    p = v6(name)
    if not p: return None
    st = load(p); e0 = _band_err(st); best = (e0, 1.0, 0, 0)
    for s in (0.98, 0.99, 1.0, 1.01, 1.02):
        for dy in range(-8, 9, 2):
            for dx in range(-8, 9, 2):
                e = _band_err(_affine(st, s, dx, dy))
                if e < best[0]: best = (e, s, dx, dy)
    _, s, dx, dy = best
    for s2 in (s - 0.005, s, s + 0.005):                              # refine to 1 px
        for dy2 in (dy - 1, dy, dy + 1):
            for dx2 in (dx - 1, dx, dx + 1):
                e2 = _band_err(_affine(st, s2, dx2, dy2))
                if e2 < best[0]: best = (e2, s2, dx2, dy2)
    e, s, dx, dy = best
    out = smile * (1 - FACE_MASK) + _affine(st, s, dx, dy) * FACE_MASK
    print(f'  {name}: registered scale {s:.3f} shift {dx},{dy}; band error {e0:.2f} -> {e:.2f}')
    x0, y0, x1, y1 = 760, 140, 1090, 560                               # mask edge check at 2x
    Image.fromarray(np.clip(out[y0:y1, x0:x1], 0, 255).astype(np.uint8)).resize(((x1 - x0) * 2, (y1 - y0) * 2),
        Image.LANCZOS).save(os.path.join(OUT, f'edge2x-{name}'))
    return out
mid = face_state('K2-mid.png')
hurt = face_state('K2-hurt.png'); hurt_src = 'v6/K2-hurt.png (face mask)'
if hurt is None: hurt, hurt_src = load(os.path.join(V4, 'K2-hurt-end.png')), 'v4/K2-hurt-end.png'
blink = face_state('K2-hurt-blink.png')
cfg2 = {'light': (181, 45, 230), 'steam': [(150, 652, 1.0, 0.26, 2.2, 2.0)], 'flame': find_flame(smile)}
for f in range(66, 120):
    if mid is not None:
        pl = smile if f <= 70 else (mid if f <= 93 else hurt)
        if blink is not None and 109 <= f <= 111: pl = blink
    else:
        pl = smile if f <= 81 else hurt
    frames[f] = cam(alive(pl, f, cfg2), f, 66, 119, 1.0, 1.04, (PW / 2, PH / 2), (900, 380))
USED['K2'] = ['v4/K2a-stove.png'] + (['v6/K2-mid.png (face mask)'] if mid is not None else []) + [hurt_src] + (['v6/K2-hurt-blink.png (face mask)'] if blink is not None else [])

# ---- K3: 120..148, HIP; push 1.00 -> 1.06 toward the hand; milk drip from the bowl
k3 = load(os.path.join(V4, 'K3.png'))
cfg3 = {'light': (1000, 120, 260), 'steam': [(1000, 330, 0.8, 0.28, 1.0, 3.0)], 'flame': find_flame(k3)}
DRIP = (856, 884)
def drip_pts(f):
    pts = []
    k = 0; tb = 118
    while tb <= f:                                                    # drops leave every 9 to 13 frames
        a = f - tb
        if a <= 10:
            y = DRIP[1] + 1.6 * a * a; s = 1.0 + min(1.2, 0.12 * a)
            pts.append((DRIP[0] + 0.3 * a, y, 4.2, s))
        k += 1; tb += 9 + int(4 * _h(k, 11))
    return pts
for f in range(120, 149):
    p = alive(k3, f, cfg3); drops(p, drip_pts(f))
    frames[f] = cam(p, f, 120, 148, 1.0, 1.06, (PW / 2, PH / 2), (780, 600))
USED['K3'] = ['v4/K3.png']

# ---- K3b: 149..177, closer cut-in on the hand: slow-motion release on the swell
REL_G = [(149, 'REL-g01'), (152, 'REL-g02'), (155, 'REL-g04'), (158, 'REL-g05'), (161, 'REL-g06'), (163, 'REL-g07'),
         (165, 'REL-g08'), (167, 'REL-g09'), (169, 'REL-g10'), (171, 'REL-g11'), (173, 'REL-g13'), (175, 'REL-g15')]
rel = [v6(f'REL-{i}.png') for i in (1, 2, 3, 4)]; rel_e = v6('REL-empty.png')
if all(v6(n + '.png') for _, n in REL_G):                             # v6/TIMING.md: already masked onto the plate
    pl = [load(v6(n + '.png')) for _, n in REL_G]; lad_rgb = None
    sched = [(f0, i) for i, (f0, _) in enumerate(REL_G)]
    USED['K3b'] = ['v6/REL-g01..g15.png (TIMING.md)']
elif all(rel) and rel_e:
    pl = [load(p) for p in rel] + [load(rel_e)]
    STABLE = (1150, 150, 1600, 800)                                   # cabinets: must not move between drawings
    for i in range(1, 5):
        s, dx, dy = register(pl[i], pl[0], STABLE)
        if (dx or dy) and s > 0.9: pl[i] = shift(pl[i], dx, dy); print(f'  REL {i}: shifted {dx},{dy}')
    lad_rgb, lad_a = sprite_from_diff(pl[3], pl[4], (560, 360, 1120, 941), thr=30, grow=5)
    sched = [(149, 0), (155, 1), (161, 2), (167, 3), (172, 4)]
    USED['K3b'] = ['v6/REL-1..4.png', 'v6/REL-empty.png']
else:
    cells = []
    sh = Image.open(os.path.join(V4, 'mo/SH-releaseA.png')).convert('RGB'); cw, ch = sh.width // 2, sh.height // 2
    for r in range(2):
        for c in range(2):
            cells.append(np.asarray(sh.crop((c * cw + 4, r * ch + 4, (c + 1) * cw - 4, (r + 1) * ch - 4))
                                    .resize((PW, PH), Image.LANCZOS)).astype(np.float32))
    pl = cells; lad_rgb = None
    sched = [(149, 0), (156, 1), (163, 2), (170, 3)]
    USED['K3b'] = ['v4/mo/SH-releaseA.png (fallback)']
cfg3b = {'flame': find_flame(pl[0])}
for f in range(149, 178):
    idx = [s for s in sched if s[0] <= f][-1][1]
    p = alive(pl[idx], f, cfg3b)
    if lad_rgb is not None and idx == 4:                              # the ladle slides out of frame bottom
        k = f - 171
        p = place_sprite(p, lad_rgb, lad_a, 560 + lad_rgb.shape[1] / 2, 360 + lad_rgb.shape[0] / 2 + 22 * k ** 1.8)
    frames[f] = cam(p, f, 149, 177, 1.0, 1.04, (PW / 2, PH / 2), (PW / 2, PH / 2 + 30))

# ---- K4: 178..214, FEET; fall in from the top, contact on frame 202, splash, settled
# The whole cut sits on v6/F6-settled (its hem, feet and tiles differ from F5-clean, so no cut to F5-clean). Before
# the ladle lands, its ladle, puddle and reflection are covered by F5-clean floor through one hull mask (a prop removal
# on the floor only, nowhere near her body).
f5 = load(os.path.join(H5, 'F5.png')); f5c = load(os.path.join(V4, 'F5-clean.png'))
spr_rgb, spr_a = sprite_from_diff(f5, f5c, (930, 60, 1250, 660), thr=30, grow=5)
settled_p = v6('F6-settled.png')
USED['K4'] = ['h5/F5.png (falling ladle sprite)']
if settled_p:
    settled = load(settled_p)
    from scipy.spatial import ConvexHull
    d = np.abs(settled - f5c).mean(axis=2)
    reg_ = np.zeros_like(d, bool); reg_[730:930, 530:1160] = True
    lm = ndimage.binary_opening((d > 45) & reg_, iterations=1)
    lab, n = ndimage.label(ndimage.binary_dilation(lm, iterations=4))
    sizes = ndimage.sum(np.ones_like(d), lab, range(1, n + 1))
    lm = np.isin(lab, [i + 1 for i, z in enumerate(sizes) if z > 150])
    ys, xs = np.nonzero(lm); pts = np.c_[xs, ys]
    pts = np.vstack([pts[ConvexHull(pts).vertices], [[870, 905], [1050, 905]]])   # + the bowl's reflection
    hull = Image.new('L', (PW, PH), 0); ImageDraw.Draw(hull).polygon([tuple(map(float, q)) for q in pts[ConvexHull(pts).vertices]], fill=255)
    hull = ndimage.binary_dilation(np.asarray(hull) > 0, iterations=8)
    ha = ndimage.gaussian_filter(hull.astype(np.float32), 4)[..., None]
    floor = settled * (1 - ha) + f5c * ha                               # F6-settled with no ladle, no puddle
    hy, hx = np.nonzero(hull); bx0, by0, bx1, by1 = hx.min(), hy.min(), hx.max() + 1, hy.max() + 1
    lad = settled[by0:by1, bx0:bx1].copy()
    la = ndimage.gaussian_filter(ndimage.binary_fill_holes(ndimage.binary_dilation(
        np.abs(lad - floor[by0:by1, bx0:bx1]).mean(axis=2) > 28, iterations=2)).astype(np.float32), 1.2)
    yy, xx = np.mgrid[by0:by1, bx0:bx1]
    white = (lad.min(axis=2) > 165) & ((lad.max(axis=2) - lad.min(axis=2)) < 60)
    pud = ndimage.gaussian_filter((ndimage.binary_dilation(white, iterations=2) & ((yy > 796) | (xx > 1045))).astype(np.float32), 1.0)
    steel_a = np.clip(la - pud, 0, 1); pud_a = np.clip(la * pud, 0, 1)
    py, px = np.nonzero(pud_a > 0.5); PC = (bx0 + px.mean(), by0 + py.mean())
    sy, sx = np.nonzero(steel_a > 0.5); T = (bx0 + sx.mean(), by0 + sy.mean())
    BOWL = (bx0 + sx[sx > np.percentile(sx, 70)].mean(), by0 + sy[sx > np.percentile(sx, 70)].max())
    LC = ((bx0 + bx1) / 2, (by0 + by1) / 2)                              # sprite box centre (placement point)
    USED['K4'] += ['v6/F6-settled.png (+ F5-clean floor under the hull before contact)']
else:
    settled = None; floor = f5c; T = (800.0, 790.0); BOWL = (900.0, 800.0)
    USED['K4'] += ['v4/F5-clean.png', 'v4/F5-puddle.png (fallback)']
print('  ladle end centre', [round(v) for v in T], 'bowl bottom', [round(v) for v in BOWL])
ANG1 = 120.0                                                          # the tumbling ladle: about half a turn
X0 = T[0] + 160
def fall_pose(f):                                                     # f in 178..201
    u = (f - 178) / (201 - 178)
    y = -380 + (T[1] - 70 + 380) * (0.18 * u + 0.82 * u * u)
    return X0 + (T[0] - X0) * u, y, ANG1 - 180 * (1 - u)
def fall_drops(f):
    pts = []
    for j in range(5):
        fe = f - 1.2 * (j + 1)
        if fe < 178: continue
        x, y, _ = fall_pose(fe)
        pts.append((x + 30 + 36 * (_h(j, 4) - 0.5), y + 40 - 10 * j, 3.0 + 1.5 * _h(j, 5), 1.6))
    return [q for q in pts if q[1] > 0]
def crown(k):                                                         # k frames after contact: drops thrown out
    out = []
    for i, q in enumerate(np.linspace(-2.9, -0.25, 9)):
        sp = 22 + 10 * _h(i, 9); up = 26 + 14 * _h(i, 10)
        x = BOWL[0] + 20 + sp * (k + 0.6) * math.cos(q); y = BOWL[1] - up * (k + 0.6) + 7 * (k + 0.6) ** 2 + 6 * math.sin(q)
        r = 4.8 - 0.7 * k
        if r > 1.2: out.append((x, y, r, 1.25))
    return out
FALL_G = [(178, None), (180, 'FALL-g01'), (184, 'FALL-g02'), (188, 'FALL-g03'), (192, 'FALL-g04'), (196, 'FALL-g05'),
          (199, 'FALL-g06'), (202, 'FALL-g07'), (204, 'FALL-g08'), (206, 'FALL-g09'), (208, 'FALL-g16')]
USE_FALL_G = all(v6(n + '.png') for _, n in FALL_G if n)
if USE_FALL_G:                                                        # v6/TIMING.md: already masked onto F5-clean
    fall_pl = {n: (f5c if n is None else load(v6(n + '.png'))) for _, n in FALL_G}
    USED['K4'] = ['v4/F5-clean.png', 'v6/FALL-g01..g09, g16.png (TIMING.md)']
for f in range(178, 215):
    k = f - CONTACT
    if USE_FALL_G:
        p = fall_pl[[n for f0, n in FALL_G if f0 <= f][-1]].copy()
    elif f < CONTACT:
        x, y, a = fall_pose(f)
        p = place_sprite(floor, spr_rgb, spr_a, x, y, angle=a); drops(p, fall_drops(f))
    elif settled is None:
        p = place_sprite(load(os.path.join(V4, 'F5-puddle.png')), spr_rgb, spr_a, T[0], T[1], angle=ANG1)
        if k <= 3: drops(p, crown(k))
    elif k <= 3:                                                      # contact (202) and splash (203..205)
        dy, ang = [(-6, 3.0), (-14, 2.0), (-8, 1.0), (-3, 0.0)][k]
        sc = [0.25, 0.5, 0.75, 0.9][k]
        p = floor.copy()
        p = place_sprite(p, lad, pud_a, PC[0] + (LC[0] - PC[0]) * sc, PC[1] + (LC[1] - PC[1]) * sc, scale=sc)
        p = place_sprite(p, lad, steel_a, LC[0], LC[1] + dy, angle=ang)
        drops(p, crown(k))
    else:
        p = settled.copy()
    frames[f] = cam(p, f, 178, 214, 1.0, 1.025, (PW / 2, PH / 2), (PW / 2 - 40, PH / 2 + 30))

# ---- K5: 215..261, SIDE main frame; she does not move; push 1.00 -> 1.30 toward her bowed head
k5 = load(os.path.join(V4, 'K5-final.png'))
cfg5 = {'light': (978, 25, 300), 'steam': [(930, 405, 0.7, 0.30, 1.0, 4.0)], 'flame': find_flame(k5)}
for f in range(215, 262):
    frames[f] = cam(alive(k5, f, cfg5), f, 215, 261, 1.0, 1.30, (PW / 2, PH / 2), (725, 260))
USED['K5'] = ['v4/K5-final.png']

# ---- K6: 262..309, rewind 262..295 (lands on K1's smile), whip out 296..301, whip in on the clock 302..309
src = list(frames[:262])
glyph_font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 72)
def rewind_look(img, k, f):
    if k <= 0: return img
    g = img.mean(axis=2, keepdims=True)
    out = img * (1 - 0.5 * k) + g * 0.5 * k
    out = out * (1 - 0.08 * k) + np.array([150, 160, 178], np.float32) * 0.08 * k
    out -= ((np.arange(H) % 4) == 0)[:, None, None] * 12 * k              # faint scan lines
    band = (H * ((f * 0.073) % 1.0))                                      # one soft tracking band rolling down
    yy = np.arange(H)[:, None, None]
    out += 14 * k * np.exp(-((yy - band) / 9.0) ** 2)
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.text((80, 56), '<<', font=glyph_font, fill=(255, 255, 255))
    o2 = np.asarray(im).astype(np.float32)
    return out * (1 - k) + o2 * k if k < 1 else o2
def hblur(img, px):
    px = int(px)
    return ndimage.uniform_filter1d(img, size=px, axis=1, mode='nearest') if px > 1 else img
N_REW = 34
for i in range(N_REW):
    u = i / (N_REW - 1)
    pos = int(round((len(src) - 1) * (1 - u ** 1.5)))                    # slow at first, speeding up, lands on 0
    frames[262 + i] = rewind_look(src[pos], 1.0, 262 + i)
for k in range(6):                                                     # whip out of K1's smile (no cross blend)
    e = ((k + 1) / 6) ** 2
    img = np.roll(src[0], int(-W * 0.55 * e), axis=1)
    frames[296 + k] = rewind_look(hblur(img, 10 + 260 * e), 1.0, 296 + k)
clock = load(os.path.join(V4, 'CLOCK-close.png'))
CX, CY, CR = 778, 402, 255
def hands(img, hour_min, alpha=1.0):
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    hh, mm = (hour_min / 60.0) % 12, hour_min % 60
    a = int(255 * alpha); col = (32, 24, 20, a)
    for frac, ln, wd in ((hh / 12, 0.52, 0.075), (mm / 60, 0.80, 0.05)):
        ang = 2 * math.pi * frac - math.pi / 2
        d.line([(CX, CY), (CX + CR * ln * math.cos(ang), CY + CR * ln * math.sin(ang))], fill=col, width=int(CR * wd))
    im.alpha_composite(lay)
    return np.asarray(im.convert('RGB')).astype(np.float32)
START, END = 20 * 60, 20 * 60 - 750                                     # 8:00 pm back to 7:30
def clock_time(k):                                                     # k = 0..7 over the clock frames
    return START + (END - START) * (1 - (1 - (k + 1) / 8) ** 3)        # fast, easing to land on frame 309
for k in range(8):
    f = 302 + k
    t1 = clock_time(k); t0 = clock_time(k - 1) if k > 0 else START
    p = clock.copy()
    n = 10 if abs(t1 - t0) > 6 else 1                                   # smear fast hands (motion blur), crisp landing
    for j in range(n):
        tj = t1 + (t0 - t1) * j / max(1, n)
        p = hands(p, tj, alpha=(1.0 if j == 0 else 0.35 * (1 - j / n)))
    warm = (k + 1) / 8
    p = p * (1 + 0.10 * warm) + np.array([16, 9, -6], np.float32) * warm  # night amber -> morning gold
    img = cam(p, k, 0, 7, 1.0, 1.03, (PW / 2, PH / 2), (CX, CY))
    e = (1 - (k + 1) / 8) ** 2
    img = np.roll(img, int(W * 0.45 * e), axis=1) if e > 0.01 else img
    frames[f] = rewind_look(hblur(img, 4 + 240 * e), max(0.0, 1 - (k + 1) / 6), f)
USED['K6'] = ['rewind of K5..K1 (rendered)', 'v4/CLOCK-close.png + code hands']

# ---- K7: 310..333, morning calendar with crisp large text drawn at 2x
# Dates printed in the grid; the 19 cell is redrawn so nothing collides: its paper is refilled from the cell's own
# edges (a Coons patch, so the sun gradient stays), then "19", a small red heart beside it and "Mummy" handwritten.
cal = Image.open(os.path.join(V4, 'CAL-morning.png')).convert('RGB').resize((PW * 2, PH * 2), Image.LANCZOS)
colsx = [528, 612, 698, 783, 868, 955, 1041, 1127]; rowsy = [473, 546, 618, 690, 760, 832]
ca = np.asarray(cal).astype(np.float32).copy()
x0, x1, y0, y1 = colsx[4] * 2 + 12, colsx[5] * 2 - 11, rowsy[2] * 2 + 12, rowsy[3] * 2 - 11
top = np.median(ca[y0 - 3:y0 + 1, x0:x1], axis=0); bot = np.median(ca[y1 - 1:y1 + 3, x0:x1], axis=0)
lef = np.median(ca[y0:y1, x0 - 3:x0 + 1], axis=1); rig = np.median(ca[y0:y1, x1 - 1:x1 + 3], axis=1)
v = np.linspace(0, 1, y1 - y0)[:, None, None]; u = np.linspace(0, 1, x1 - x0)[None, :, None]
c00, c01, c10, c11 = ca[y0, x0], ca[y0, x1 - 1], ca[y1 - 1, x0], ca[y1 - 1, x1 - 1]
patch = ((1 - v) * top[None] + v * bot[None] + (1 - u) * lef[:, None] + u * rig[:, None]
         - ((1 - u) * (1 - v) * c00 + u * (1 - v) * c01 + (1 - u) * v * c10 + u * v * c11))
ca[y0:y1, x0:x1] = patch + np.random.default_rng(19).normal(0, 1.6, patch.shape[:2])[..., None]   # paper grain
cal = Image.fromarray(np.clip(ca, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(cal)
nf = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 48, index=1)    # bold
for r in range(5):
    for c in range(7):
        day = r * 7 + c + 1
        if day > 30: continue
        d.text((colsx[c] * 2 + 12, rowsy[r] * 2 + 8), str(day), font=nf, fill=(72, 54, 44))
RED = (205, 26, 38)
# The 19 cell is the hero: a big hand-drawn marker heart beside "19" and "Mummy" in red marker about 3x the old size,
# written a little tilted and spilling over the cell edges into the empty lower halves of 18 and 20 (as people write
# on calendars; it never covers a printed date). Marker = Bradley Hand Bold thickened with a stroke of the same ink,
# drawn on its own layer, rotated, softened 0.8 px and laid down at 94 % so the paper shows through a touch.
def marker_layer(size_wh):
    return Image.new('RGBA', size_wh, (0, 0, 0, 0))
ink = marker_layer(cal.size); di = ImageDraw.Draw(ink)
hx, hy, hs = colsx[4] * 2 + 124, rowsy[2] * 2 + 34, 30                          # heart beside "19"
pts = [(hx + hs * 16 * math.sin(t) ** 3 / 16 * (1 + 0.04 * math.sin(3 * t)), hy - hs * (13 * math.cos(t)
        - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in np.linspace(0, 2 * math.pi, 160)]
di.polygon(pts, fill=RED + (255,))
di.line(pts + [pts[0]], fill=RED + (255,), width=5, joint='curve')
ink = ink.rotate(-8, resample=Image.BICUBIC, center=(hx, hy))
hf = ImageFont.truetype('/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf', 104)
word = marker_layer((900, 300)); dw = ImageDraw.Draw(word)
dw.text((450, 150), 'Mummy', font=hf, fill=RED + (255,), anchor='mm', stroke_width=4, stroke_fill=RED + (255,))
word = word.rotate(2.5, resample=Image.BICUBIC)                                    # rising to the right, hand-written
cxm = colsx[4] + colsx[5]
ink.alpha_composite(word, (int(cxm - 450), int(rowsy[2] * 2 + 104 - 150)))
ink = ink.filter(ImageFilter.GaussianBlur(0.8))
a = np.asarray(ink, np.float32)[..., 3:] / 255 * 0.94
cal = Image.fromarray(np.clip(np.asarray(cal, np.float32) * (1 - a) + np.asarray(ink, np.float32)[..., :3] * a, 0, 255).astype(np.uint8))
cal = np.asarray(cal).astype(np.float32)
for f in range(310, 334):
    p = cal.copy(); u_ = (f - 310) / 23
    M.pool(p, (1300 + 160 * u_) * 2, (600 - 40 * u_) * 2, 320 * 2, 240 * 2, colour=(255, 214, 150), amt=0.10, mode='screen')
    frames[f] = cam(p, f, 310, 333, 1.55, 1.72, (PW * 0.99, PH * 1.32), (911 * 2 * 0.985, 654 * 2))
USED['K7'] = ['v4/CAL-morning.png + code dates, 19 cell redrawn (heart, "Mummy")']

# ------------------------------------------------------------------ QA: black, flash, frozen, cut timing
lum = np.array([fr.mean() for fr in frames])
dif = np.array([0.0] + [np.abs(frames[i] - frames[i - 1]).mean() for i in range(1, N_FRAMES)])
cut_starts = {c[1] for c in CUTS}
print('QA black frames (<12):', [i for i in range(N_FRAMES) if lum[i] < 12])
print('QA flash (luma jump >35 inside a cut):', [i for i in range(1, N_FRAMES) if i not in cut_starts and abs(lum[i] - lum[i - 1]) > 35])
frozen = [i for i in range(1, N_FRAMES) if dif[i] < 0.05]
print('QA frozen (identical to previous):', frozen)
print('QA cut starts (frame, s):', [(c[0], c[1], round(c[1] / FPS, 3)) for c in CUTS], 'contact', CONTACT, round(CONTACT / FPS, 3))
for k, v in USED.items(): print(' ', k, v)

# ------------------------------------------------------------------ contact sheet
tw_, th_ = 480, 270
sheet = Image.new('RGB', (tw_ * 4, (th_ + 28) * 4), (20, 20, 20)); sd = ImageDraw.Draw(sheet)
lf = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 20)
for i, (name, a, b) in enumerate(CUTS):
    for j, fr in enumerate((a, b)):
        k = i * 2 + j; x, y = (k % 4) * tw_, (k // 4) * (th_ + 28)
        sheet.paste(Image.fromarray(np.clip(frames[fr], 0, 255).astype(np.uint8)).resize((tw_, th_), Image.LANCZOS), (x, y + 28))
        sd.text((x + 6, y + 4), f'{name} {"first" if j == 0 else "last"}  f{fr}  {fr / FPS:.3f}s', font=lf, fill=(255, 255, 255))
sheet.save(os.path.join(RENDER, 'hook-v6-cuts.png'))

# ------------------------------------------------------------------ write
silent = os.path.join(OUT, 'hook-v6-silent.mp4'); final = os.path.join(RENDER, 'hook-v6.mp4')
pr = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                       '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '15', silent],
                      stdin=subprocess.PIPE)
for fr in frames: pr.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
pr.stdin.close(); pr.wait()
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', silent, '-t', '13.9', '-i', AUDIO, '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', '13.9167', final], check=True)
print('wrote', final)
