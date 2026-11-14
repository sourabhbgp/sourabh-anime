#!/usr/bin/env python3
"""Block B (S3, S4, S5) cut renderer. Run with .venv-parler/bin/python render_b.py [CUT ...].
Same model as lib/engine.py (one fixed plate, drawn states swapped on frames, kit overlays, one camera, every frame a
pure function of the frame number) but drawn in Python (PIL + numpy) and piped to ffmpeg, because the HyperFrames CLI
and the engine's s1-06 kit folder are not present in this project. Camera = float crop box resampled once with lanczos
from the 1672x941 drawing straight to 1920x1080 (no double resample, so a push never goes soft)."""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
import motion as M  # shared motion module (video/lib/motion.py); kits below stay until each cut's motion pass

HERE = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FB = os.path.join(FILM, 'frames', 'B-s3-s5')
FA = os.path.join(FILM, 'frames', 'A-hook-s1-s2')
CUTS = os.path.join(FILM, 'video', 'cuts')
REPO = os.path.abspath(os.path.join(FILM, '..', '..'))
FPS, W, H, SAFE = 24, 1920, 1080, 1.012
PW, PH = 1672, 941
TL = {c['id']: c for c in json.load(open(os.path.join(FILM, 'audio', 'timeline.json')))['cuts']}
LINES = json.load(open(os.path.join(FILM, 'audio', 'timeline.json')))['lines']

def clamp(u): return max(0.0, min(1.0, u))
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
_cache = {}
def load(path):
    if path not in _cache:
        im = Image.open(path).convert('RGB')
        if im.size != (PW, PH): im = im.resize((PW, PH), Image.LANCZOS)
        _cache[path] = np.asarray(im, np.float32)
    return _cache[path]
def fb(n): return load(os.path.join(FB, n + '.png'))
def fa(n): return load(os.path.join(FA, n + '.png'))

def cam_move(f, n, z0, z1, c0, c1, f0=0, f1=None):
    """log-space smoothstep zoom, smoothstep centre. returns (z, cx, cy)."""
    f1 = n - 1 if f1 is None else f1
    u = smooth((f - f0) / max(1, f1 - f0))
    z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * u)
    return z, c0[0] + (c1[0] - c0[0]) * u, c0[1] + (c1[1] - c0[1]) * u

def shoot(img, z, cx, cy):
    s = max(W / PW, H / PH) * z * SAFE
    vw, vh = W / s, H / s
    x0 = min(max(cx * PW - vw / 2, 0), PW - vw); y0 = min(max(cy * PH - vh / 2, 0), PH - vh)
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return pil.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + vw, y0 + vh))

def feather_box(x0, y0, x1, y1, k=40):
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).rectangle([x0, y0, x1, y1], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(k)), np.float32)[..., None] / 255.0
def feather_ellipse(cx, cy, rx, ry, k=30):
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(k)), np.float32)[..., None] / 255.0

