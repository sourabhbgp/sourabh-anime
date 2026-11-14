"""Film 02 hook v4 build (0 to 13.90 s, 334 frames at 24 fps) on the locked posted hook audio.

Plates and motion sheets: frames/A-hook-s1-s2/h5/v4/ (K1b, K2a, K3, F5 + F5-clean, K5-final + K5-noladle,
CLOCK-close, CAL-morning; mo/SH-*.png in-between sheets made from crops of the plates, mo/crops.json).
Method: one locked plate per shot; moving parts pasted from sheet cells registered on a stable area; faces by
features only (eyes, brows, mouth) through fixed feathered ellipses; props (ladle) as sprites moved in code.
Run: .venv-parler/bin/python projects/film-02-mummy-birthday/video/cuts/hook-v3/build_hook.py
"""
import json, os, subprocess, wave
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.abspath(os.path.join(HERE, '../../..'))
V4 = os.path.join(PROJ, 'frames/A-hook-s1-s2/h5/v4')
MO = os.path.join(V4, 'mo')
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
FPS, W, H = 24, 1920, 1080
PW, PH = 1672, 941
AUDIO = os.path.join(PROJ, 'audio/film-audio-v5.wav')
CROPS = json.load(open(os.path.join(MO, 'crops.json')))

def load(name, size=(PW, PH)):
    im = Image.open(os.path.join(V4, name) if not os.path.isabs(name) else name).convert('RGB')
    if size: im = im.resize(size, Image.LANCZOS)
    return np.asarray(im).astype(np.float32)

def ease(t): t = min(max(t, 0.0), 1.0); return 0.5 - 0.5 * np.cos(np.pi * t)

def blur_mask(m, r):
    im = Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))
    return np.asarray(im).astype(np.float32) / 255.0

def dilate(m, k):
    im = Image.fromarray((m > 0.5).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(k))
    return np.asarray(im).astype(np.float32) / 255.0

def erode(m, k):
    im = Image.fromarray((m > 0.5).astype(np.uint8) * 255).filter(ImageFilter.MinFilter(k))
    return np.asarray(im).astype(np.float32) / 255.0

def ellipse(h, w, cx, cy, rx, ry, feather):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(feather))).astype(np.float32) / 255.0

def sheet_cells(path, rows, cols, size):
    im = Image.open(path).convert('RGB'); a = np.asarray(im).astype(int)
    white = a.min(axis=2) > 232
    def segs(frac, n, k):
        idx = np.where(frac > 0.85)[0]
        if len(idx) == 0: return [(i * n // k, (i + 1) * n // k) for i in range(k)]
        groups = np.split(idx, np.where(np.diff(idx) > 1)[0] + 1)
        out, prev = [], 0
        for g in groups:
            if g[0] - prev > 40: out.append((prev, g[0]))
            prev = g[-1] + 1
        if n - prev > 40: out.append((prev, n))
        if len(out) != k: return [(i * n // k, (i + 1) * n // k) for i in range(k)]
        return out
    cs = segs(white.mean(axis=0), im.width, cols); rs = segs(white.mean(axis=1), im.height, rows)
    cells = []
    for r in rs:
        for c in cs:
            cells.append(np.asarray(im.crop((c[0], r[0], c[1], r[1])).resize(size, Image.LANCZOS)).astype(np.float32))
    return cells

def register(cell, base, box, rng=16, step=1):
    """shift (dx, dy) that moves CELL onto BASE, best normalized correlation over box (x0, y0, x1, y1)."""
    ga, gb = cell.mean(axis=2), base.mean(axis=2)
    x0, y0, x1, y1 = box
    t = gb[y0:y1, x0:x1]; t = t - t.mean(); tn = np.sqrt((t * t).sum()) + 1e-6
    best = (-2, 0, 0)
    H_, W_ = ga.shape
    for dy in range(-rng, rng + 1, step):
        for dx in range(-rng, rng + 1, step):
            ys, xs = y0 - dy, x0 - dx
            if ys < 0 or xs < 0 or ys + (y1 - y0) > H_ or xs + (x1 - x0) > W_: continue
            q = ga[ys:ys + (y1 - y0), xs:xs + (x1 - x0)]; q = q - q.mean()
            s = (q * t).sum() / ((np.sqrt((q * q).sum()) + 1e-6) * tn)
            if s > best[0]: best = (s, dx, dy)
    return best[1], best[2], best[0]

def shift(img, dx, dy):
    return np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).transform(
        (img.shape[1], img.shape[0]), Image.AFFINE, (1, 0, -dx, 0, 1, -dy), resample=Image.BILINEAR,
        fillcolor=None)).astype(np.float32) if img.ndim == 3 else img

def paste(plate, box, patch, mask):
    x0, y0, x1, y1 = box
    out = plate.copy(); m = mask[..., None]
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + patch * m
    return out

def camera(img, s, cx, cy):
    """crop a 1/s window centred near (cx, cy) in plate pixels, resize to 1920x1080."""
    h, w = img.shape[:2]; cw, ch = w / s, h / s
    x0 = min(max(cx - cw / 2, 0), w - cw); y0 = min(max(cy - ch / 2, 0), h - ch)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))).astype(np.float32)

