"""Reel nine "Anjaan aadmi": the whole film from still plates, one script (draft builds).

Run from the project folder:
  ../../.venv-parler/bin/python video/build_film.py [--out out/draft-1.mp4] [--frames a:b] [--still t ...]
Plates: media/art/final (sharpened 2x once with Real-ESRGAN realesr-animevideov3, cached in video/build/hd).
Audio: out/audio-v8.wav, untouched, muxed as AAC. Beat times: media/voice/v8/timing.json.
Camera: whole-plate push or pull only (no part warps, no shake), eased; 0.2 to 0.25 s dissolves; suspense vignette
on frames 1 to 5 lifted across the music crossfade (8.06 to 10.66 s); two stickers (Baloo 2 800).
Draft 2 overlays (drawn over the finished frame, plate never warped): F06 "Z"s, F08 sweat drop, F11 snap impact
lines, F13 Follow button and tap. Every sticker and overlay is checked against the safe box before rendering.
Lip flap: if media/art/final/mouths/<frame>/ holds box.json + mouth0..3.png (scripts/align_mouths.py), the mouth is
pasted on the plate (before upscale and camera) with states from scripts/lipflap.py on the beat wav. Nothing else to do.
"""
import argparse, hashlib, json, math, os, shutil, subprocess, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PROJ = Path(__file__).resolve().parent.parent
ROOT = PROJ.parent.parent
ART = PROJ / "media/art/final"
CACHE = PROJ / "video/build"
AUDIO = PROJ / "out/audio-v8.wav"
FONT = PROJ / "video/assets/fonts/baloo2-latin-800.woff2"
ESRGAN = Path.home() / "tools/realesrgan/realesrgan-ncnn-vulkan"
W, H, FPS, END = 1080, 1920, 30, 27.1
NF = round(END * FPS)                     # 813 frames

# frame, plate, start, end, scale from, scale to, focus (plate fraction the push drifts toward), talking beat
# Talking-frame focus = the face centre from media/art/final/mouths/<frame>/box.json; F06 = the son's body centre.
# Scale is relative to "cover": 1.00 fills 1080x1920 exactly. Limit 1.10 except frame 6.
SHOTS = [
    ("F01", "F01.png",    0.00,  1.00, 1.00, 1.05, (0.45, 0.60), None),          # knife, chopping stops
    ("F02", "F02-v4.png", 1.00,  3.20, 1.00, 1.08, (0.80, 0.40), None),          # toward Mummy at the door
    ("F03", "F03.png",    3.20,  6.60, 1.00, 1.08, (0.48, 0.50), "01-suniye"),   # Mummy "Suniye..."
    ("F04", "F04.png",    6.60,  7.50, 1.08, 1.00, (0.50, 0.45), None),          # pull; Papa behind the paper
    ("F05", "F05.png",    7.50,  8.06, 1.00, 1.012, (0.50, 0.55), None),         # hold (a 1 % creep, never frozen)
    ("F06", "F06-v4.png", 8.06, 10.70, 1.00, 1.45, (0.52, 0.47), "03-main-hoon"),# the big move: son 34 % -> ~49 % of height
    ("F07", "F07-v2.png", 10.70, 16.20, 1.00, 1.08, (0.49, 0.42), "04-maaf"),
    ("F08", "F08-v2.png", 16.20, 17.30, 1.00, 1.04, (0.50, 0.42), None),
    ("F09", "F09.png",    17.30, 19.30, 1.00, 1.07, (0.47, 0.46), "05-rukenge"),
    ("F10", "F10.png",    19.30, 21.10, 1.08, 1.00, (0.52, 0.52), "06-kya-papa"),# pull
    ("F11", "F11.png",    21.10, 22.60, 1.000, 1.010, (0.50, 0.45), None),       # hold (creep), same camera as F12
    ("F12", "F12.png",    22.60, 23.40, 1.010, 1.016, (0.50, 0.45), None),       # hold (creep continues)
    ("F13", "F13.png",    23.40, 27.10, 1.016, 1.09, (0.48, 0.46), "08-follow"), # push from where F12 stopped
]
# dissolve windows between shot i and i+1 (start, end). Centred 0.25 s, except: F05 is in by the step sound (7.48)
# and F06 is in on the yawn (8.06).
XF = [(0.875, 1.125), (3.075, 3.325), (6.475, 6.725), (7.30, 7.52), (7.84, 8.08), (10.575, 10.825),
      (16.075, 16.325), (17.175, 17.425), (19.175, 19.425), (20.975, 21.225), (22.475, 22.725), (23.275, 23.525)]