# ---- kit
def steam(img, f, x, y, w=120, h=260, op=0.5, seed=0):
    """soft rising wisps over the pot (x, y = foot centre, plate px). Added light, no warp of the drawing."""
    x0, y0 = int(x - w), int(y - h)
    lay = Image.new('L', (2 * w, h), 0); d = ImageDraw.Draw(lay)
    t = f / FPS
    for k in range(5):
        T = 2.6 + 0.4 * k; v = ((t + k * 0.57 + seed) / T) % 1.0
        py = h * (1 - v) - 10; px = w + math.sin(2 * math.pi * (v * 1.2 + k * 0.31 + seed)) * w * 0.25 + (k - 2) * w * 0.08
        r = 10 + 28 * v; a = int(255 * op * math.sin(math.pi * v) ** 1.5)
        d.ellipse([px - r * 0.7, py - r, px + r * 0.7, py + r], fill=a)
    lay = np.asarray(lay.filter(ImageFilter.GaussianBlur(14)), np.float32)[..., None] / 255.0
    ys, xs = slice(max(y0, 0), min(y0 + h, PH)), slice(max(x0, 0), min(x0 + 2 * w, PW))
    L = lay[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
    img[ys, xs] = img[ys, xs] * (1 - L) + 245 * L
    return img

def dust(img, f, box, n=14, op=0.5):
    x0, y0, x1, y1 = box; t = f / FPS
    lay = Image.new('L', (PW, PH), 0); d = ImageDraw.Draw(lay)
    for i in range(n):
        Ti = 5 + (i * 1.37) % 3; tau = t + i * 1.9 + 0.7; cyc = math.floor(tau / Ti); v = tau / Ti - cyc
        hx = (math.sin(i * 127.1 + cyc * 311.7) * 43758.5453) % 1; hy = (math.sin(i * 269.5 + cyc * 183.3) * 43758.5453) % 1
        px = x0 + hx * (x1 - x0) + (v - 0.5) * Ti * 7; py = y0 + hy * (y1 - y0) - (v - 0.5) * Ti * 5
        a = int(255 * op * math.sin(math.pi * v) ** 2); d.ellipse([px - 2.5, py - 2.5, px + 2.5, py + 2.5], fill=a)
    L = np.asarray(lay.filter(ImageFilter.GaussianBlur(1.3)), np.float32)[..., None] / 255.0
    return img * (1 - L) + np.array([255, 244, 225], np.float32) * L

def font(sz, bold=False):
    for p in (['/System/Library/Fonts/Supplemental/Arial Bold.ttf'] if bold else []) + ['/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc']:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def game_screen(w, h, f, beep=None):
    """our battle game: dusk field, the last circle, HUD 'SQUAD: 1 LEFT'. No real logos."""
    im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        u = y / h
        c = (int(40 + 60 * u), int(50 + 80 * u), int(110 - 40 * u)) if u < 0.55 else (int(60 + 30 * u), int(90 + 20 * u), int(50 + 10 * u))
        d.line([(0, y), (w, y)], fill=c)
    t = f / FPS
    for i in range(7):  # far trees/rocks
        bx = (i * 0.17 * w + 13 * i) % w; d.polygon([(bx, h * 0.56), (bx + w * 0.03, h * 0.40), (bx + w * 0.06, h * 0.56)], fill=(30, 55, 45))
    cx, cy = w * (0.52 + 0.01 * math.sin(t * 0.7)), h * 0.62
    r = w * 0.20
    d.ellipse([cx - r, cy - r * 0.35, cx + r, cy + r * 0.35], outline=(120, 200, 255), width=max(2, w // 200))
    d.line([(w / 2 - 10, h / 2), (w / 2 + 10, h / 2)], fill=(255, 255, 255), width=2)
    d.line([(w / 2, h / 2 - 10), (w / 2, h / 2 + 10)], fill=(255, 255, 255), width=2)
    if int(t * 6) % 5 == 0: d.ellipse([w * 0.7, h * 0.48, w * 0.715, h * 0.5], fill=(255, 220, 120))  # far muzzle flash
    fs = max(12, h // 11)
    d.rectangle([w * 0.03, h * 0.05, w * 0.36, h * 0.05 + fs * 1.5], fill=(10, 14, 24))
    d.text((w * 0.05, h * 0.05 + fs * 0.22), 'SQUAD: 1 LEFT', fill=(255, 90, 80), font=font(fs, True))
    d.rectangle([w * 0.03, h * 0.88, w * 0.30, h * 0.92], fill=(20, 20, 20)); d.rectangle([w * 0.03, h * 0.88, w * 0.12, h * 0.92], fill=(230, 60, 60))
    d.ellipse([w * 0.82, h * 0.05, w * 0.97, h * 0.05 + w * 0.15], outline=(220, 220, 220), width=2)
    a = np.asarray(im, np.float32)
    if beep is not None and 0 <= f - beep < 8: a = a * (1 + 0.35 * (1 - (f - beep) / 8))
    return a

def put_screen(img, scr, x0, y0, op=1.0):
    h, w = scr.shape[:2]; img[y0:y0 + h, x0:x0 + w] = img[y0:y0 + h, x0:x0 + w] * (1 - op) + scr * op; return img

# ---- lip flap
_flap = None
def flap_states():
    global _flap
    if _flap is None:
        p = os.path.join(HERE, 'voice-states-24.json'); wav = os.path.join(FILM, 'audio', 'stems', 'voice.wav')
        if not os.path.exists(p) or os.path.getmtime(wav) > os.path.getmtime(p):  # rebuild whenever voice.wav changes
            out = subprocess.run([sys.executable, os.path.join(REPO, 'scripts', 'lipflap.py'), os.path.join(FILM, 'audio', 'stems', 'voice.wav'), '24'], capture_output=True, check=True).stdout
            open(p, 'wb').write(out)
        _flap = json.load(open(p))['states']
    return _flap
def mouth_state(cid, f, who):
    g = TL[cid]['start_frame'] + f; t = g / FPS
    on = any(l['who'] == who and l['in'] - 1 / FPS <= t <= l['out'] for l in LINES)
    st = flap_states()
    return st[g] if on and g < len(st) else 0

# ---- encode
def encode(cid, n, frame_fn):
    d = os.path.join(CUTS, cid); os.makedirs(d, exist_ok=True)
    out = os.path.join(d, 'out.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-an', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in range(n):
        im = frame_fn(f)
        assert im.size == (W, H)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    print('rendered', cid, n, 'frames ->', out, flush=True)

CUTS_FN = {}
def cut(cid):
    def deco(fn): CUTS_FN[cid] = fn; return fn
    return deco