def sprite_from_diff(full, clean, box, thr=28, grow=5, soft=2):
    x0, y0, x1, y1 = box
    d = np.abs(full[y0:y1, x0:x1] - clean[y0:y1, x0:x1]).mean(axis=2)
    m = (d > thr).astype(np.float32)
    m = erode(m, 3); m = dilate(m, grow)
    try:
        import scipy.ndimage as nd
        m = nd.binary_fill_holes(m > 0.5).astype(np.float32)
    except Exception:
        pass
    m = blur_mask(m, soft)
    return full[y0:y1, x0:x1].copy(), m

def place_sprite(plate, rgb, alpha, cx, cy, angle=0.0, scale=1.0):
    """composite sprite (rgb, alpha) with its centre at (cx, cy), rotated (degrees) and scaled."""
    h, w = alpha.shape
    rgba = np.dstack([rgb, alpha * 255]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(rgba, 'RGBA')
    if scale != 1.0: im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)
    im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    base = Image.fromarray(np.clip(plate, 0, 255).astype(np.uint8)).convert('RGBA')
    base.alpha_composite(im, (int(round(cx - im.width / 2)), int(round(cy - im.height / 2))))
    return np.asarray(base.convert('RGB')).astype(np.float32)

def draw_hands(plate, cx, cy, r, hour, minute, alpha=1.0, color=(30, 22, 18)):
    im = Image.fromarray(np.clip(plate, 0, 255).astype(np.uint8)).convert('RGBA')
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = int(255 * alpha)
    def hand(frac, length, width):
        ang = 2 * np.pi * frac - np.pi / 2
        d.line([(cx, cy), (cx + length * np.cos(ang), cy + length * np.sin(ang))], fill=color + (a,), width=width)
    hand(((hour % 12) + minute / 60) / 12, r * 0.52, max(2, int(r * 0.075)))
    hand(minute / 60, r * 0.78, max(2, int(r * 0.05)))
    d.ellipse([cx - r * 0.06, cy - r * 0.06, cx + r * 0.06, cy + r * 0.06], fill=color + (a,))
    im.alpha_composite(lay)
    return np.asarray(im.convert('RGB')).astype(np.float32)

