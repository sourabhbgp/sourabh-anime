#!/usr/bin/env python3
"""Block A (hook, S1, S2) builder, v2 for rough-v2 (BRIEF-rebuild-v2.md). 26 cuts on audio/timeline.json v5.
Usage (.venv-parler/bin/python): build_A.py <CUT> [...] | all
Each frame is a pure function of the frame number: drawn states on one registered plate (only the changed region of
a -b/-c state is used, or a hard whole-frame swap where the whole figure changes; two face drawings never dissolve),
kit overlays and motion.py lights applied in plate pixels, then ONE camera (motion.cam_keys + motion.view: eased,
residual drift, linear entry/exit on hard cuts) resampled once with lanczos to 1920x1080.
Lip flap: mouth patches in <cut>/mouths/ (mouths_A.py), states from voice-states-v5.json (scripts/lipflap.py on
audio/stems/voice.wav, film clock), gated by the speaker's line in/out from timeline.json.
The hook (H1 to H7) is locked: only its drawings, lip flap and the approved camera; no new motion-design overlays.
Output: video/cuts/<CUT>/out.mp4, 24 fps, H.264 crf 14, no audio."""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
import motion as M  # shared motion module (video/lib/motion.py)

HERE = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FR = os.path.join(FILM, 'frames', 'A-hook-s1-s2')
CUTS = os.path.join(FILM, 'video', 'cuts')
TL = json.load(open(os.path.join(FILM, 'audio', 'timeline.json')))
FRAMES = {c['id']: c['frames'] for c in TL['cuts']}
START = {c['id']: c['start_frame'] for c in TL['cuts']}
LINES = TL['lines']
W, H, PW, PH, FPS = 1920, 1080, 1672, 941, 24
STATES = json.load(open(os.path.join(HERE, 'voice-states-v5.json')))['states']

def clamp(u): return max(0.0, min(1.0, u))
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)

_cache = {}
def load(name):
    if name not in _cache:
        im = Image.open(os.path.join(FR, name + '.png')).convert('RGB')
        if im.size != (PW, PH): im = im.resize((PW, PH), Image.LANCZOS)
        _cache[name] = np.asarray(im).astype(np.float32)
    return _cache[name]

_mk = {}
def ellipse_mask(cx, cy, rx, ry, feather=12):
    k = ('e', cx, cy, rx, ry, feather)
    if k not in _mk:
        m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
        _mk[k] = np.asarray(m.filter(ImageFilter.GaussianBlur(feather))).astype(np.float32)[..., None] / 255
    return _mk[k]

def poly_mask(pts, feather=14):
    k = ('p', tuple(pts), feather)
    if k not in _mk:
        m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
        _mk[k] = np.asarray(m.filter(ImageFilter.GaussianBlur(feather))).astype(np.float32)[..., None] / 255
    return _mk[k]

def rect_mask(x0, y0, x1, y1, feather=14): return poly_mask([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], feather)

def mix(a, b, t, mask=None):
    if mask is None: return a * (1 - t) + b * t
    m = mask * t; return a * (1 - m) + b * m

_pastes = {}
def pasted(base, other, mask_key, mask, shift=(0, 0)):
    """base plate with the changed region of `other` (a registered redraw) pasted through `mask`, HARD. Cached.
    shift (dx, dy): whole-patch translation that brings a redraw's face into register (measured by phase correlation
    on the face; never a warp)."""
    k = (base, other, mask_key)
    if k not in _pastes:
        o = load(other)
        if shift != (0, 0): o = np.roll(o, (shift[1], shift[0]), axis=(0, 1))
        _pastes[k] = mix(load(base), o, 1.0, mask)
    return _pastes[k]

def shoot(img, f, keys, entry='ease', exit='ease', **kw):
    return M.view(img, *M.cam_keys(f, keys, entry=entry, exit=exit, **kw))

# ---------- lip flap
_mo = {}
def mouth_patch(cid, k):
    d = os.path.join(CUTS, cid, 'mouths')
    if (d, k) not in _mo: _mo[(d, k)] = np.asarray(Image.open(os.path.join(d, 'm%d.png' % k)).convert('RGBA')).astype(np.float32)
    return _mo[(d, k)]

def speaking(cid, f, who):
    """Voice state at cut frame f if a line by `who` is audible there, else 0 (mouth closed)."""
    g = START[cid] + f; t = g / FPS
    if not any(l['who'] == who and l['in'] - 1 / FPS <= t <= l['out'] for l in LINES): return 0
    return STATES[g] if 0 <= g < len(STATES) else 0

