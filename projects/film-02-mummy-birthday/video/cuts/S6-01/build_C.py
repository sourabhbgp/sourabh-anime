#!/usr/bin/env python3
"""Block C builder (S6, S7, S8). One plate per cut, drawn states swapped on frames (hard for faces, short fades for
light/hands), screens drawn in Python into the drawn screen area (masked so hands stay on top), light kits, one
camera (log-space smoothstep), lanczos resample from the 1672x941 source straight to 1920x1080 per frame (one
resample, so pushes stay sharp). Output: video/cuts/<CUT>/out.mp4, no audio.
Run: .venv-parler/bin/python build_C.py [CUT ...]"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))  # film project
FR = os.path.join(ROOT, 'frames')
CUTS = os.path.join(ROOT, 'video', 'cuts')
PHOTO = os.path.join(ROOT, 'frames', 'C-s6-s8', 'class2-photo-lettered.png')  # the posted reel's photo with the crayon 'Happy Birthday Mummy'
sys.path.insert(0, os.path.join(ROOT, 'video', 'cuts', '_B'))
from render_b import game_screen as _b_game  # ONE game image for the film (block B's)
sys.path.insert(0, os.path.join(ROOT, 'video', 'lib'))
import motion as M  # shared motion module (video/lib/motion.py); kits below stay until each cut's motion pass
W, H, FPS, SAFE = 1920, 1080, 24, 1.012
_T = json.load(open(os.path.join(ROOT, 'audio', 'timeline.json')))
TL = {c['id']: c for c in _T['cuts']}
LN = {l['id']: l for l in _T['lines']}
def EV(key):
    """times (s, film clock) of the sound events whose text contains key, from timeline.json (never hard-coded)."""
    v = [e['t'] for e in _T['sound_events'] if key in e['what']]
    assert v, key; return v
FONT = '/System/Library/Fonts/Avenir Next.ttc'

def font(sz, bold=False):  # upright Arial, same as block B's screens
    for q in (['/System/Library/Fonts/Supplemental/Arial Bold.ttf'] if bold else []) + ['/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc']:
        if os.path.exists(q): return ImageFont.truetype(q, sz)
    return ImageFont.load_default()

def patch(base, src, box, feather=10):
    """paste only a feathered box of src onto base (eyes, mouth): the rest of the frame stays identical."""
    x0, y0, x1, y1 = box; m = np.zeros(base.shape[:2], np.float32); m[y0:y1, x0:x1] = 1
    m = ndimage.gaussian_filter(m, feather)[..., None]; m[m < 0.002] = 0
    return base * (1 - m) + src * m

def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
def C(n): return load(os.path.join(FR, 'C-s6-s8', n))
def clamp(u): return max(0.0, min(1.0, u))
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)

def cam_path(z0, z1, c0, c1, f0, f1):
    def fn(f):
        u = smooth((f - f0) / max(1, (f1 - f0)))
        z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * u)
        return z, c0[0] + (c1[0] - c0[0]) * u, c0[1] + (c1[1] - c0[1]) * u
    return fn

def view(img, z, cx, cy):
    ih, iw = img.shape[:2]
    s = max(W / iw, H / ih) * z * SAFE
    w, h = W / s, H / s
    x = min(max(cx * iw - w / 2, 0), iw - w); y = min(max(cy * ih - h / 2, 0), ih - h)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return im.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + h))

def screen_mask(img, thr, box, warm=False):
    L = img.mean(2); m = L > thr
    if warm: m = m | (img[..., 0] > 170)  # the drawn screen's orange half
    z = np.zeros_like(m); x0, y0, x1, y1 = box; z[y0:y1, x0:x1] = m[y0:y1, x0:x1]
    lab, n = ndimage.label(z); sz = ndimage.sum(z, lab, range(1, n + 1)); m = lab == (np.argmax(sz) + 1)
    m = ndimage.binary_closing(m, iterations=2); m = ndimage.binary_dilation(m, iterations=1)
    m = ndimage.gaussian_filter(m.astype(np.float32), 0.9)
    ys, xs = np.nonzero(m > 0.5)
    return m[..., None], (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)

def hull_screen_mask(geom_img, frame_img, box, thr=170):
    """Screen outline = smooth convex hull of the drawn screen in a clean drawing (no jagged edge, drawn shadows
    inside it are covered), minus skin in frame_img (his finger stays on top). Returns (mask HxWx1, bbox)."""
    from scipy.spatial import ConvexHull
    a = geom_img; L = a.mean(2); m = (L > thr) & (a[..., 2] > 190) & (a[..., 0] < a[..., 2])  # bright, blue-white screen (incl. its cyan corner)
    z = np.zeros_like(m); x0, y0, x1, y1 = box; z[y0:y1, x0:x1] = m[y0:y1, x0:x1]
    lab, n = ndimage.label(z); sz = ndimage.sum(z, lab, range(1, n + 1)); z = lab == (np.argmax(sz) + 1)
    ys, xs = np.nonzero(z); pts = np.stack([xs, ys], 1).astype(float); hull = pts[ConvexHull(pts).vertices]
    c = hull.mean(0); hull = c + (hull - c) * (1 + 1.5 / np.linalg.norm(hull - c, axis=1))[:, None]
    g = Image.new('L', (a.shape[1], a.shape[0]), 0); ImageDraw.Draw(g).polygon([tuple(p) for p in hull], fill=255)
    g = np.asarray(g.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    f = frame_img; skin = (f[..., 0] > f[..., 2] + 18) & (f[..., 0] > 80)
    skin = ndimage.binary_dilation(ndimage.binary_opening(skin, iterations=1), iterations=1)
    sk = ndimage.gaussian_filter(skin.astype(np.float32), 0.8)
    return (g * (1 - sk))[..., None], (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)

def paste_screen(img, mask, bbox, content):
    """content: PIL RGB sized to bbox; fills the drawn screen only (hands stay)."""
    x0, y0, x1, y1 = bbox
    out = img.copy()
    c = np.asarray(content.convert('RGB').resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32)
    m = mask[y0:y1, x0:x1]
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + c * m
    return out

def glow(img, cx, cy, r, color, amt):
    ih, iw = img.shape[:2]
    yy, xx = np.mgrid[0:ih, 0:iw].astype(np.float32)
    g = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)))[..., None]
    return img + g * np.array(color, np.float32) * amt

_G = {}
def glow_cached(key, shape, cx, cy, r):
    if key not in _G:
        ih, iw = shape[:2]; yy, xx = np.mgrid[0:ih, 0:iw].astype(np.float32)
        _G[key] = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)))[..., None]
    return _G[key]

def grey(img, amt):
    L = (img * np.array([0.3, 0.59, 0.11], np.float32)).sum(2, keepdims=True)
    g = img * (1 - amt) + L * amt
    g = 18 + g * 0.88  # lifted blacks, softer contrast: memory
    g = g * np.array([0.98, 1.0, 1.03], np.float32)
    ih, iw = img.shape[:2]
    yy, xx = np.mgrid[0:ih, 0:iw].astype(np.float32)
    v = 1 - 0.35 * (((xx / iw - 0.5) ** 2 + (yy / ih - 0.5) ** 2) / 0.5) ** 1.2
    return g * v[..., None]

# ---------------- screens ----------------
def game(w, h, t, flash=0.0, hit=False, elim=0.0, dim=1.0):
    """Block B's game (same image as S5) + our moments: muzzle flash, hit marker, ELIMINATED."""
    gw = max(w, int(h * 16 / 9))  # a side-on (narrow) screen: draw the game at 16:9 and squeeze it in (foreshortening)
    a = _b_game(gw, h, int(round(t * FPS)))
    if gw != w: a = np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((w, h), Image.LANCZOS), np.float32)
    if flash > 0:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        g = np.exp(-(((xx - w * 0.72) ** 2 + (yy - h * 0.7) ** 2) / (2 * (w * 0.12) ** 2)))[..., None]
        a = a + g * np.array([255, 230, 150], np.float32) * flash * 1.4
    if elim > 0:
        a = a * (1 - 0.55 * elim) + np.array([150, 20, 20], np.float32) * 0.55 * elim
    im = Image.fromarray(np.clip(a * dim, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    if hit:
        cx, cy, s = w / 2, h / 2, max(4, w * 0.018)
        for p_, q_ in (((-1, -1), (-0.4, -0.4)), ((1, -1), (0.4, -0.4)), ((-1, 1), (-0.4, 0.4)), ((1, 1), (0.4, 0.4))):
            d.line([(cx + p_[0] * s * 1.6, cy + p_[1] * s * 1.6), (cx + q_[0] * s * 1.6, cy + q_[1] * s * 1.6)], fill=(255, 60, 60), width=3)
    if elim > 0:
        side = w < h  # side-on screen running off the frame edge: right-aligned, sized to the visible part
        fe = font(max(12, int(w * (0.115 if side else 0.09))), True); tb = d.textbbox((0, 0), 'ELIMINATED', font=fe)
        d.text(((w - (tb[2] - tb[0]) - w * 0.06) if side else (w - (tb[2] - tb[0])) / 2, h * 0.4), 'ELIMINATED', font=fe, fill=(255, 255, 255))
    return im

def phone_voice(w, h, playing, prog, btn=(0.64, 0.55)):
    """Our own voice-note screen (indigo, as the posted reel): status 11:02, N avatar, Neha / voice note, a bubble with
    the waveform and a round amber play button placed under his fingertip (btn = screen fractions)."""
    im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):  # soft indigo gradient
        u = y / h; d.line([(0, y), (w, y)], fill=(int(34 - 10 * u), int(38 - 10 * u), int(84 - 20 * u)))
    d.text((w * 0.08, h * 0.035), '11:02', font=font(max(8, int(w * 0.06)), True), fill=(225, 228, 240))
    d.rounded_rectangle([w * 0.80, h * 0.04, w * 0.90, h * 0.055], radius=2, outline=(225, 228, 240), width=1)
    d.rectangle([w * 0.81, h * 0.043, w * 0.87, h * 0.052], fill=(225, 228, 240))
    ay = h * 0.15; ar = w * 0.085
    d.ellipse([w * 0.08, ay - ar, w * 0.08 + 2 * ar, ay + ar], fill=(232, 112, 92))
    d.text((w * 0.08 + ar, ay), 'N', font=font(int(ar * 1.1), True), fill=(255, 255, 255), anchor='mm')
    d.text((w * 0.08 + 2.6 * ar, ay - ar * 0.95), 'Neha', font=font(int(w * 0.10), True), fill=(255, 255, 255))
    d.text((w * 0.08 + 2.6 * ar, ay + ar * 0.15), 'voice note', font=font(int(w * 0.065)), fill=(170, 176, 210))
    bx, by = btn[0] * w, btn[1] * h; br = w * 0.075
    x0, x1, y0, y1 = w * 0.06, w * 0.94, by - h * 0.06, by + h * 0.06
    d.rounded_rectangle([x0, y0, x1, y1], radius=w * 0.06, fill=(56, 62, 112))
    wx0, wx1 = x0 + w * 0.06, bx - br - w * 0.05; n = 14
    for i in range(n):
        x = wx0 + (wx1 - wx0) * i / (n - 1); hh = (0.25 + 0.75 * abs(math.sin(i * 1.7 + 0.4))) * (y1 - y0) * 0.30
        col = (246, 178, 60) if playing and (i / (n - 1)) <= prog else (190, 196, 222)
        d.line([(x, by - hh), (x, by + hh)], fill=col, width=max(2, int(w * 0.02)))
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=(246, 178, 60))
    if playing:
        d.rectangle([bx - br * 0.38, by - br * 0.45, bx - br * 0.12, by + br * 0.45], fill=(40, 34, 60))
        d.rectangle([bx + br * 0.12, by - br * 0.45, bx + br * 0.38, by + br * 0.45], fill=(40, 34, 60))
    else:
        d.polygon([(bx - br * 0.3, by - br * 0.45), (bx - br * 0.3, by + br * 0.45), (bx + br * 0.45, by)], fill=(40, 34, 60))
    secs = int(prog * 2.2) if playing else 0
    d.text((bx + br + w * 0.03, by), '0:%02d' % secs, font=font(int(w * 0.06)), fill=(200, 205, 230), anchor='lm')
    return im