def audio_rms(t0, t1):
    sr = 48000
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', AUDIO, '-ac', '1',
                          '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    n = sr // FPS
    return np.array([np.sqrt((x[i * n:(i + 1) * n] ** 2).mean() + 1e-9) for i in range(len(x) // n)])

def load_clip(name, n_out, s0=0, s1=None):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(HERE, 'anisora', name), '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                            '-of', 'csv=p=0', os.path.join(HERE, 'anisora', name)], capture_output=True, text=True).stdout
    w, h = map(int, probe.strip().split(','))
    src = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    s1 = len(src) - 1 if s1 is None else s1
    out = []
    for i in range(n_out):
        pos = s0 + (s1 - s0) * i / (n_out - 1); a = int(pos); b = min(a + 1, len(src) - 1); t = pos - a
        fr = src[a].astype(np.float32) * (1 - t) + src[b].astype(np.float32) * t
        out.append(np.asarray(Image.fromarray(fr.astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(np.float32))
    return out

USE_ANI = os.environ.get('ANI', '1') == '1'
frames = []

# ---------------- K1: 0.00 to 2.75 (66 f), ARCH wide, stir + mouth, push 1.00 -> 1.20 ----------------
k1 = load('K1b.png')
sb = tuple(CROPS['stir']); sw, sh = sb[2] - sb[0], sb[3] - sb[1]
stir_cells = sheet_cells(os.path.join(MO, 'SH-stir.png'), 3, 3, (sw, sh))
base_stir = k1[sb[1]:sb[3], sb[0]:sb[2]]
stir_layers = []
for c in stir_cells:
    dx, dy, sc = register(c, base_stir, (40, 160, 200, 230), rng=14)
    c2 = shift(c, dx, dy)
    d = np.abs(c2 - base_stir).mean(axis=2)
    m = (d > 26).astype(np.float32); m = erode(m, 5); m = dilate(m, 15)
    m[:, 300:] *= np.linspace(1, 0, sw - 300)[None, :]      # never touch her body at the right edge
    m[:16, :] = 0; m[-16:, :] = 0; m[:, :16] = 0              # stay off the cell borders
    m[:, 230:300][(np.arange(sh) > 150)] = 0                   # counter objects (spatula, canister) from the plate
    stir_layers.append((c2, m))
union = np.clip(sum(m for _, m in stir_layers), 0, 1); union = blur_mask(union, 6)
stir_comp = [base_stir * (1 - union[..., None]) + c * union[..., None] for c, _ in stir_layers]

mb = tuple(CROPS['mouth1']); mw, mh = mb[2] - mb[0], mb[3] - mb[1]
mouth_cells = sheet_cells(os.path.join(MO, 'SH-mouth1.png'), 3, 3, (mw, mh))
base_m = k1[mb[1]:mb[3], mb[0]:mb[2]]
m_mouth = ellipse(mh, mw, 137, 127, 30, 19, 4)
m_eyes = ellipse(mh, mw, 128, 88, 36, 11, 3)
mouth_reg = [shift(c, *register(c, base_m, (55, 40, 170, 165), rng=12)[:2]) for c in mouth_cells]
rms = audio_rms(0.0, 2.75)
loud = rms / (np.percentile(rms[:58], 90) + 1e-6)
# cells: 0 open smile, 1 closed smile, 2 'e', 3 'aa', 4 'oo', 5 'm', 6 half-open, 7 blink closed, 8 blink half
blink_at = 30 + int(np.argmin(loud[30:46]))
mouth_seq = []
prev, hold = 1, 0
for f in range(66):
    if f >= 58: st = 0                                     # frozen mid-word when the shout comes
    elif loud[f] < 0.18: st = 1
    elif loud[f] < 0.40: st = 6 if (f // 3) % 2 else 5
    elif loud[f] < 0.70: st = 2 if (f // 3) % 2 else 4
    else: st = 3
    if hold < 2 and f < 58: st = prev                      # hold every mouth at least 2 frames
    hold = hold + 1 if st == prev else 0; prev = st
    mouth_seq.append(st)
for f in range(66):
    p = k1.copy()
    si = [0, 1, 2, 3, 4, 5][(f // 4) % 6] if f < 60 else (6 if f < 62 else (7 if f < 64 else 8))
    p[sb[1]:sb[3], sb[0]:sb[2]] = stir_comp[si]
    st = mouth_seq[f]
    patch = base_m * (1 - m_mouth[..., None]) + mouth_reg[st] * m_mouth[..., None]
    if f in (blink_at, blink_at + 3): patch = patch * (1 - m_eyes[..., None]) + mouth_reg[8] * m_eyes[..., None]
    if f in (blink_at + 1, blink_at + 2): patch = patch * (1 - m_eyes[..., None]) + mouth_reg[7] * m_eyes[..., None]
    p[mb[1]:mb[3], mb[0]:mb[2]] = patch
    e = ease(f / 65)
    frames.append(camera(p, 1.0 + 0.20 * e, PW / 2 + (800 - PW / 2) * e, PH / 2 + (430 - PH / 2) * e))
print('K1 done, blink at', blink_at)
if USE_ANI:
    frames = load_clip('K1-stir.mp4', 66, 0, 44)
    print('K1 = AniSora')

# ---------------- K2: 2.75 to 5.00 (54 f), ARCH medium close, features-only drain ----------------
k2 = load('K2a.png')
fb = tuple(CROPS['face2']); fw, fh = fb[2] - fb[0], fb[3] - fb[1]
face_cells = sheet_cells(os.path.join(MO, 'SH-face2.png'), 2, 3, (fw, fh))
base_f = k2[fb[1]:fb[3], fb[0]:fb[2]]
m_feat = np.maximum(ellipse(fh, fw, 275, 262, 152, 88, 10), ellipse(fh, fw, 318, 405, 102, 60, 10))
m_lids = ellipse(fh, fw, 275, 282, 150, 46, 8)           # eyes only (no brows) for the blink
face_reg = []
for i, c in enumerate(face_cells):
    dx, dy, sc = register(c, base_f, (90, 90, 470, 500), rng=18)
    c2 = shift(c, dx, dy)
    if i == 5:   # blink: eyelids from cell 6 on top of the hurt state (cell 5), brows and mouth unchanged
        prev = face_reg[4]
        face_reg.append(prev * (1 - m_lids[..., None]) + c2 * m_lids[..., None])
    else:
        face_reg.append(base_f * (1 - m_feat[..., None]) + c2 * m_feat[..., None])
# state schedule (frame offsets in K2): keys (frame, state); dissolve 7 frames into each new state
keys = [(0, 0), (4, 1), (16, 2), (26, 3), (35, 4), (45, 5), (48, 4)]
def face_at(t):
    cur = face_reg[keys[0][1]]
    for i, (kf, stt) in enumerate(keys):
        if t < kf: break
        prev_state = keys[i - 1][1] if i > 0 else stt
        dur = 2 if stt == 5 or prev_state == 5 else 3
        w = ease((t - kf) / dur)
        cur = face_reg[prev_state] * (1 - w) + face_reg[stt] * w
    return cur
for f in range(54):
    p = k2.copy(); p[fb[1]:fb[3], fb[0]:fb[2]] = face_at(f)
    e = ease(f / 53)
    frames.append(camera(p, 1.0 + 0.05 * e, 960, 330))
print('K2 done')
if USE_ANI:
    frames = frames[:66] + load_clip('K2-drain.mp4', 54)
    print('K2 = AniSora')

# ---------------- K3: 5.00 to 6.92 (46 f), HIP close, the grip opens ----------------
k3 = load('K3.png')
rb = tuple(CROPS['release']); rw, rh = rb[2] - rb[0], rb[3] - rb[1]
rel_cells = sheet_cells(os.path.join(MO, 'SH-releaseA.png'), 2, 2, (rw, rh))
base_r = k3[rb[1]:rb[3], rb[0]:rb[2]]
rel_layers = []
for c in rel_cells:
    dx, dy, sc = register(c, base_r, (640, 60, 940, 520), rng=20)
    c2 = shift(c, dx, dy)
    d = np.abs(c2 - base_r).mean(axis=2)
    m = (d > 30).astype(np.float32); m = erode(m, 5); m = dilate(m, 17)
    m[:, :250] = 0; m[:, 660:] = 0                            # hand and ladle column only
    rel_layers.append((c2, m))
union_r = blur_mask(np.clip(sum(m for _, m in rel_layers), 0, 1), 6)
rel_comp = [base_r * (1 - union_r[..., None]) + c * union_r[..., None] for c, _ in rel_layers]
rkeys = [(0, 0), (14, 1), (29, 2), (38, 3)]
def rel_at(t):
    cur = rel_comp[0]
    for i, (kf, stt) in enumerate(rkeys):
        if t < kf: break
        prev_state = rkeys[i - 1][1] if i > 0 else stt
        w = ease((t - kf) / (5 if i < 2 else 1))
        cur = rel_comp[prev_state] * (1 - w) + rel_comp[stt] * w
    return cur
for f in range(46):
    p = k3.copy(); p[rb[1]:rb[3], rb[0]:rb[2]] = rel_at(f)
    e = ease(f / 45)
    frames.append(camera(p, 1.0 + 0.06 * e, PW / 2, PH / 2 + 60 * e))
print('K3 done')
if USE_ANI:
    frames = frames[:120] + load_clip('K3-slip.mp4', 46, 0, 32)
    print('K3 = AniSora')

# ---------------- K4: 6.92 to 8.41 (36 f), FEET, slow-motion fall, last frame just before contact ----------------
f5 = load(os.path.join(V4, '..', 'F5.png')); f5c = load('F5-clean.png')
lbox = (930, 60, 1250, 660)
plate4 = f5.copy()
mm = np.zeros((PH, PW), np.float32); mm[lbox[1]:lbox[3], lbox[0]:lbox[2]] = 1; mm = blur_mask(mm, 12)
plate4 = f5 * (1 - mm[..., None]) + f5c * mm[..., None]
spr_rgb, spr_a = sprite_from_diff(f5, f5c, lbox, thr=30, grow=5)
ys, xs = np.nonzero(spr_a > 0.5); scy, scx = ys.mean(), xs.mean()          # sprite centre inside lbox
start = (lbox[0] + scx - 40, -260); land = (1010, 700)
for f in range(36):
    t = f / 35.0
    y = start[1] + (land[1] - start[1]) * (0.35 * t + 0.65 * t * t)          # slow motion, gently accelerating
    x = start[0] + (land[0] - start[0]) * t
    ang = -10 + 55 * t
    p = place_sprite(plate4, spr_rgb, spr_a, x, y, angle=ang)
    frames.append(camera(p, 1.0 + 0.02 * t, PW / 2, PH / 2))
print('K4 done')

# ---------------- K5: 8.41 to 10.91 (60 f), main frame, bounce + splash, then the push ----------------
k5 = load('K5-final.png'); k5n = load('K5-noladle.png')
fbox = (690, 800, 1010, 941)
mm = np.zeros((PH, PW), np.float32); mm[fbox[1]:fbox[3], fbox[0]:fbox[2]] = 1; mm = blur_mask(mm, 10)
plate5 = k5 * (1 - mm[..., None]) + k5n * mm[..., None]
plate5 = draw_hands(plate5, 556, 122, 38, 8, 0)                             # 8:00 pm
lad_rgb, lad_a = sprite_from_diff(k5, k5n, fbox, thr=26, grow=5)
whiteish = (lad_rgb.min(axis=2) > 175) & ((lad_rgb.max(axis=2) - lad_rgb.min(axis=2)) < 45)
milk_a = lad_a * blur_mask(dilate(whiteish.astype(np.float32), 5), 2)
steel_a = np.clip(lad_a - milk_a, 0, 1)
ys, xs = np.nonzero(lad_a > 0.5); lcy, lcx = ys.mean(), xs.mean()
bounce = [(0, 0), (-10, 3), (-16, 5), (-14, 4), (-8, 2), (0, 0), (-4, 1), (-5, 1), (-3, 0), (0, 0)]   # (dy, angle)
for f in range(60):
    p = plate5.copy()
    sp = min(f / 6.0, 1.0)
    if sp > 0:
        p = place_sprite(p, lad_rgb, milk_a * sp, fbox[0] + lcx, fbox[1] + lcy, scale=0.6 + 0.4 * sp)
    dy, ang = bounce[f] if f < len(bounce) else (0, 0)
    p = place_sprite(p, lad_rgb, steel_a, fbox[0] + lcx, fbox[1] + lcy + dy, angle=ang)
    e = ease((f - 14) / 45.0) if f >= 14 else 0.0
    frames.append(camera(p, 1.0 + 0.35 * e, PW / 2 + (705 - PW / 2) * e, PH / 2 + (330 - PH / 2) * e))
print('K5 done')

# ---------------- K6: 10.91 to 12.91 (48 f), rewind, then whip to the kitchen clock ----------------
src = list(frames)                                   # 262 rendered frames, picture 0 .. 10.91
def rewind_look(img, k=1.0):
    g = img.mean(axis=2, keepdims=True)
    out = img * (1 - 0.45 * k) + g * 0.45 * k
    out = out * (1 - 0.08 * k) + np.array([150, 160, 175], np.float32) * 0.08 * k
    lines = (np.arange(H) % 4 == 0)[:, None, None] * 10 * k
    return out - lines
glyph = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glyph)
fnt = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 64)
gd.text((70, 50), '<<', font=fnt, fill=(255, 255, 255, 200))
def add_glyph(img, k):
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
    g = glyph.copy(); g.putalpha(Image.fromarray((np.asarray(glyph)[..., 3] * k).astype(np.uint8)))
    im.alpha_composite(g); return np.asarray(im.convert('RGB')).astype(np.float32)
N_REW = 36
for i in range(N_REW):
    t = i / (N_REW - 1)
    pos = len(src) - 1 - (len(src) - 1) * ease(t)            # slow -> fast -> slow back to frame 0
    a, b = int(np.floor(pos)), min(int(np.floor(pos)) + 1, len(src) - 1); w = pos - a
    img = src[a] * (1 - w) + src[b] * w
    frames.append(add_glyph(rewind_look(img), 1.0))
clock = load('CLOCK-close.png')
CX, CY, CR = 778, 402, 255
for i in range(12):
    t = i / 11.0
    total = 12.5 * 60 + 720                                   # 8:00 pm back to 7:30 am, plus one extra full turn
    mins = (20 * 60) - total * ease(t)
    hh, mmn = (mins // 60) % 12, mins % 60
    p = draw_hands(clock, CX, CY, CR, hh, mmn)
    warm = ease(t)
    p = p * (1 + 0.12 * warm) + np.array([18, 10, -6], np.float32) * warm   # night amber -> morning gold
    img = camera(p, 1.0, PW / 2, PH / 2)
    if i < 3:                                                  # whip: horizontal blur from the rewind into the clock
        k = 1 - i / 3.0
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(int(30 * k) + 1))
        img = np.asarray(im).astype(np.float32) * (1 - 0.5 * k) + frames[-1] * 0.5 * k
    frames.append(add_glyph(rewind_look(img, 1 - t), 1 - t))
print('K6 done')

# ---------------- K7: 12.91 to 13.90 (24 f), morning calendar ----------------
cal = Image.open(os.path.join(V4, 'CAL-morning.png')).convert('RGB').resize((PW, PH), Image.LANCZOS)
d = ImageDraw.Draw(cal)
colsx = [527, 612, 697, 782, 868, 953, 1040, 1127]; rowsy = [473, 545, 617, 689, 760, 832]
nf = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 17)
for r in range(5):
    for c in range(7):
        day = r * 7 + c + 1
        if day > 30 or (r, c) == (2, 4): continue
        d.text((colsx[c] + 7, rowsy[r] + 5), str(day), font=nf, fill=(70, 55, 45))
hf = ImageFont.truetype('/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf', 16)
d.text((878, 692), 'Mummy', font=hf, fill=(200, 30, 40))
cal = np.asarray(cal).astype(np.float32)
for f in range(24):
    e = ease(f / 23)
    frames.append(camera(cal, 1.0 + 0.04 * e, PW / 2, PH / 2 + 60 * e))
print('K7 done, total frames', len(frames))

# ---------------- write ----------------
silent = os.path.join(OUT, 'hook-v4-silent.mp4'); final = os.path.join(OUT, 'hook-v4.mp4')
p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                      '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '15', silent],
                     stdin=subprocess.PIPE)
for fr in frames: p.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', silent, '-t', '13.9', '-i', AUDIO, '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', '13.9167', final], check=True)
print('wrote', final)