def with_mouth(img, cid, state, mapping=None):
    k = (mapping or {0: 0, 1: 1, 2: 2, 3: 3}).get(state)
    if k is None: return img
    p = mouth_patch(cid, k); a = p[..., 3:4] / 255
    return img * (1 - a) + p[..., :3] * a

# ---------- kit (as v1: steam, dust)
def soft_blob(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]; return np.exp(-(x * x + y * y) / (2 * (r / 2.2) ** 2)).astype(np.float32)

def add_blob(img, x, y, r, color, a):
    b = soft_blob(int(r)); R = int(r)
    x0, y0 = int(x) - R, int(y) - R; x1, y1 = x0 + 2 * R + 1, y0 + 2 * R + 1
    bx0, by0 = max(0, -x0), max(0, -y0); x0c, y0c = max(0, x0), max(0, y0); x1c, y1c = min(PW, x1), min(PH, y1)
    if x1c <= x0c or y1c <= y0c: return
    bb = b[by0:by0 + (y1c - y0c), bx0:bx0 + (x1c - x0c)][..., None] * a
    reg = img[y0c:y1c, x0c:x1c]
    img[y0c:y1c, x0c:x1c] = reg * (1 - bb) + np.array(color, np.float32) * bb

def steam(img, f, x, y, w, h, n=7, op=0.22, seed=0):
    for i in range(n):
        T = 2.6 + (i * 0.37) % 1.1; v = ((f / FPS) / T + i / n + seed * 0.13) % 1.0
        px = x + (((i * 37) % 11) / 11 - 0.5) * w * 0.6 + math.sin(v * 5 + i) * w * 0.18
        add_blob(img, px, y - v * h, w * (0.10 + 0.16 * v), (255, 250, 244), op * math.sin(math.pi * v) ** 1.5)

def dust(img, f, box, n=12, op=0.45, size=4):
    x0, y0, x1, y1 = box
    for i in range(n):
        T = 5 + (i * 1.37) % 3; tau = f / FPS + i * 1.9; cyc = math.floor(tau / T); v = tau / T - cyc
        hx = (math.sin(i * 127.1 + cyc * 311.7) * 43758.5453) % 1; hy = (math.sin(i * 269.5 + cyc * 183.3) * 43758.5453) % 1
        px = x0 + hx * (x1 - x0) + (v - 0.5) * T * 6; py = y0 + hy * (y1 - y0) - (v - 0.5) * T * 4 + 6 * math.sin(2 * math.pi * v + i)
        add_blob(img, px, py, size, (255, 244, 220), op * math.sin(math.pi * v) ** 2)