PH = Image.open(PHOTO).convert('RGB')
def lock_screen(w, h, clock='10:45', photo_scale=1.0, face_at=None):
    """Photo wallpaper; face_at=(fx, fy) puts his face (photo 0.5, 0.26) at that screen point."""
    pw, ph = PH.size
    k = max(w / pw, h / ph) * photo_scale
    im = PH.resize((int(pw * k), int(ph * k)), Image.LANCZOS)
    if face_at:
        left, top = face_at[0] - 0.5 * im.width, face_at[1] - 0.26 * im.height
        left = min(0, max(w - im.width, left)); top = min(0, max(h - im.height, top))
    else:
        left, top = (w - im.width) / 2, (h - im.height) / 2
    can = Image.new('RGB', (w, h)); can.paste(im, (int(left), int(top)))
    d = ImageDraw.Draw(can); f = font(int(w * 0.2), True)
    tb = d.textbbox((0, 0), clock, font=f); tx = (w - (tb[2] - tb[0])) / 2; ty = h * 0.07
    d.text((tx + 2, ty + 3), clock, font=f, fill=(60, 50, 40)); d.text((tx, ty), clock, font=f, fill=(255, 255, 255))
    return can

def lock_screen2(w, h):
    """Our lock screen (as posted 97.0): the WHOLE class 2 photo with the crayon 'Happy Birthday Mummy' (sun, heart), the
    photo 1.22x the screen width so the lettering fits edge to edge, his left cheek at (0.29, 0.35) of the screen (under
    her thumb pad in S6-05), a small padlock + 10:45 inside the top of the screen, no date, no cards."""
    pw, ph = PH.size; k = 1.22 * w / pw
    im = PH.resize((int(round(pw * k)), int(round(ph * k))), Image.LANCZOS)
    left = 0.5 * w - 0.545 * im.width; top = 0.35 * h - 0.31 * im.height
    bg = PH.resize((w, int(ph * w / pw)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(w * 0.04)).resize((w, h))  # any band edge: soft same-colour fill
    can = bg.copy(); can.paste(im, (int(round(left)), int(round(top))))
    f = font(int(h * 0.05), True); cy = h * 0.075
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((w / 2, cy + h * 0.004), '10:45', font=f, fill=(40, 25, 10, 140), anchor='mm')
    sh = sh.filter(ImageFilter.GaussianBlur(h * 0.005)); can = Image.alpha_composite(can.convert('RGBA'), sh); d = ImageDraw.Draw(can)
    d.text((w / 2, cy), '10:45', font=f, fill=(255, 255, 255, 245), anchor='mm')
    lw, ly = h * 0.012, h * 0.03  # small padlock above the clock
    d.rounded_rectangle([w / 2 - lw, ly, w / 2 + lw, ly + lw * 1.6], radius=2, fill=(255, 255, 255, 230))
    d.arc([w / 2 - lw * 0.7, ly - lw * 1.1, w / 2 + lw * 0.7, ly + lw * 0.4], 180, 360, fill=(255, 255, 255, 230), width=max(2, int(lw * 0.35)))
    a = np.asarray(can.convert('RGB'), np.float32) * 0.93  # night: screen a touch dimmed
    return Image.fromarray(a.astype(np.uint8))

def persp_coeffs(dst, src):
    """PIL PERSPECTIVE coeffs mapping output points dst -> input points src (4 pairs)."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()

_PG = {}
def phone_geom(name):
    """Screen geometry from a clean drawing: smooth convex-hull outline (no jagged threshold edge) + quad for the warp."""
    if name not in _PG:
        from scipy.spatial import ConvexHull
        a = C(name); L = a.mean(2); m = (L > 200) & (a.max(2) - a.min(2) < 60)
        lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1)); m = lab == (np.argmax(sz) + 1)
        ys, xs = np.nonzero(m); pts = np.stack([xs, ys], 1).astype(float); hull = pts[ConvexHull(pts).vertices]
        s, d = xs + ys, xs - ys
        q = np.array([[xs[s.argmin()], ys[s.argmin()]], [xs[d.argmax()], ys[d.argmax()]], [xs[s.argmax()], ys[s.argmax()]], [xs[d.argmin()], ys[d.argmin()]]], float)
        c = q.mean(0); q = c + (q - c) * (1 + 22 / np.linalg.norm(q - c, axis=1))[:, None]  # past the true corner: content always under the outline
        _PG[name] = (hull, q)
    return _PG[name]

def phone_plate(src, K=2, geom='S6-04-v2.png'):
    """Drawing (file name or array) at Kx (lanczos) with the lock screen warped into the drawn screen; the outline is the
    smooth hull of the clean master's screen, hands (skin colour) stay on top."""
    a = C(src) if isinstance(src, str) else src
    hull, q = phone_geom(geom)
    H2, W2 = a.shape[0] * K, a.shape[1] * K
    g = Image.new('L', (W2, H2), 0); c = hull.mean(0); hp = c + (hull - c) * (1 + 2.5 / np.linalg.norm(hull - c, axis=1))[:, None]
    ImageDraw.Draw(g).polygon([tuple(p * K) for p in hp], fill=255); g = np.asarray(g.filter(ImageFilter.GaussianBlur(1.4)), np.float32) / 255
    # keep her skin and the dark ink outline that touches it; everything else inside the smooth outline is our screen
    # (no white halo from the drawn blank screen, no dotted bezel line)
    skin = (a[..., 0] > a[..., 2] + 18) & (a[..., 0] > 80)
    skin = ndimage.binary_opening(skin, iterations=1)
    ink = (a.mean(2) < 95) & ndimage.binary_dilation(skin, iterations=3)
    keep = skin | ink
    if not (isinstance(src, str) and src == geom):  # the thumb on the screen = what differs from the clean master there
        ref = C(geom); d = ndimage.gaussian_filter(np.abs(a - ref).mean(2), 1.0)
        blank = (a.mean(2) > 205) & (a.max(2) - a.min(2) < 45)  # plain drawn screen white (halo, vacated area)
        thumb = ndimage.binary_fill_holes(ndimage.binary_closing(d > 16, iterations=2)) & ~blank
        lab, n = ndimage.label(thumb)
        if n: sz = ndimage.sum(thumb, lab, range(1, n + 1)); thumb = np.isin(lab, 1 + np.nonzero(sz > 200)[0])
        # on the screen keep only her skin and the ink right at its edge; the drawing's other marks there (pale rim, shadow
        # strokes) become a soft light shading of our photo, so nothing reads as a stray line
        ink2 = (a.mean(2) < 110) & ndimage.binary_dilation(skin, iterations=2)
        core = skin | ink2
        keep = (keep & ~thumb) | (thumb & core) | (core & ~ndimage.binary_dilation(thumb, iterations=2))
        soft = thumb & ~core
        shade = np.ones(a.shape[:2], np.float32)
        shade[soft] = np.clip(a.mean(2)[soft] / np.maximum(ref.mean(2)[soft], 1), 0.78, 1.0)
        shade = ndimage.gaussian_filter(shade, 2.5)
    else:
        shade = np.ones(a.shape[:2], np.float32)
    kp = np.asarray(Image.fromarray((keep * 255).astype(np.uint8)).resize((W2, H2), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    mk = (g * (1 - kp))[..., None]
    shade2 = np.asarray(Image.fromarray(shade).resize((W2, H2), Image.BILINEAR), np.float32)[..., None]
    big = np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((W2, H2), Image.LANCZOS), np.float32)
    sw = int(np.linalg.norm(q[1] - q[0]) * K * 1.5); sh = int(np.linalg.norm(q[3] - q[0]) * K * 1.5)
    if (sw, sh) not in _PG: _PG[(sw, sh)] = lock_screen2(sw, sh)
    co = persp_coeffs([tuple(p * K) for p in q], [(0, 0), (sw, 0), (sw, sh), (0, sh)])
    warp = np.asarray(_PG[(sw, sh)].transform((W2, H2), Image.PERSPECTIVE, co, Image.BICUBIC), np.float32)
    return big * (1 - mk) + warp * shade2 * mk

# ---------------- render ----------------
def render(cid, frame_fn, frames=None):
    n = frames or TL[cid]['frames']
    od = os.path.join(CUTS, cid); os.makedirs(od, exist_ok=True)
    out = os.path.join(od, 'out.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), out], stdin=subprocess.PIPE)
    for f in range(n):
        p.stdin.write(np.asarray(frame_fn(f).convert('RGB')).tobytes())
    p.stdin.close(); p.wait()
    print(cid, n, 'frames ->', out, flush=True)

def pick(lst, f):
    v = lst[0][1]  # before the first entry (handle frames): the first state
    for a, b in lst:
        if f >= a: v = b
    return v

def mix(a, b, u): return a if u <= 0 else (b if u >= 1 else a * (1 - u) + b * u)

def shift_to(ref, img):
    """translation that best aligns img to ref (phase correlation on grey), for drifted re-draws."""
    A = ref.mean(2); B = img.mean(2)
    F = np.fft.fft2(A) * np.conj(np.fft.fft2(B)); r = np.fft.ifft2(F / (np.abs(F) + 1e-6)).real
    dy, dx = np.unravel_index(np.argmax(r), r.shape)
    if dy > A.shape[0] / 2: dy -= A.shape[0]
    if dx > A.shape[1] / 2: dx -= A.shape[1]
    return dx, dy

S604_C0, S604_C1 = (0.55, 0.5), (0.63, 0.50)

# ---------------- rough-v2 helpers (motion module, MOTION-DESIGN section 4, code-only)
def ell(shape, x, y, rx, ry, feather):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float32)
    d = np.sqrt(((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2)
    return np.clip((1 - d) * min(rx, ry) / feather + 0.5, 0, 1)

_VS = None
def voice_states():
    """lip-flap states per FILM frame (scripts/lipflap.py run on the CURRENT audio/stems/voice.wav at 24 fps; block B's cached copy is from 17:06, stale)."""
    global _VS
    if _VS is None: _VS = json.load(open(os.path.join(CUTS, 'S6-01', 'voice-states-24.json')))['states']
    return _VS

def mouth_on(cid, f, line_id):
    g = M.film_frame(cid, f); t = g / FPS; l = LN[line_id]
    if not (l['in'] - 1 / FPS <= t <= l['out']): return 0
    st = voice_states(); return st[g] if 0 <= g < len(st) else 0

_MO = {}
def mouths(src_cut):
    if src_cut not in _MO:
        d = os.path.join(CUTS, src_cut, 'mouths')
        _MO[src_cut] = [np.asarray(Image.open(os.path.join(d, 'm%d.png' % k)).convert('RGBA'), np.float32) for k in range(4)]
    return _MO[src_cut]

def put_mouth(img, pats, k):
    a = pats[k]; al = a[..., 3:4] / 255.0
    return img * (1 - al) + a[..., :3] * al

def keys_cam(keys, entry='linear', exit='linear', still=False, flow=True):
    return lambda f: M.cam_keys(f, keys, entry=entry, exit=exit, still=still, flow=flow)

def window_keep(a, box):
    """moonlit window glass as a code mask (bright blue pixels inside the window box), soft: held bright in ADAPT."""
    x0, y0, x1, y1 = box; L = a.mean(2)
    m = np.zeros(a.shape[:2], np.float32); sub = a[y0:y1, x0:x1]
    m[y0:y1, x0:x1] = ((sub[..., 2] > sub[..., 0] * 1.25) & (L[y0:y1, x0:x1] > 45)).astype(np.float32)
    return ndimage.gaussian_filter(m, 6)

def cuts():
    J = {}
    # Joins (MOTION-DESIGN 4.10): hard cuts enter/leave linear; XD/BLEACH joins ease. XD S5-16 > S6-01, BLEACH
    # S7-05 > S7-06 (assembly), XD S7-13 > S8-01, fade after S8-04. Every frame function is pure in f (handles too).

    def s6_01():  # light on > off on the switch event (3 f), then DARK: the last 6 f sink to 0.35 (the switch is the cut)
        a, b = C('S6-01.png'), C('S6-01-b.png'); n = TL['S6-01']['frames']
        fs = round((EV('light switch')[0] - TL['S6-01']['start']) * FPS) - 1
        cam = keys_cam([(0, 1.0, 0.5, 0.5), (n - 1, 1.04, 0.52, 0.5)], entry='ease', exit='ease')
        def fn(f):
            img = mix(a, b, (f - fs) / 3)
            k = 1.0 - 0.65 * M.ease((f - (n - 7)) / 6) if f >= n - 7 else 1.0
            return M.view(img * k, *cam(f))
        return fn
    J['S6-01'] = s6_01
    def s6_02():  # ADAPT into the dark from 0.35 (the moonlit window held), room comes out over 30 f; pull 1.06 > 1.00
        a = C('S6-02-v2.png'); n = TL['S6-02']['frames']; keep = window_keep(a, (150, 80, 470, 480))
        cam = keys_cam([(0, 1.06, 0.4, 0.5), (n - 1, 1.0, 0.5, 0.5)])
        return lambda f: M.view(M.adapt_in(a, f, 0, start=0.35, frames=30, keep=keep), *cam(f))
    J['S6-02'] = s6_02
    def s6_03():  # she wakes the phone (QA 19): face dark, the screen light comes up once; then SCRL breathe on her face
        a = C('S6-03.png'); n = TL['S6-03']['frames']
        cam = keys_cam([(0, 1.0, 0.4, 0.45), (n - 1, 1.06, 0.33, 0.42)])
        gw = glow_cached('s603w', a.shape, 470, 470, 330)
        def fn(f):
            w = smooth((f - 6) / 10)
            img = a * (1 - 0.42 * (1 - w) * gw)
            img = M.scrl(img, 'S6-03', f, 470, 500, 240, 220, colour=(150, 190, 255), amt=0.16 * w + 0.10 * math.exp(-((f - 14) / 6.0) ** 2), behaviour='breathe')
            return M.view(img, *cam(f))
        return fn
    J['S6-03'] = s6_03
    def s6_04():  # the phone in her hand, the WHOLE class 2 photo inside the screen; push onto the photo
        n = TL['S6-04']['frames']; img = phone_plate('S6-04-v2.png')
        cam = keys_cam([(0, 1.0) + S604_C0, (n - 1, 1.10) + S604_C1])
        return lambda f: M.view(img, *cam(f))
    J['S6-04'] = s6_04
    def s6_05():  # one shot with S6-04: the thumb leaves the edge (f30) and settles on his cheek (f49), drawn in-betweens
        n = TL['S6-05']['frames']; n4 = TL['S6-04']['frames']
        names = ['S6-04-v2.png'] + ['S6-05-ib2-%02d.png' % i for i in range(1, 7)] + ['S6-05-ib2-end-full.png']
        P = [phone_plate(x) for x in names]
        sched = [(0, 0), (30, 1), (33, 2), (36, 3), (39, 4), (42, 5), (45, 6), (49, 7)]
        z, cx, cy = M.cam_keys(n4 - 1, [(0, 1.0) + S604_C0, (n4 - 1, 1.10) + S604_C1], entry='linear', exit='linear')
        cam = keys_cam([(0, z, cx, cy), (n - 1, 1.19, 0.6, 0.42)])
        return lambda f: M.view(P[pick(sched, f)], *cam(f))
    J['S6-05'] = s6_05
    def s6_06():  # near-locked, stops 1.5 s before the cut (then the residual drift); phone light breathes on her face
        a = C('S6-06-fix.png'); n = TL['S6-06']['frames']
        cam = keys_cam([(0, 1.0, 0.4, 0.5), (n - 37, 1.04, 0.38, 0.48)], exit='ease')
        return lambda f: M.view(M.scrl(a.copy(), 'S6-06', f, 640, 930, 320, 280, colour=(140, 180, 255), amt=0.14), *cam(f))
    J['S6-06'] = s6_06
    def s6_07():  # pull 1.08 > 1.00 over the whole cut; exit linear into the film's one jolt (S7-01)
        a = C('S6-07.png'); n = TL['S6-07']['frames']
        cam = keys_cam([(0, 1.08, 0.36, 0.55), (n - 1, 1.0, 0.5, 0.5)])
        return lambda f: M.view(a, *cam(f))
    J['S6-07'] = s6_07

    # S7: the game's flicker is on everything until ELIMINATED, then steady for good
    shots = EV('gunfire'); HIT = EV('hit marker')[0]
    def flash_at(tabs):
        v = 0.0
        for s_ in shots:
            dt = tabs - s_
            if 0 <= dt < 0.16: v = max(v, 1 - dt / 0.16)
        return v
    def s7_01():  # CUT in on a flash; push starts at full speed; SCRL flicker on the room, flashes on gunfire; BLOOM 0.20
        a = C('S7-01.png'); n = TL['S7-01']['frames']; m, bb = screen_mask(a, 110, (880, 170, 1600, 560), warm=True)
        cam = keys_cam([(0, 1.0, 0.55, 0.45), (n - 1, 1.06, 0.66, 0.42)]); bw, bh = bb[2] - bb[0], bb[3] - bb[1]; t0 = TL['S7-01']['start']
        def fn(f):
            t = t0 + f / FPS
            img = paste_screen(a, m, bb, game(bw, bh, t, flash_at(t), hit=HIT <= t < HIT + 0.26))
            img = M.scrl(img, 'S7-01', f, 1200, 420, 620, 460, colour=(210, 230, 255), amt=0.10, behaviour='flicker', flashes='gunfire')
            return M.view(M.bloom(img, 0.20, thr=215), *cam(f))
        return fn
    J['S7-01'] = s7_01
    def s7_02():  # SCRL flicker on his face; a cool pool from the lower edge when his phone lights (the buzz)
        a = C('S7-02.png'); n = TL['S7-02']['frames']
        cam = keys_cam([(0, 1.0, 0.5, 0.42), (n - 1, 1.04, 0.55, 0.38)]); fb_ = (M.ev('S7-02', 'buzzes') or [n])[0]
        def fn(f):
            img = M.scrl(a.copy(), 'S7-02', f, 650, 380, 560, 420, colour=(150, 200, 255), amt=0.10, behaviour='flicker', flashes='gunfire')
            u = M.ease((f - fb_) / 6) if f >= fb_ else 0.0
            if u > 0: img = M.pool(img, 836, 960, 760, 300, (150, 190, 255), 0.08 * u)
            return M.view(img, *cam(f))
        return fn
    J['S7-02'] = s7_02
    def s7_03():  # bare forearm; our indigo voice-note card, play button under his fingertip; flicker over the dome and desk
        a, b = C('S7-03-v2.png'), C('S7-03-v2-tap-full.png'); n = TL['S7-03']['frames']; ts = TL['S7-03']['start']
        ma, bba = hull_screen_mask(a, a, (850, 200, 1200, 700)); mb, bbb = hull_screen_mask(a, b, (850, 200, 1200, 700))
        cam = keys_cam([(0, 1.0, 0.5, 0.5), (n - 1, 1.05, 0.55, 0.47)])
        TAP = EV('taps the voice note')[0]; ftap = round((TAP - ts) * FPS)
        def fn(f):
            t = ts + f / FPS; playing = t >= TAP + 0.11; prog = clamp((t - LN['L10a']['in']) / (LN['L10a']['out'] - LN['L10a']['in']))
            pw, ph = bba[2] - bba[0], bba[3] - bba[1]; scr = phone_voice(pw, ph, playing, prog, btn=((1055 - bba[0]) / pw, (470 - bba[1]) / ph))
            img = paste_screen(b, mb, bbb, scr) if ftap - 1 <= f < ftap + 9 else paste_screen(a, ma, bba, scr)
            img = M.scrl(img, 'S7-03', f, 1250, 40, 900, 520, colour=(160, 190, 255), amt=0.08, behaviour='flicker')
            return M.view(img, *cam(f))
        return fn
    J['S7-03'] = s7_03
    def s7_04():  # grin freezes on "Kya gift diya?", 0.6 s later hands rise, then shock; camera nearly stops; flicker hits his still face
        A_ = [C('S7-02.png'), C('S7-04-mid-full.png'), C('S7-04-shock-full.png')]; n = TL['S7-04']['frames']; ts = TL['S7-04']['start']
        f1 = round((LN['L10b']['in'] + 0.6 - ts) * FPS); sched = [(0, 0), (f1, 1), (f1 + 4, 2)]
        cam = keys_cam([(0, 1.05, 0.5, 0.39), (n - 1, 1.056, 0.5, 0.385)])
        return lambda f: M.view(M.scrl(A_[pick(sched, f)].copy(), 'S7-04', f, 650, 380, 560, 420, colour=(150, 200, 255), amt=0.10, behaviour='flicker', flashes='gunfire'), *cam(f))
    J['S7-04'] = s7_04
    def s7_05():  # headphones off; the game dies: hit flash, then on ELIMINATED the light goes steady, 60 %, red-grey over 12 f;
        # last 8 f saturation 1.0 > 0.6 (BLEACH out is the assembly's)
        A_ = {k: C(v) for k, v in (('a', 'S7-05.png'), ('b', 'S7-05-b.png'), ('c', 'S7-05-c.png'))}
        n = TL['S7-05']['frames']; ts = TL['S7-05']['start']
        Mk = {k: screen_mask(v, 200, (0, 0, 500, 800)) for k, v in A_.items()}
        cam = keys_cam([(0, 1.06, 0.53, 0.5), (n - 1, 1.06, 0.49, 0.5)], exit='ease')
        HS = round((EV('headphones slide off')[0] - ts) * FPS); ELIM = EV("'eliminated'")[0]; HIT5 = EV('hit, muffled')[0]
        fe = round((ELIM - ts) * FPS); fh = round((HIT5 - ts) * FPS)
        def fn(f):
            t = ts + f / FPS; k = 'a' if f < HS - 3 else ('b' if f < HS + 7 else 'c'); m, bb = Mk[k]
            el = clamp((t - ELIM) / 0.25); hit = HIT5 <= t < HIT5 + 0.28
            img = paste_screen(A_[k], m, bb, game(bb[2] - bb[0], bb[3] - bb[1], t, 0.5 if hit else 0, hit=hit, elim=el))
            u = M.ease((f - fe) / 12) if f >= fe else 0.0
            lv = M.scrl_level('S7-05', f, 'flicker', flashes=[fh]) if f < fe else 1.0
            col = tuple(int(M.lerp(c0, c1, u)) for c0, c1 in zip((150, 190, 255), (170, 120, 120)))
            img = M.pool(img, 120, 330, 900, 560, col, 0.10 * lv * (1 - 0.4 * u))
            if f >= n - 8: img = M.grade(img, sat=M.lerp(1.0, 0.6, M.ease((f - (n - 8)) / 7)))
            return M.view(img, *cam(f))
        return fn
    J['S7-05'] = s7_05
    # echoes: memory look (M.memory, bakes its own 0.40 vignette); hard cuts on the echo voices; S7-09 dead still
    s103b = 'A-hook-s1-s2/S1-03-b.png' if os.path.exists(os.path.join(FR, 'A-hook-s1-s2/S1-03-b.png')) else 'A-hook-s1-s2/S1-03.png'
    def s7_06():  # S1-03 settled frame (his head and phone in the foreground soft, as block A), push from the first echo word
        a = load(os.path.join(FR, s103b)); n = TL['S7-06']['frames']
        m = np.clip(ell(a.shape, 150, 760, 420, 520, 40) + ell(a.shape, 560, 820, 160, 200, 30), 0, 1)[..., None]
        a = a * (1 - m) + M.blur(a, 9) * m; a = M.memory(a, 1.0, key='S7-06')
        w0 = max(0, M.line_frames('S7-06', line_id='L11')[0][0])
        cam = keys_cam([(0, 1.04, 0.5, 0.5), (w0, 1.04, 0.5, 0.5), (n - 1, 1.08, 0.52, 0.47)], entry='ease', flow=False)
        return lambda f: M.view(a, *cam(f))
    J['S7-06'] = s7_06
    def s7_07():  # the posted box-held-out pose (no rangoli), lip flap on her echo (block B's S3-02 mouths), push from the word
        a0 = load(os.path.join(FR, 'B-s3-s5/S3-02-v2-norang.png')); n = TL['S7-07']['frames']; pats = mouths('S3-02')
        G = [M.memory(put_mouth(a0, pats, k), 1.0) for k in range(4)]
        w0 = max(0, M.line_frames('S7-07', line_id='L12')[0][0])
        cam = keys_cam([(0, 1.04, 0.5, 0.5), (w0, 1.04, 0.5, 0.5), (n - 1, 1.08, 0.5, 0.47)], flow=False)
        return lambda f: M.view(G[mouth_on('S7-07', f, 'L12')], *cam(f))
    J['S7-07'] = s7_07
    def s7_08():  # his own shout, same memory look, push 1.04 > 1.10 linear from the first frame (no mouths: B's S5-04 patch failed)
        a = M.memory(load(os.path.join(FR, 'B-s3-s5/S5-04-fix-n.png')), 1.0, key='S7-08'); n = TL['S7-08']['frames']
        cam = keys_cam([(0, 1.04, 0.5, 0.5), (n - 1, 1.10, 0.5, 0.46)])
        return lambda f: M.view(a, *cam(f))
    J['S7-08'] = s7_08
    def s7_09():  # the landed ladle, DEAD STILL (the second allowed still)
        a = M.memory(load(os.path.join(FR, 'A-hook-s1-s2/H4.png')), 1.0, key='S7-09')
        cam = keys_cam([(0, 1.01, 0.5, 0.5)], still=True)
        return lambda f: M.view(a, *cam(f))
    J['S7-09'] = s7_09
    def s7_10():  # back in the room: grey 0.6 > full colour over 14 f on his own picture; pan to the plate; light steady
        a = C('S7-10.png'); n = TL['S7-10']['frames']; m, bb = screen_mask(a, 200, (0, 0, 500, 800))
        img0 = paste_screen(a, m, bb, game(bb[2] - bb[0], bb[3] - bb[1], 175.6, elim=1.0, dim=0.8))
        img0 = M.pool(img0, 120, 330, 900, 560, (170, 120, 120), 0.06)
        cam = keys_cam([(6, 1.45, 0.62, 0.34), (n - 6, 1.45, 0.345, 0.655)])
        return lambda f: M.view(M.memory(img0, 0.6 * (1 - M.ease(f / 14))) if f < 14 else img0, *cam(f))
    J['S7-10'] = s7_10
    def s7_11():  # bare forearm; framed toward S5-13's last frame (dome nearest its place and size); lifted on the event,
        # then push onto the two kaju katli; a steady warm lamp POOL on the thali (the only warm light in his room)
        a, b = C('S7-11-v2.png'), C('S7-11-v2-lift-full.png'); n = TL['S7-11']['frames']; ts = TL['S7-11']['start']
        fl = round((EV('steel cover lifted')[0] - ts) * FPS)
        A2 = M.pool(a.copy(), 700, 560, 320, 300, (255, 200, 140), 0.08); B2 = M.pool(b.copy(), 700, 560, 320, 300, (255, 200, 140), 0.08)
        cam = keys_cam([(0, 1.08, 0.457, 0.543), (fl + 4, 1.08, 0.457, 0.543), (n - 1, 1.17, 0.49, 0.78)], flow=False)
        return lambda f: M.view(A2 if f < fl else B2, *cam(f))
    J['S7-11'] = s7_11
    def s7_12():  # frozen stare, a swallow (mouth/throat only); the monitor light now steady
        a = C('S7-12.png'); b = patch(a, C('S7-12-b.png'), (740, 420, 935, 800), 12); n = TL['S7-12']['frames']
        A2 = M.pool(a.copy(), 800, 300, 520, 480, (150, 200, 255), 0.06); B2 = M.pool(b.copy(), 800, 300, 520, 480, (150, 200, 255), 0.06)
        cam = keys_cam([(0, 1.0, 0.5, 0.4), (n - 1, 1.04, 0.5, 0.38)])
        return lambda f: M.view(B2 if 36 <= f < 48 else A2, *cam(f))
    J['S7-12'] = s7_12
    def s7_13():  # pull 1.07 > 1.00, hands onto his head at f40 (hard); exit eased for the XD into S8-01
        a, b = C('S7-13.png'), C('S7-13-b.png'); n = TL['S7-13']['frames']
        cam = keys_cam([(0, 1.07, 0.5, 0.42), (n - 1, 1.0, 0.5, 0.5)], exit='ease')
        return lambda f: M.view(a if f < 40 else b, *cam(f))
    J['S7-13'] = s7_13

    # S8
    def s8_01():  # clock: our hands at 11:05, the second hand steps 6 degrees in 2 f on each tick and holds; lamp breath on the wall
        a = C('S8-01.png'); n = TL['S8-01']['frames']; ts = TL['S8-01']['start']; cx, cy, r = 816, 447, 372
        cam = keys_cam([(0, 1.0, 0.5, 0.5), (n - 1, 1.06, cx / 1672, cy / 941)], entry='ease')
        ticks = EV('clock tick (S8-01)')
        def hand(d, ang, ln, wd, col, tail=0.12):
            ex, ey = cx + math.sin(ang) * ln, cy - math.cos(ang) * ln; tx, ty = cx - math.sin(ang) * ln * tail, cy + math.cos(ang) * ln * tail
            d.line([(tx, ty), (ex, ey)], fill=col, width=wd)
        def fn(f):
            t = ts + f / FPS; step = sum(clamp((t - k) * FPS / 2) for k in ticks)
            img = M.pool(a.copy(), 150, 470, 620, 560, (255, 190, 120), 0.07 * M.lamp_breath(t))
            im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
            hr = (11 + 5 / 60) / 12 * 2 * math.pi; mn = 5 / 60 * 2 * math.pi; sc = (20 + step) / 60 * 2 * math.pi
            for (ang, ln, wd) in ((hr, r * 0.5, 16), (mn, r * 0.78, 10)):
                ex, ey = cx + math.sin(ang) * ln + 8, cy - math.cos(ang) * ln + 10; d.line([(cx + 8, cy + 10), (ex, ey)], fill=(0, 0, 0, 70), width=wd)
            sh = sh.filter(ImageFilter.GaussianBlur(6)); im = Image.alpha_composite(im.convert('RGBA'), sh).convert('RGB'); d = ImageDraw.Draw(im)
            hand(d, hr, r * 0.5, 16, (40, 32, 28)); hand(d, mn, r * 0.78, 10, (40, 32, 28)); hand(d, sc, r * 0.86, 4, (170, 40, 30), 0.2)
            d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(40, 32, 28)); d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(170, 40, 30))
            return M.view(np.asarray(im).astype(np.float32), *cam(f))
        return fn
    J['S8-01'] = s8_01
    def s8_02():  # push toward her door; the lamp breathes (film clock); her door's warmth steady
        a = C('S8-02.png'); n = TL['S8-02']['frames']; ts = TL['S8-02']['start']
        cam = keys_cam([(0, 1.0, 0.5, 0.5), (n - 1, 1.08, 0.49, 0.44)])
        return lambda f: M.view(M.pool(a.copy(), 255, 330, 200, 200, (255, 180, 100), 0.10 * M.lamp_breath(ts + f / FPS)), *cam(f))
    J['S8-02'] = s8_02
    def s8_03():  # eyes on her door; the warm touch on his door-side cheek grows 0.04 > 0.09, complete as the narrator's line ends
        a = C('S8-03-v3.png'); b = patch(a, C('S8-03-v3-blink.png'), (1085, 215, 1360, 330), 8); n = TL['S8-03']['frames']
        cam = keys_cam([(0, 1.0, 0.55, 0.45), (n - 1, 1.09, 0.68, 0.34)])
        lf = M.line_frames('S8-03', line_id='L14'); fend = lf[0][1] if lf else 40
        def fn(f):
            img = (b if (30 <= f < 33 or 84 <= f < 87) else a).copy()
            amt = M.lerp(0.04, 0.09, M.ease(f / max(1, fend))) if f < fend else 0.09
            return M.view(M.pool(img, 1185, 300, 130, 150, (255, 185, 110), amt), *cam(f))
        return fn
    J['S8-03'] = s8_03
    def s8_04():  # the S1-01 frame at night: starts on S1-01's last crop (MATCH), very slow pull; lamp breath; fade = assembly
        a = C('S8-04-norangoli.png'); n = TL['S8-04']['frames']; ts = TL['S8-04']['start']
        cam = keys_cam([(0, 1.05, 0.5295, 0.5297), (n - 1, 1.01, 0.5, 0.5)], exit='ease')
        return lambda f: M.view(M.pool(a.copy(), 690, 404, 230, 230, (255, 185, 110), 0.07 * M.lamp_breath(ts + f / FPS)), *cam(f))
    J['S8-04'] = s8_04
    return J

if __name__ == '__main__':
    J = cuts(); want = sys.argv[1:] or list(J)
    for cid in want:
        render(cid, J[cid]())