VIG_HOLD, VIG_LIFT0, VIG_LIFT1, VIG_K = 8.06, 8.06, 10.66, 0.42   # lift follows the music's suspense-to-comic crossfade
# stickers: text, in, out, centre (x, y), font px
STICKERS = []   # Sourabh 2026-11-05: no text stickers in this reel
SAFE = (60, 940, 230, 1500)

def ease(p):   # cosine in-out blended with linear so the camera never sits dead still
    p = min(1.0, max(0.0, p))
    return 0.65 * (0.5 - 0.5 * math.cos(math.pi * p)) + 0.35 * p

def smooth(p):
    p = min(1.0, max(0.0, p)); return p * p * (3 - 2 * p)

# ---------- plates (with optional mouths), sharpened ----------
def mouth_dir(fid, plate):
    for name in (fid, fid.lower(), fid[1:], str(int(fid[1:])), Path(plate).stem):
        d = ART / "mouths" / name
        if (d / "box.json").exists() and all((d / f"mouth{i}.png").exists() for i in range(4)):
            return d
    return None

def upscale(src_img, key):
    CACHE.mkdir(parents=True, exist_ok=True)
    out = CACHE / f"{key}-x2.png"
    if out.exists(): return out
    tmp = CACHE / f"{key}-src.png"; src_img.save(tmp)
    if ESRGAN.exists():
        subprocess.run([str(ESRGAN), "-i", str(tmp), "-o", str(out), "-m", str(ESRGAN.parent / "models"),
                        "-n", "realesr-animevideov3", "-s", "2"], check=True, capture_output=True)
    else:
        src_img.resize((src_img.width * 2, src_img.height * 2), Image.LANCZOS).save(out)
    tmp.unlink()
    return out

def plate_variants(fid, plate):
    """List of HD plate paths: [closed] or [mouth0..3] when mouths exist."""
    base = Image.open(ART / plate).convert("RGB")
    d = mouth_dir(fid, plate)
    if not d:
        h = hashlib.md5((ART / plate).read_bytes()).hexdigest()[:8]
        return [upscale(base, f"{fid}-{h}")], None
    box = json.loads((d / "box.json").read_text())["box"]; x, y, size = box
    paths = []
    for i in range(4):
        m = Image.open(d / f"mouth{i}.png").convert("RGBA")
        if m.size != (size, size): m = m.resize((size, size), Image.LANCZOS)
        im = base.copy(); im.paste(m, (x, y), m)
        h = hashlib.md5((ART / plate).read_bytes() + (d / f"mouth{i}.png").read_bytes()).hexdigest()[:8]
        paths.append(upscale(im, f"{fid}-m{i}-{h}"))
    return paths, d

def mouth_states(beat):
    t = json.loads((PROJ / "media/voice/v8/timing.json").read_text())
    b = next(b for b in t["beats"] if b["id"] == beat)
    wav = PROJ / "media/voice/v4/beats" / f"{beat}.wav"
    o = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(wav), str(FPS)],
                       capture_output=True, text=True, check=True).stdout
    return b["start"], json.loads(o)["states"]

# ---------- camera ----------
def shot_span(i):
    a = XF[i - 1][0] if i > 0 else 0.0
    b = XF[i][1] if i < len(SHOTS) - 1 else END
    return a, b