# ---------- spoon sprite (a whole separate layer: moves and turns as one piece)
_sp = {}
def spoon(kind):
    if kind in _sp: return _sp[kind]
    sheet = Image.open(os.path.join(FR, 'SPOON.png')).convert('RGB')
    box = {'v': (100, 30, 265, 615), 'd': (330, 60, 650, 585), 'h': (635, 265, 1235, 390)}[kind]
    im = sheet.crop(box); a = np.asarray(im).astype(np.float32); d = np.abs(a - a[2, 2]).max(axis=2)
    h, w = d.shape; inv = Image.new('L', (w, h)); inv.putdata(list(np.where(d > 16, 0, 255).astype(np.uint8).ravel()))
    for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)): ImageDraw.floodfill(inv, p, 128)
    al = Image.fromarray(((np.asarray(inv) != 128) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
    rgba = im.convert('RGBA'); rgba.putalpha(al); _sp[kind] = rgba; return rgba

def paste_sprite(img, spr, x, y, scale, rot=0.0):
    s = spr.resize((max(1, int(spr.width * scale)), max(1, int(spr.height * scale))), Image.LANCZOS)
    if rot: s = s.rotate(rot, Image.BICUBIC, expand=True)
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
    base.alpha_composite(s, (int(x - s.width / 2), int(y - s.height / 2)))
    return np.asarray(base.convert('RGB')).astype(np.float32)

LAND = (810, 650, 0.82, 5.0)  # the drawn ladle in H4: centre x, y, sprite scale, angle (handle rising to the right)

# ---------- render
def render(cid, fn):
    n = FRAMES[cid]; out = os.path.join(CUTS, cid); os.makedirs(out, exist_ok=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', str(FPS), os.path.join(out, 'out.mp4')],
                         stdin=subprocess.PIPE)
    for f in range(n): p.stdin.write(np.asarray(fn(f, n).convert('RGB')).tobytes())
    p.stdin.close(); p.wait()
    print('built', cid, n, 'frames', flush=True)

def camera(img, z, cx, cy): return M.view(img, z, cx, cy)  # kept for handles.py and the tests

# =================================================================== HOOK (locked: drawings, lip flap, camera)
SHOUT_F = round(2.512 * FPS)  # hook_events 'his shout' (film clock) = H1 f60
def h1_plate(dropped):
    """H2 is a FEATURE edit of H1: only its eyes, brows and mouth are pasted (H1's milk patch stays)."""
    return pasted('H1', 'H2', 'face', ellipse_mask(882, 222, 78, 72, 8)).copy() if dropped else load('H1').copy()

K_H1 = [(0, 1.00, 0.5, 0.5), (65, 1.04, 0.54, 0.40)]
K_H2 = [(0, 1.04, 0.54, 0.40), (35, 1.10, 0.53, 0.30)]
def H1(f, n):
    dropped = f >= SHOUT_F; img = h1_plate(dropped)
    if not dropped and f >= 0: img = with_mouth(img, 'H1', STATES[START['H1'] + f])  # her call: the hook voice before his shout
    steam(img, f, 1250, 500, 120, 260, op=0.18)
    return shoot(img, f, K_H1, exit='linear')  # eases in, still moving at the cut

def H2(f, n):
    img = h1_plate(True); steam(img, f + 66, 1250, 500, 120, 260, op=0.18)
    return shoot(img, f, K_H2, entry='linear')  # a faster push into her face as it drops, easing out

def H3a(f, n):
    img = load('H3a').copy(); steam(img, f, 660, 460, 260, 420, n=9, op=0.2)
    return shoot(img, f, [(0, 1.00, .5, .5), (46, 1.02, .5, .47)])

def H3b(f, n):
    img = load('H3b').copy(); steam(img, f + 47, 560, 560, 300, 460, n=9, op=0.2)
    u = clamp(f / (n - 1)); fall = u ** 1.6
    img = paste_sprite(img, spoon('d'), 870 + 120 * fall, 300 + 820 * fall, 0.85, -12 - 40 * fall)
    return M.view(img, 1.0, 0.5, 0.5)

def H3c(f, n):
    img = load('H3c').copy(); u = clamp(f / (n - 1)); x, y, s, a = LAND
    img = paste_sprite(img, spoon('h'), 760 + (x - 760) * smooth(u), -120 + (y + 120) * (u ** 1.3), s, a + 50 * (1 - u) ** 1.2)
    return M.view(img, 1.0 + 0.01 * smooth(u), 0.5, 0.5 + 0.004 * smooth(u))

def H4(f, n):
    t = f / FPS; x, y, s, a = LAND
    def bounce(t0, hgt, dur):
        v = (t - t0) / dur; return hgt * 4 * v * (1 - v) if 0 <= v <= 1 else 0
    lift = bounce(0.0, 26, 0.36) + bounce(0.42, 12, 0.28) + bounce(0.80, 4, 0.16)
    img = paste_sprite(load('H3c').copy(), spoon('h'), x, y - lift, s, a)
    img = mix(img, load('H4'), smooth(clamp((f - 18) / 7)))  # into the drawn landed ladle and milk drops (a prop, not a face)
    return M.view(img, 1.0, 0.5, 0.5)

def H5(f, n):
    img = load('H5').copy(); steam(img, f, 640, 470, 60, 120, n=5, op=0.15)
    return shoot(img, f, [(0, 1.04, .48, .52), (34, 1.00, .5, .5)])

def H6(f, n):
    """Rewind: H5 back to H1, the spoon flying back up, light warmer then brighter, our rewind mark, white wash."""
    seq = [('H5', 6), ('H4', 5), ('H3c', 5), ('H3b', 5), ('H3a', 5), ('H2', 5), ('H1', 99)]
    acc = 0
    for name, k in seq:
        if f < acc + k: break
        acc += k
    lf = f - acc; x, y, s, a = LAND
    img = h1_plate(True) if name == 'H2' else load(name).copy()
    if name == 'H3c': u = lf / 4; img = paste_sprite(img, spoon('h'), x - 60 * u, y - 800 * u ** 0.8, s, a + 50 * u)
    if name == 'H3b': u = lf / 4; img = paste_sprite(img, spoon('d'), 990 - 120 * u, 1100 - 800 * u, 0.85, -50 + 38 * u)
    if name == 'H4': img = paste_sprite(load('H3c').copy(), spoon('h'), x, y - 30 * (lf / 4), s, a)
    u = f / (n - 1)
    img = img * np.array([1.0 + 0.10 * u, 1.0 + 0.03 * u, 1.0 - 0.06 * u], np.float32) + 40 * u
    wash = clamp((f - (n - 10)) / 10); img = img * (1 - wash) + 255 * wash
    im = M.view(img, 1.0, 0.5, 0.5)
    if f < n - 4:
        d = ImageDraw.Draw(im)
        for k in range(2):
            x0 = 96 + k * 46; d.polygon([(x0 + 44, 70), (x0 + 44, 130), (x0, 100)], fill=(255, 255, 255))
        yb = int((f * 97) % H); d.rectangle([0, yb, W, yb + 6], fill=(255, 255, 255))
    return im

# H7 + S1-01: ONE unbroken pull and pan, from the calendar heart to the boy on the sofa
CAL, SOFA = (274 / PW, 300 / PH), (0.54, 0.56)
def h7s1(fg):
    return M.cam_keys(fg, [(0, 2.4, CAL[0], CAL[1]), (FRAMES['H7'] + FRAMES['S1-01'] - 1, 1.05, SOFA[0], SOFA[1])], exit='linear')
SHAFT_S1 = (400, 250, 700, 750)  # the window's sun shaft in the hall master
def H7(f, n):
    img = load('S1-01').copy(); dust(img, f, SHAFT_S1)
    return M.view(img, *h7s1(f))

# =================================================================== S1 morning, the hall
def S1_01(f, n):
    img = load('S1-01').copy(); dust(img, f + FRAMES['H7'], SHAFT_S1)
    return M.view(img, *h7s1(f + FRAMES['H7']))

def S1_02(f, n):
    """Her door opens on the latch sound: only the door and her come from S1-02-b (his head and bare feet stay)."""
    fo = M.ev('S1-02', 'latch')[0]  # f41
    mask = np.clip(rect_mask(1150, 0, 1510, 690, 12) - ellipse_mask(1110, 480, 120, 110, 10), 0, 1)
    img = mix(load('S1-02'), load('S1-02-b'), smooth(clamp((f - fo) / 8)), mask)
    M.scrl(img, 'S1-02', f, 1060, 390, 110, 90, (150, 185, 255), 0.12, 'breathe')  # the phone on his face
    dust(img, f, (100, 60, 700, 500), n=10)
    b = 0.10 + 0.08 * math.sin(math.pi * clamp((f - fo) / 16)) + 0.02 * clamp((f - fo) / 16)  # her silk catching the sun
    img = M.bloom(img, b)
    return shoot(img, f, [(0, 1.06, .47, .5), (n - 1, 1.06, .51, .5)], entry='linear', exit='linear')

FG = {}
def s103_plate(name):
    """S1-03: his near head and phone held soft (lower left) so they read as foreground; BLOOM 0.14 on the silk."""
    if name not in FG:
        a = load(name); b = M.blur(a, 6)
        m = np.clip(ellipse_mask(390, 720, 300, 300, 40) + ellipse_mask(100, 440, 120, 160, 30), 0, 1)
        FG[name] = M.bloom(a * (1 - m) + b * m, 0.14)
    return FG[name]

def S1_03(f, n):
    if f < 68:  # hard cut on the settle (her last word ends at f72): two face drawings never dissolve
        img = with_mouth(s103_plate('S1-03').copy(), 'S1-03', speaking('S1-03', f, 'MUMMY'))
    else: img = s103_plate('S1-03-b').copy()
    dust(img, f, (300, 60, 900, 500), n=10)
    return shoot(img, f, [(0, 1.00, .5, .5), (n - 1, 1.06, .60, .42)], entry='linear', exit='linear')

def S1_04(f, n):
    # closed and half from the sheet (fits err 8 and 18); open and wide = his drawn mouth (the sheet's open cells
    # did not register: a smeared patch with a light halo)
    img = with_mouth(load('S1-04').copy(), 'S1-04', speaking('S1-04', f, 'BETA'), {0: 0, 1: 1, 2: None, 3: None})
    M.scrl(img, 'S1-04', f, 836, 470, 230, 190, (150, 180, 255), 0.12, 'breathe')  # SCRL breathe (replaces the glow kit)
    return shoot(img, f, [(0, 1.08, .5, .44), (n - 1, 1.08, .5, .52)], entry='linear', exit='linear')

def S1_05(f, n):
    img = load('S1-05') if f < 40 else pasted('S1-05', 'S1-05-b', 'face', ellipse_mask(914, 262, 175, 205, 10))
    return shoot(img.copy(), f, [(0, 1.00, .5, .5), (n - 1, 1.02, .55, .40)], entry='linear', exit='linear')

SHAFT_S106 = (150, 100, 700, 600)
def S1_06(f, n):
    """The purse lifted (sound f7), the bangle on the strap (f11): HARD swap of her figure to S1-06-b (purse on her
    arm, turned to him), then 'Beta,' with the profile mouths."""
    fs = M.ev('S1-06', 'bangle')[0]
    if f < fs: img = load('S1-06').copy()
    else: img = with_mouth(pasted('S1-06', 'S1-06-b', 'fig', rect_mask(960, 0, 1672, 941, 12)).copy(), 'S1-06', speaking('S1-06', f, 'MUMMY'))
    dust(img, f, SHAFT_S106, n=10)
    return shoot(img, f, [(0, 1.06, .53, .5), (n - 1, 1.06, .49, .5)], entry='linear', exit='linear')

def S1_07(f, n):
    img = load('S1-07').copy()
    M.scrl(img, 'S1-07', f, 760, 275, 150, 110, (140, 150, 255), 0.22, 'flicker', flashes='game hit')  # the game light, hits flash
    return shoot(img, f, [(0, 1.00, .5, .5), (n - 1, 1.05, .30, .70)], entry='linear', exit='linear')

def S1_08(f, n):
    """She stops; a small breath (sound f34); she decides: eyes, brows and mouth of S1-08-b pasted hard at f36.
    The faint drift bends toward screen left in the last second, handing the move to S2-01."""
    # S1-08-b's features are drawn 12 px lower than S1-08's head: shift them into register (else a double bindi)
    img = load('S1-08') if f < 36 else pasted('S1-08', 'S1-08-b', 'feat', ellipse_mask(1030, 250, 135, 145, 10), shift=(1, -12))
    return shoot(img.copy(), f, [(0, 1.00, .60, .40), (30, 1.015, .60, .42), (n - 1, 1.03, .56, .43)], entry='linear')

# =================================================================== S2 the door, the way to the temple and back
def S2_01(f, n):
    """Her figure from S2-01 on the S1-01 plate (the hall never jumps); pan left from him to her at the door."""
    img = pasted('S1-01', 'S2-01', 'fig', rect_mask(205, 185, 445, 905, 12)).copy(); dust(img, f, SHAFT_S1)
    return shoot(img, f, [(0, 1.35, .62, .5), (n - 1, 1.35, .20, .48)], exit='linear')

def S2_02(f, n):
    img = load('S2-02') if f < 30 else pasted('S2-02', 'S2-02-b', 'feat', ellipse_mask(470, 185, 150, 140, 10))
    return shoot(img.copy(), f, [(0, 1.00, .40, .45), (n - 1, 1.02, .35, .42)], entry='linear', exit='linear')

S204_DOOR = [(120, 80), (300, 80), (300, 690), (470, 690), (470, 900), (120, 900)]  # the door and her shadow
def S2_04(f, n):
    """The front door ajar with her shadow (S2-04, door region only) closes onto S1-01, shut on the click (f12)."""
    fc = M.ev('S2-04', 'closes')[0]
    ajar = pasted('S1-01', 'S2-04', 'door', poly_mask(S204_DOOR, 14))
    img = mix(ajar, load('S1-01'), smooth(clamp((f - (fc - 8)) / 8))); dust(img, f, SHAFT_S1)
    return shoot(img, f, [(0, 1.08, .4, .5), (n - 1, 1.00, .5, .5)], entry='linear', exit='linear')

def S2_06(f, n):
    """Out into the late-morning sun: ADAPT out (+0.45 stop, bloom 0.30, settles in 14 f); slow push."""
    img = M.adapt_out(load('S2-06'), f, 0, key='S2-06')
    return shoot(img, f, [(0, 1.00, .52, .5), (n - 1, 1.04, .55, .5)], entry='linear', exit='linear')

_auto = {}
AUTO_F = 30  # centre of the pass: the foley pass is loudest at about 44.0 s on the film clock
def S2_07(f, n):
    """The auto that does not stop: our sprite (S2-AUTO, keyed, blurred 90 px along x) crosses right to left in 11 f
    centred on the pass; her arm-lowering state is swapped HARD while it covers her (HIDE); a warm dust band rises
    after it (HAZE). Camera near still."""
    if 'spr' not in _auto: _auto['spr'] = M.streak_sprite(os.path.join(FR, 'S2-AUTO.png'), 90, 1.0)
    img = load('S2-07' if f < AUTO_F else 'S2-07-b')
    # 205 px a frame (2600 screen px in 11 f); its SOLID rear block is centred on her face and body exactly on the swap
    # frame (sprite centre 735 at AUTO_F: the only frame of full cover); it enters and leaves fully off frame
    img, cov = M.streak(img, f, _auto['spr'], AUTO_F - 9, AUTO_F + 8, 735 + 9 * 205, 735 - 8 * 205, 525)
    if f > AUTO_F + 2: img = M.haze(img, f, (0, 620, 1672, 941), n=3, band_h=60, amt=0.12 * (1 - clamp((f - AUTO_F - 3) / 20)))
    return shoot(img, f, [(0, 1.00, .5, .5), (n - 1, 1.01, .5, .5)], entry='linear', exit='linear')

def S2_08(f, n):
    """The walk in the sun: HAZE over the far road only, BLOOM 0.16, slow drift back."""
    img = M.haze(M.bloom(load('S2-08'), 0.16, key='S2-08'), f, (0, 430, 820, 640), amt=0.06)
    return shoot(img, f, [(0, 1.06, .58, .55), (n - 1, 1.00, .5, .5)], entry='linear', exit='linear')

def S2_09(f, n):
    """Up the temple steps: one step higher at f22 (HARD swap); the tilt ends at the upward speed S2-05 starts with."""
    img = load('S2-09' if f < 22 else 'S2-09-b')
    return shoot(img, f, [(0, 1.10, .5, .551), (n - 1, 1.10, .5, .449)], entry='linear', exit='linear')

def S2_05(f, n):
    """The bell: reach, the pull (bell tilts) just before the ring, the hand lowering with the bell swung: HARD swaps
    of registered drawings; the tilt carried from S2-09; bloom on the brass pulses on the ring."""
    fr = M.ev('S2-05', 'bell ring')[0]
    name = 'S2-05' if f < fr - 2 else ('S2-05-b' if f < fr + 8 else 'S2-05-c')
    b = 0.12 + 0.12 * math.sin(math.pi * clamp((f - fr) / 10))
    img = M.bloom(load(name), b, key=None if 0 < f - fr < 10 else (name, 'b'))
    return shoot(img, f, [(0, 1.12, .5, .559), (n - 1, 1.12, .5, .441)], entry='linear')

def S2_10(f, n):
    """At her own front door: tired (breath out f11), fixing her hair (f46, the bangles), the smile put back on and her
    hand to the door (f62, the theme returns): HARD swaps; bloom lifts 0.08 to 0.12 over 20 f on the smile."""
    name = 'S2-10' if f < 46 else ('S2-10-b' if f < 62 else 'S2-10-c')
    b = 0.08 + 0.04 * M.ease((f - 62) / 20) if f >= 62 else 0.08
    img = M.bloom(load(name), b, key=None if 62 <= f < 82 else (name, round(b, 3)))
    return shoot(img, f, [(0, 1.00, .55, .45), (62, 1.01, .55, .44), (n - 1, 1.035, .56, .42)], exit='linear')

CUTFN = {'H1': H1, 'H2': H2, 'H3a': H3a, 'H3b': H3b, 'H3c': H3c, 'H4': H4, 'H5': H5, 'H6': H6, 'H7': H7,
         'S1-01': S1_01, 'S1-02': S1_02, 'S1-03': S1_03, 'S1-04': S1_04, 'S1-05': S1_05, 'S1-06': S1_06, 'S1-07': S1_07,
         'S1-08': S1_08, 'S2-01': S2_01, 'S2-02': S2_02, 'S2-04': S2_04, 'S2-06': S2_06, 'S2-07': S2_07, 'S2-08': S2_08,
         'S2-09': S2_09, 'S2-05': S2_05, 'S2-10': S2_10}

if __name__ == '__main__':
    ids = list(CUTFN) if sys.argv[1:] == ['all'] else sys.argv[1:]
    for c in ids: render(c, CUTFN[c])