def camera(i, t):
    fid, plate, t0, t1, s0, s1, focus, _ = SHOTS[i]
    a, b = shot_span(i)
    p = ease((t - a) / (b - a))
    s = s0 + (s1 - s0) * p
    # the window centre drifts from the middle toward the focus as the camera moves in
    zoom_p = (s - 1.0) / max(1e-6, max(s0, s1) - 1.0) if max(s0, s1) > 1.0 else 0.0
    cx = 0.5 + (focus[0] - 0.5) * zoom_p
    cy = 0.5 + (focus[1] - 0.5) * zoom_p
    return s, cx, cy

SS = 2   # supersample: draw at 2x and box-reduce, so slow pushes do not shimmer on line art
_IMG = {}
def render_plate(path, s, cx, cy):
    im = _IMG.get(path)
    if im is None:
        im = _IMG[path] = Image.open(path).convert("RGB")
    pw, ph = im.size
    k = max(W / pw, H / ph) * 1.003 * s          # 0.3 % overscan: no edge pixels ever sampled
    ww, wh = W / k, H / k                          # window in plate pixels
    left = min(max(cx * pw - ww / 2, 0.0), pw - ww)
    top = min(max(cy * ph - wh / 2, 0.0), ph - wh)
    step = 1.0 / (k * SS)
    out = im.transform((W * SS, H * SS), Image.AFFINE, (step, 0, left + step / 2 - 0.5, 0, step, top + step / 2 - 0.5),
                       Image.BICUBIC)
    return np.asarray(out.reduce(SS)).astype(np.float32)

# ---------- vignette and stickers ----------
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((_xx - W / 2) / (W * 0.62)) ** 2 + ((_yy - H / 2) / (H * 0.60)) ** 2)
VIG = (np.clip((_r - 0.45) / 0.75, 0, 1) ** 1.6)[..., None]      # 0 in the middle, 1 in the far corners

def vignette_amount(t):
    if t <= VIG_LIFT0: return 1.0
    p = min(1.0, (t - VIG_LIFT0) / (VIG_LIFT1 - VIG_LIFT0))
    return math.cos(p * math.pi / 2) ** 2

def sticker_image(text, px):
    f = ImageFont.truetype(str(FONT), px)
    l, t, r, b = f.getbbox(text)
    tw, th = r - l, b - t
    pad_x, pad_y, bd, sh = int(px * 0.55), int(px * 0.32), 6, (8, 10)
    bw, bh = tw + 2 * pad_x, th + 2 * pad_y
    im = Image.new("RGBA", (bw + sh[0] + 2 * bd, bh + sh[1] + 2 * bd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ink = (42, 24, 16, 255)
    d.rounded_rectangle((bd + sh[0], bd + sh[1], bd + sh[0] + bw, bd + sh[1] + bh), radius=30, fill=ink)
    d.rounded_rectangle((bd, bd, bd + bw, bd + bh), radius=30, fill=(255, 255, 255, 255), outline=ink, width=bd)
    d.text((bd + pad_x - l, bd + pad_y - t), text, font=f, fill=ink)
    return im

_STK = None
def stickers():
    global _STK
    if _STK is None: _STK = [(sticker_image(tx, px), t0, t1, c) for tx, t0, t1, c, px in STICKERS]
    return _STK

def sticker_boxes():
    return [(c[0] - im.width / 2, c[1] - im.height / 2, c[0] + im.width / 2, c[1] + im.height / 2, tx)
            for (im, t0, t1, c), (tx, *_r) in zip(stickers(), STICKERS)]

def draw_stickers(frame, t):
    for im, t0, t1, (cx, cy) in stickers():
        if not (t0 <= t < t1): continue
        u = t - t0
        if t0 <= 0:                                   # on from frame 0: already settled, no pop
            sc, al = 1.0, 1.0
        elif u < 0.30:                                  # pop: 0.86 -> 1.05 -> 1.00, fade in over 0.18 s
            p = u / 0.30
            sc = 0.86 + 0.19 * math.sin(p * math.pi * 0.5) / math.sin(math.pi * 0.5 * 0.7) if p < 0.7 else 1.05 - 0.05 * smooth((p - 0.7) / 0.3)
            sc = min(sc, 1.05); al = smooth(u / 0.18)
        else:
            sc, al = 1.0, 1.0
        if t > t1 - 0.25:
            al *= smooth((t1 - t) / 0.25); sc *= 0.97 + 0.03 * smooth((t1 - t) / 0.25)
        w2, h2 = max(1, round(im.width * sc)), max(1, round(im.height * sc))
        s = np.asarray(im.resize((w2, h2), Image.LANCZOS)).astype(np.float32) / 255.0
        x0, y0 = round(cx - w2 / 2), round(cy - h2 / 2)
        a = s[..., 3:4] * al
        reg = frame[y0:y0 + h2, x0:x0 + w2]
        reg[:] = reg * (1 - a) + s[..., :3] * 255.0 * a

# ---------- motion-design overlays (draft 2) ----------
# All drawn on top of the finished frame (after camera, dissolve and vignette); the plate itself is never warped.
# Positions are plate pixels, pushed through the same camera as the plate, so they ride the push. Chosen from the face
# boxes and pixel maps (nobody has looked at the frames): see BUILD-NOTES / the draft-2 report.
INK = (42, 24, 16)
OV_SS = 3                                      # overlays drawn at 3x and reduced, for clean anti-aliased edges
# Frame 6: three "Z"s rise from beside the son's head (picture-right of the face box 425,480,130 in mouths/F06-v4,
# so clear of the hand behind his head on picture-left and of the "Good morning" card at x 78-582).
Z_SHOT, Z_ANCHOR = 5, (535, 505)               # plate px: just right of the face box, at temple height
Z_STARTS, Z_LIFE, Z_PX = (8.40, 8.90, 9.40), 0.80, (44, 52, 60)
# Frame 8: sweat drop. No F08 box exists in mouths/; face found by pixel map of F08-v2: skin x 430-525, y 515-590
# (neck 460-505 at y 590-625), eye line about y 550, black hair around it. Drop sits on the picture-right side of the
# hair at temple height, outside the face's x span, and slides down 28 plate px.
DROP_SHOT, DROP_FROM, DROP_TO, DROP_T = 7, (536, 512), (536, 540), (16.40, 17.20)
# Frame 11: impact lines from the paper's top edge. Paper (F11 vs F12 difference + brightness): x 235-670, top edge
# y about 680 at the corners, sagging to about 703 in the middle where Papa's hair shows.
SNAP_SHOT, SNAP_T, SNAP_LEN = 10, 22.15, 0.25
# A bright floor lamp sits just left of the paper (plate x 104-229, y 617-707; screen about x 115-260, y 716-821), so
# the left-corner rays point up (sideways rays sat 60-90 % on the lamp, where white vanishes) and a third left ray
# starts further in along the edge. Every ray below samples 0-2 % lamp pixels.
SNAP_RAYS = [((244, 683), 112), ((244, 683), 96), ((298, 688), 134), ((656, 679), 30), ((656, 679), 56),
             ((656, 679), 80), ((575, 686), 64), ((370, 694), 114)]   # (plate point, degrees: 0 = right, 90 = up)
# Frame 13: Follow button, screen-fixed UI near the lower middle. Papa's face box (mouths/F13 330,655,240) maps to
# screen x 384-686, y 796-1112; his raised hand (skin blob, plate x 298-408, y 890-1056) to x 345-484, y 1084-1313.
# The button (x about 430-730, y about 1355-1455) sits below both, over his lap.
BTN_C, BTN_PX, BTN_T0, BTN_TAP, BTN_FLIP, BTN_OUT = (580, 1405), 46, 25.60, 26.30, 26.40, (26.62, 26.90)
PINK, PINK_DK = (241, 62, 104), (178, 30, 70)

_PSIZE = {}
def plate_to_screen(i, t, px, py):
    """Plate pixel -> output pixel for shot i at time t (same maths as render_plate). Returns x, y, scale k."""
    plate = SHOTS[i][1]
    if plate not in _PSIZE: _PSIZE[plate] = Image.open(ART / plate).size
    pw, ph = _PSIZE[plate]
    s, cx, cy = camera(i, t)
    k = max(W / pw, H / ph) * 1.003 * s
    ww, wh = W / k, H / k
    left = min(max(cx * pw - ww / 2, 0.0), pw - ww)
    top = min(max(cy * ph - wh / 2, 0.0), ph - wh)
    return (px - left) * k, (py - top) * k, k

def ease_out(p):
    p = min(1.0, max(0.0, p)); return 1 - (1 - p) ** 3

def back_out(p, o=1.70158):                 # soft overshoot for pops
    p = min(1.0, max(0.0, p)) - 1; return 1 + p * p * ((o + 1) * p + o)

def _canvas(w, h):
    im = Image.new("RGBA", (int(w * OV_SS), int(h * OV_SS)), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)

def _place(im, cx, cy):
    """Reduce a 3x canvas and return (image, x0, y0) centred on (cx, cy)."""
    im = im.reduce(OV_SS)
    return im, round(cx - im.width / 2), round(cy - im.height / 2)

_FONTS = {}
def _font(px):
    px = max(4, int(round(px)))
    if px not in _FONTS: _FONTS[px] = ImageFont.truetype(str(FONT), px)
    return _FONTS[px]

def ov_z(t):
    out = []
    for k, (ts, px) in enumerate(zip(Z_STARTS, Z_PX)):
        u = (t - ts) / Z_LIFE
        if not 0 <= u < 1: continue
        ax, ay, kk = plate_to_screen(Z_SHOT, t, *Z_ANCHOR)
        pe = ease_out(u)
        x = ax + 18 + 52 * pe + 9 * math.sin(u * math.pi * 2)      # drift up and out, slight sway
        y = ay - 20 - 150 * pe
        sc = 0.55 + 0.65 * pe
        al = smooth(u / 0.22) * smooth((1 - u) / 0.38)
        f = _font(px * sc * OV_SS)
        l, tp, r, b = f.getbbox("Z", stroke_width=max(1, int(px * sc * 0.10 * OV_SS)))
        im, d = _canvas((r - l) / OV_SS + 8, (b - tp) / OV_SS + 8)
        d.text((4 * OV_SS - l, 4 * OV_SS - tp), "Z", font=f, fill=(255, 255, 255, 255),
               stroke_width=max(1, int(px * sc * 0.10 * OV_SS)), stroke_fill=INK + (255,))
        im = im.rotate(-14 + 10 * u, resample=Image.BICUBIC, expand=True)
        out.append(("Z%d" % (k + 1),) + _place(im, x, y) + (al,))
    return out

def ov_drop(t):
    t0, t1 = DROP_T
    if not t0 <= t < t1: return []
    u = t - t0
    slide = ease((u - 0.10) / 0.55)
    px = DROP_FROM[0] + (DROP_TO[0] - DROP_FROM[0]) * slide
    py = DROP_FROM[1] + (DROP_TO[1] - DROP_FROM[1]) * slide
    x, y, kk = plate_to_screen(DROP_SHOT, t, px, py)
    pop = 0.55 + 0.45 * back_out(u / 0.24)
    stretch = 1 + 0.06 * math.sin(math.pi * min(1, max(0, (u - 0.10) / 0.55)))   # a little longer while sliding
    al = smooth(u / 0.12) * smooth((t1 - t) / 0.25)
    hh, ww = 82 * kk / 1.161 * pop * stretch, 54 * kk / 1.161 * pop / stretch ** 0.5
    im, d = _canvas(ww + 16, hh + 16)
    S = OV_SS
    def pts(sw, sh, ox, oy):
        P = []
        for j in range(80):
            th = 2 * math.pi * j / 80
            P.append(((ox + sw / 2 * math.sin(th) * math.sin(th / 2) ** 1.15) * S,
                      (oy + sh / 2 * (1 - math.cos(th))) * S))      # tip at the top, round bottom
        return P
    lw = max(2.0, 3.2 * kk / 1.161)
    d.polygon(pts(ww + 2 * lw, hh + 1.6 * lw, (ww + 16) / 2, 8 - lw), fill=(38, 86, 150, 255))
    d.polygon(pts(ww, hh, (ww + 16) / 2, 8), fill=(178, 222, 255, 255))
    hx, hy = (ww + 16) / 2 - ww * 0.18, 8 + hh * 0.62                # highlight on the lower left
    d.ellipse(((hx - ww * 0.10) * S, (hy - hh * 0.13) * S, (hx + ww * 0.08) * S, (hy + hh * 0.11) * S),
              fill=(255, 255, 255, 235))
    im = im.rotate(-12, resample=Image.BICUBIC, expand=True)           # tip leans in toward the head
    return [("sweat drop",) + _place(im, x, y) + (al,)]

def ov_snap(t):
    u = t - SNAP_T
    if not 0 <= u < SNAP_LEN: return []
    f = int(u * FPS)                                                   # 0 = first frame after the snap (22.167 s)
    last = int(math.ceil(SNAP_LEN * FPS)) - 2                          # 7 frames in all at 30 fps
    grow = min(1.0, (f + 1) / 2)                                       # 2 frames in: 50 %, 100 %
    al = min(1.0, (last - f + 1) / 3)                                  # 2 frames out: 67 %, 33 %
    burst = ease_out((f + 1) / (last + 1))
    out = []
    for j, ((px, py), ang) in enumerate(SNAP_RAYS):
        x, y, kk = plate_to_screen(SNAP_SHOT, t, px, py)
        dx, dy = math.cos(math.radians(ang)), -math.sin(math.radians(ang))
        L = (105 if j % 3 != 1 else 140) * grow * (1 - 0.35 * burst)
        r0 = 16 + 46 * burst
        wid = 14.0 * (1 - 0.45 * burst)
        a0x, a0y = x + dx * r0, y + dy * r0
        a1x, a1y = x + dx * (r0 + L), y + dy * (r0 + L)
        nx, ny = -dy, dx
        bx0, by0 = min(a0x, a1x) - 12, min(a0y, a1y) - 12
        im, d = _canvas(abs(a1x - a0x) + 24, abs(a1y - a0y) + 24)
        S = OV_SS
        def wedge(w):                                                   # thick at the paper, tapering outward
            return [((a0x + nx * w / 2 - bx0) * S, (a0y + ny * w / 2 - by0) * S),
                    ((a1x - bx0) * S, (a1y - by0) * S),
                    ((a0x - nx * w / 2 - bx0) * S, (a0y - ny * w / 2 - by0) * S)]
        d.polygon(wedge(wid + 4), fill=INK + (210,))
        d.polygon(wedge(wid), fill=(255, 255, 255, 255))
        im = im.reduce(S)
        out.append(("impact line %d" % (j + 1), im, round(bx0), round(by0), al))
    return out

_BTN = {}
def button_image(following):
    if following in _BTN: return _BTN[following]
    S, f = OV_SS, _font(BTN_PX * OV_SS)
    wide = f.getbbox("Following")
    bw, bh = (wide[2] - wide[0]) / S + 2 * 34, 88
    sh, bd = (6, 8), 5
    im, d = _canvas(bw + sh[0] + 2 * bd, bh + sh[1] + 2 * bd)
    d.rounded_rectangle(((bd + sh[0]) * S, (bd + sh[1]) * S, (bd + sh[0] + bw) * S, (bd + sh[1] + bh) * S),
                        radius=bh / 2 * S, fill=INK + (255,))
    fill, ink, txt = ((255, 255, 255), PINK, "Following") if following else (PINK, PINK_DK, "Follow")
    d.rounded_rectangle((bd * S, bd * S, (bd + bw) * S, (bd + bh) * S), radius=bh / 2 * S, fill=fill + (255,),
                        outline=ink + (255,), width=bd * S)
    l, tp, r, b = f.getbbox(txt)
    d.text(((bd + bw / 2) * S - (r + l) / 2, (bd + bh / 2) * S - (b + tp) / 2), txt, font=f,
           fill=(PINK if following else (255, 255, 255)) + (255,))
    _BTN[following] = im.reduce(S)
    return _BTN[following]

def ov_follow(t):
    if not BTN_T0 <= t < BTN_OUT[1]: return []
    u = t - BTN_T0
    sc = 0.6 + 0.4 * back_out(u / 0.30)
    al = smooth(u / 0.15) * smooth((BTN_OUT[1] - t) / (BTN_OUT[1] - BTN_OUT[0]))
    tap = t - BTN_TAP
    if -0.02 <= tap < 0.18: sc *= 1 - 0.07 * math.sin(math.pi * min(1, (tap + 0.02) / 0.20))   # pressed in
    fl = smooth((t - (BTN_FLIP - 1 / FPS)) / (2 / FPS))               # flip over 2 frames, ends at 26.433
    out = []
    for following, w in ((False, 1 - fl), (True, fl)):
        if w <= 0.001: continue
        im = button_image(following)
        im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
        out.append(("Follow button",) + (im, round(BTN_C[0] - im.width / 2), round(BTN_C[1] - im.height / 2)) + (al * w,))
    # tap dot: glides in from lower right, lands at 26.30, rings out, fades
    tx, ty = BTN_C[0] + 46, BTN_C[1] + 6
    if BTN_TAP - 0.16 <= t < BTN_TAP + 0.26:
        p = (t - (BTN_TAP - 0.16)) / 0.16
        land = ease_out(p)
        x, y = tx + 70 * (1 - land), ty + 64 * (1 - land)
        r = 15 * (1.5 - 0.5 * land)
        dal = smooth(p / 0.5) * smooth((BTN_TAP + 0.26 - t) / 0.12) * al
        rp = (t - BTN_TAP) / 0.22
        R = 15 + 30 * ease_out(rp) if rp > 0 else 0
        size = 2 * max(r, R) + 12
        im, d = _canvas(size, size)
        S, c = OV_SS, size / 2
        if 0 < rp < 1:
            d.ellipse(((c - R) * S, (c - R) * S, (c + R) * S, (c + R) * S), outline=(255, 255, 255, int(220 * (1 - rp))),
                      width=int(3 * S))
        d.ellipse(((c - r - 2) * S, (c - r - 2) * S, (c + r + 2) * S, (c + r + 2) * S), fill=INK + (170,))
        d.ellipse(((c - r) * S, (c - r) * S, (c + r) * S, (c + r) * S), fill=(255, 255, 255, 235))
        out.append(("tap dot",) + _place(im, x, y) + (dal,))
    return out

OVERLAYS = ()   # Sourabh 2026-11-06: all overlays removed
def overlay_items(t):
    return [it for fn in OVERLAYS for it in fn(t)]

def blend(frame, im, x0, y0, al):
    if al <= 0.001: return
    s = np.asarray(im).astype(np.float32) / 255.0
    h, w = s.shape[:2]
    cx0, cy0, cx1, cy1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if cx1 <= cx0 or cy1 <= cy0: return
    s = s[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0]
    a = s[..., 3:4] * al
    reg = frame[cy0:cy1, cx0:cx1]
    reg[:] = reg * (1 - a) + s[..., :3] * 255.0 * a

def draw_overlays(frame, t):
    for _name, im, x0, y0, al in overlay_items(t):
        blend(frame, im, x0, y0, al)

def overlay_gate():
    """Fail the build if any visible overlay pixel leaves the safe box on any frame. Returns per-overlay extents."""
    ext = {}
    for n in range(NF):
        for name, im, x0, y0, al in overlay_items(n / FPS):
            if al <= 0.01: continue
            bb = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
            if not bb: continue
            X0, Y0, X1, Y1 = x0 + bb[0], y0 + bb[1], x0 + bb[2], y0 + bb[3]
            assert SAFE[0] <= X0 and X1 <= SAFE[1] and SAFE[2] <= Y0 and Y1 <= SAFE[3], \
                f"overlay {name!r} outside safe zone at {n / FPS:.3f}s: {X0},{Y0},{X1},{Y1}"
            key = name.split(" line")[0] if "line" in name else name
            e = ext.setdefault(key, [X0, Y0, X1, Y1, n, n])
            ext[key] = [min(e[0], X0), min(e[1], Y0), max(e[2], X1), max(e[3], Y1), min(e[4], n), max(e[5], n)]
    return ext

# ---------- one frame ----------
CTX = {}
def frame_at(n):
    t = n / FPS
    layers = []
    for i, sh in enumerate(SHOTS):
        a, b = shot_span(i)
        if a <= t < b or (i == len(SHOTS) - 1 and t >= a):
            w = 1.0
            if i > 0 and t < XF[i - 1][1]: w = smooth((t - XF[i - 1][0]) / (XF[i - 1][1] - XF[i - 1][0]))
            layers.append((i, w))
    acc = None
    for i, w in layers:
        variants, states = CTX["plates"][i]
        img_path = variants[0]
        if states is not None:
            st0, st = states
            f = round((t - st0) * FPS)
            img_path = variants[st[f] if 0 <= f < len(st) else 0]
        s, cx, cy = camera(i, t)
        px = render_plate(str(img_path), s, cx, cy)
        acc = px if acc is None else acc * (1 - w) + px * w   # later shot dissolves over the earlier one
    va = vignette_amount(t)
    if va > 0: acc = acc * (1 - VIG_K * va * VIG)
    draw_stickers(acc, t)
    draw_overlays(acc, t)
    return np.clip(acc + 0.5, 0, 255).astype(np.uint8).tobytes()

def init(ctx):
    CTX.update(ctx)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out/draft-1.mp4")
    ap.add_argument("--frames", default=None, help="a:b frame range (preview, no audio)")
    ap.add_argument("--still", nargs="*", type=float, help="write PNG stills at these times to video/build/stills")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    args = ap.parse_args()
    os.chdir(PROJ)
    # safe-zone gate for the stickers
    for x0, y0, x1, y1, tx in sticker_boxes():
        assert SAFE[0] <= x0 and x1 <= SAFE[1] and SAFE[2] <= y0 and y1 <= SAFE[3], f"sticker {tx!r} outside safe zone"
    for name, e in overlay_gate().items():
        print(f"overlay {name}: x {e[0]}-{e[2]}, y {e[1]}-{e[3]}, frames {e[4]}-{e[5]} ({e[4] / FPS:.2f}-{e[5] / FPS:.2f} s)",
              file=sys.stderr)
    plates = []
    for fid, plate, *_r, beat in SHOTS:
        variants, d = plate_variants(fid, plate)
        states = mouth_states(beat) if (d and beat) else None
        plates.append(([str(v) for v in variants], states))
        print(f"{fid}: {Path(plate).name} -> {len(variants)} plate(s){', lip flap ' + beat if states else ''}", file=sys.stderr)
    ctx = {"plates": plates}
    if args.still:
        init(ctx); (CACHE / "stills").mkdir(parents=True, exist_ok=True)
        for t in args.still:
            n = min(NF - 1, round(t * FPS))
            Image.frombytes("RGB", (W, H), frame_at(n)).save(CACHE / "stills" / f"t{t:06.2f}.png")
        return
    a, b = (0, NF) if not args.frames else map(int, args.frames.split(":"))
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if not args.frames:
        cmd += ["-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2"]
    cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "15", "-tune", "animation", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-r", str(FPS), "-movflags", "+faststart", "-t", f"{(b - a) / FPS:.4f}", str(tmp)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(args.jobs, initializer=init, initargs=(ctx,)) as pool:
        for k, buf in enumerate(pool.imap(frame_at, range(a, b), chunksize=4)):
            enc.stdin.write(buf)
            if k % 60 == 0: print(f"  frame {a + k}/{b}", file=sys.stderr)
    enc.stdin.close(); assert enc.wait() == 0
    shutil.move(tmp, out)
    print(f"wrote {out}", file=sys.stderr)

if __name__ == "__main__":
    main()
