#!/usr/bin/env python3
"""Reel 14 Darwaza, scene 1 hook v8 (director/PLAN-hook-v2.md + FIX-HOOK-V8-BUILD-BRIEF.md): approved board frames on
the v8 audio (sound/hook/hook-v8.wav, mix_hook_v8.py), reel 13's method (locked plates, camera push/pull per shot, whole drawings swapped per frame,
ffmpeg pipe). v1 to v6 (the old plan, hook-final.wav) are in git history.

Every cue time comes from sound/hook/hook-v8.json (re-read at each render): the thud = the hard cut into H5, the bell
stop = the finger lift in H7 (on the first "Bhaag"), the phone landing, H7 / H6c / H8 / H9 cuts, the fade to black.
v8 order: H6 > H7 (press, lift) > H6c (turn) > H8 > H9 (ends on a 0.4 s fade to black, no dissolve). New drawings
(H1a0, H4F12/F23/F34, H6r1/H6r2, H6c2, H9f*) are used as soon as they are in board/frames (OPTIONAL list). Lip flap from the voice
stems (scripts/lipflap.py). Mouth pastes: mouths_v7.py. Sources: src7/ (copies of board/frames, refreshed here when a
board frame is newer, then upscaled to src7/<name>-hd.png with scripts/upscale_art.sh).

Usage: .venv-parler/bin/python projects/reel14-darwaza/video/hook/build.py <name> [--frames a,b,c]
   writes video/hook/<name>.mp4 (never overwrites), or with --frames only PNG stills into work/<name>-fNNN.png
"""
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
SND = PRJ / "sound/hook"
BOARD = PRJ / "board/frames"
SRC = HERE / "src7"
HD_OLD = HERE / "hd"
FPS, W, H = 30, 1080, 1920

J = json.load(open(SND / "hook-v8.json"))
AUDIO = SND / J["files"]["mix"]
S = J["sounds"]
LEN = J["length_s"]
NF = round(LEN * FPS)                                # 348
F_THUD = round(S["thud"] * FPS)                      # 120: H5 starts ON the thud
F_LIFT = math.ceil(S["stop"] * FPS - 1e-6)           # 190: first frame wholly after the bell stop (6.33, first "Bhaag")
F_PHONE = round(S["phone"] * FPS)                    # 58: the phone lands on the seat (1.93)
F_H7 = round(S["h7"] * FPS)                          # 188: cut to the bell close-up, in the gap after "hai"
F_H6C = round(S["h6c"] * FPS)                        # 211: back on the porch, the boys turn on the second "bhaag"
F_H8 = round(S["h8"] * FPS)                          # 226: the run
F_H9 = round(S["cut_in"] * FPS)                      # 256: hard cut inside
F_FADE = round(S["fade"] * FPS)                      # 336: fade to black to the end (348)
SOFT = 4                                             # H6c > H8 soft cut, frames, centred on F_H8
assert (F_THUD, F_LIFT, F_PHONE, F_H7, F_H6C, F_H8, F_H9, F_FADE, NF) == (120, 190, 58, 188, 211, 226, 256, 336, 348), \
    (F_THUD, F_LIFT, F_PHONE, F_H7, F_H6C, F_H8, F_H9, F_FADE, NF)

# shot table: id, first frame, camera (z0, z1, fx0, fy0, fx1, fy1) over the shot
OPTIONAL = ["S1-H1a0", "S1-H4F12", "S1-H4F23", "S1-H4F34", "S1-H6r1", "S1-H6r2", "S1-H6c2",
            "S1-H9f-plate", "S1-H9fa", "S1-H9fb", "S1-H9fc"]          # v8 drawings: used once they are in board/frames
HAVE = {n for n in OPTIONAL if (BOARD / f"{n}.png").exists()}
H9F = {"S1-H9fa", "S1-H9fb", "S1-H9fc"} <= HAVE                    # H9 restaged: floor level, on her face

# shot table: id, first frame, camera (z0, z1, fx0, fy0, fx1, fy1) over the shot
SHOTS = [
    ("H1", 0, (1.00, 1.05, 0.70, 0.30, 0.70, 0.30)),     # push 3%/s; anchored right so the photo never enters the buttons
    ("H2", 47, (1.08, 1.10, 0.50, 0.51, 0.50, 0.525)),   # tilt up with the rise, inside the crop clamp, <= 2 px/frame (QA v6 #5)
    ("H3", 62, (1.00, 1.03, 0.50, 0.60, 0.50, 0.60)),    # feet, low and steady
    ("H4", 92, (1.00, 1.03, 0.50, 0.50, 0.30, 0.60)),    # the fall: follow down-left, accelerating
    ("H5", F_THUD, (1.03, 1.04, 0.42, 0.52, 0.42, 0.52)),  # base 1.03 so the jolt has room (QA v6 #9)
    ("H6", 147, (1.05, 1.00, 0.45, 0.40, 0.45, 0.40)),   # pull
    ("H7", F_H7, (1.00, 1.01, 0.50, 0.50, 0.50, 0.50)),  # near still: press, lift on "Bhaag", the arm swings away
    ("H6C", F_H6C, (1.02, 1.00, 0.45, 0.40, 0.45, 0.40)),  # back on the porch: the turn (the pull goes on)
    ("H8", F_H8, (1.12, 1.06, 0.50, 0.55, 0.50, 0.55)),  # pull, every boy above y 1500 from frame 1 (QA v6 #16)
    ("H9", F_H9, (1.06, 1.10, 0.50, 0.50, 0.50, 0.50) if H9F else   # floor level on her face: slow push
            (1.50, 1.56, 0.30, 0.46, 0.30, 0.46)),                   # fallback (old wide H9): start close on her
]
# v8 H1: her eyes on Beta's photo first (H1a0, 0.4 s), then to the door (H1a), the rise (H1b), the call (H1c)
H1_SEQ = [("S1-H1a0", 0), ("S1-H1a", 12), ("S1-H1b", 20), ("S1-H1c", 27)] if "S1-H1a0" in HAVE else \
         [("S1-H1a", 0), ("S1-H1b", 12), ("S1-H1c", 27)]
H3_SEQ = [("S1-H3a", 62), ("S1-H3b", 69), ("S1-H3c-cm", 81)]          # H3c with its saree matched to H3a (QA v7c #7)
# v8 fall: F1, F12, F2, F23, F3 (knees 3.47 = frame 104, held), F34, F4; the knock and the thud frames unchanged
H4_SEQ = [("S1-H4F1", 92), ("S1-H4F12", 95), ("S1-H4F2", 98), ("S1-H4F23", 101), ("S1-H4F3", 104), ("S1-H4F34", 111),
          ("S1-H4F4", 114)]
H4_SEQ = [(n, at) for n, at in H4_SEQ if n in ("S1-H4F1", "S1-H4F2", "S1-H4F3", "S1-H4F4") or n in HAVE]
H6_SWAP = 6                                          # QA v7c #8: the laugh drawings swap every 6 frames (was 4)
H6_BOB = [(148, 166), (184, F_H7)]                   # laugh 4.95-5.22 and the gap after "hai" 6.16-6.27
H6C_NAME = "S1-H6c2" if "S1-H6c2" in HAVE else "S1-H6c"
# H7: press 2 frames, lift ON the stop (frame 190), one smear, H7c 3 frames, then the empty switch (QA v7c #11: no
# half-faded arm frame)
H7_SEQ = [("S1-H7a", F_H7), ("S1-H7b", F_LIFT), ("S1-H7c", F_LIFT + 5), ("S1-H7-plate", F_LIFT + 8)]
F_H7_SMEAR = F_LIFT + 4
if H9F:
    H9_SEQ = [("S1-H9fa", F_H9), ("S1-H9fb", round(S["hand"] * FPS)), ("S1-H9fc", round(S["hand2"] * FPS))]
else:
    H9_SEQ = [("S1-H9a", F_H9), ("S1-H9b", round(S["hand"] * FPS)), ("S1-H9c", round(S["hand2"] * FPS))]
H9_XF = 3                                            # QA v7c #5: 3-frame mix on the hand swaps (no doubled fingers)
BOY_DX = -150                                        # QA v7c #4: the H8 trio's track, output px (red boy x <= 900)

BOARD_NAMES = ["S1-H1a", "S1-H1b", "S1-H1c", "S1-H2a", "S1-H3a", "S1-H3b", "S1-H3c", "S1-H4F1", "S1-H4F2", "S1-H4F3",
               "S1-H4F4", "S1-H6a", "S1-H6b", "S1-H6c", "S1-H7-plate", "S1-H7a", "S1-H7b", "S1-H7c", "S1-H8-stride",
               "S1-H8-pass", "S1-H9-plate", "S1-H9a", "S1-H9b", "S1-H9c"] + sorted(HAVE)


def sync_sources():
    """Copy any board frame newer than its src7 copy (the H7/H9 hand fixes land under the same names), upscale."""
    SRC.mkdir(exist_ok=True)
    for n in BOARD_NAMES:
        b, s = BOARD / f"{n}.png", SRC / f"{n}.png"
        if not s.exists() or b.stat().st_mtime > s.stat().st_mtime:
            shutil.copy2(b, s)
            print("  refreshed", n)
    for s in sorted(SRC.glob("*.png")):
        if s.name.endswith("-hd.png"):
            continue
        hd = s.with_name(s.stem + "-hd.png")
        if not hd.exists() or s.stat().st_mtime > hd.stat().st_mtime:
            subprocess.run(["zsh", str(ROOT / "scripts/upscale_art.sh"), str(s)], check=True)
    cm = SRC / "S1-H3c-cm-hd.png"
    if not cm.exists() or (SRC / "S1-H3c-hd.png").stat().st_mtime > cm.stat().st_mtime:
        subprocess.run([sys.executable, str(HERE / "saree_match.py")], check=True)
    if H6C_NAME == "S1-H6c2" and not (SRC / "S1-H6c2-m-closed-hd.png").exists():
        print("  WARNING: S1-H6c2 has no ringer mouth pastes yet (mouths_v7.py): H6c plays without lip flap")


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


CACHE = {}


def load(name):
    if name not in CACHE:
        p = SRC / f"{name}-hd.png"
        if not p.exists():
            p = HD_OLD / f"{name}-hd.png"
        CACHE[name] = Image.open(p).convert("RGB")
    return CACHE[name]


def lip(stem, *cap):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(SND / J["files"]["stems"][stem]), "30", *cap],
                         capture_output=True, check=True, text=True).stdout
    return json.loads(out)["states"]


LIP_M = lip("voice-mummy", "--cap", "0.10", "1.12", "1")   # pants before the words (1.14): parted lips only
LIP_B = lip("voice-boy")


def st(states, f):
    return states[f] if f < len(states) else 0


def seq(table, f):
    return [n for n, at in table if at <= f][-1]


# ------------------------------------------------------------------------------------------------ H2: the phone

PH = {}


def phone_setup():
    """Phone A = flat on her lap (S1-H2a, dark-pixel mask in its box); phone B = on its edge on the seat (S1-H2,
    difference to the no-phone patch, dark pixels only). Sprites cut from the hd drawings."""
    L = lambda n: np.asarray(Image.open(SRC / f"{n}.png").convert("RGB"), dtype=int)
    a, h = L("S1-H2a"), np.asarray(Image.open(BOARD.parent / "frames/S1-H2.png").convert("RGB"), dtype=int)
    n = L("S1-H2-nophone")

    def biggest(m):
        lab, k = ndimage.label(m)
        return lab == (1 + np.argmax(ndimage.sum(m, lab, range(1, k + 1))))

    box = np.zeros(a.shape[:2], bool)
    box[560:740, 330:640] = True
    ma = biggest(ndimage.binary_fill_holes(ndimage.binary_closing((a.sum(2) < 170) & box, iterations=4)))
    d = ndimage.binary_fill_holes(ndimage.binary_closing(np.abs(h - n).sum(2) > 40, iterations=3))
    mb = biggest(ndimage.binary_fill_holes(ndimage.binary_closing(d & (h.sum(2) < 230), iterations=4)))
    k = load("S1-H2a").width / a.shape[1]
    for key, m, src in (("A", ma, "S1-H2a"), ("B", mb, "S1-H2")):
        ys, xs = np.where(m)
        x0, x1, y0, y1 = xs.min() - 4, xs.max() + 5, ys.min() - 4, ys.max() + 5
        big = Image.fromarray((m * 255).astype(np.uint8)).resize(load(src).size, Image.BILINEAR)
        X0, Y0, X1, Y1 = [round(v * k) for v in (x0, y0, x1, y1)]
        spr = load(src).crop((X0, Y0, X1, Y1)).convert("RGBA")
        spr.putalpha(big.crop((X0, Y0, X1, Y1)).filter(ImageFilter.GaussianBlur(1.2)))
        PH[key] = (spr, np.array([xs.mean(), ys.mean()]) * k)


def paste_rot(im, spr, centre, ang):
    r = spr.rotate(ang, Image.BICUBIC, expand=True)
    im.paste(r, (round(centre[0] - r.width / 2), round(centre[1] - r.height / 2)), r)


def h2_plate(f):
    if f < 52:
        return load("S1-H2a")
    if f == F_PHONE or f > F_PHONE + 1:
        return load("S1-H2")                           # the approved drawing, phone on the seat
    if not PH:
        phone_setup()
    (sa, ca), (sb, cb) = PH["A"], PH["B"]
    im = load("S1-H2-nophone").copy()
    if f == F_PHONE + 1:                               # one 3 px settle frame (a small bounce on the seat)
        paste_rot(im, sb, cb + np.array([0, -3 * im.width / 941]), 0)
        return im

    def at(ff):                                        # accelerating slide from the lap to the seat (gravity)
        u = ((ff - 51) / (F_PHONE - 51)) ** 2
        c = ca + (cb - ca) * u
        if ff < 55:                                    # flat phone tips over the thigh edge ...
            return sa, c, 22 * (ff - 51) / 3.5
        return sb, c, -23 * (F_PHONE - ff) / (F_PHONE - 54.5)   # ... then on its edge, settling to the seat
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    if f >= 55:                                        # fast frames: a faint trailing ghost half a frame behind
        spr, c, ang = at(f - 0.5)
        paste_rot(layer, spr, c, ang)
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * 0.35)))
    spr, c, ang = at(f)                                # the phone itself, fully opaque
    paste_rot(layer, spr, c, ang)
    im = im.convert("RGBA")
    im.alpha_composite(layer)
    return im.convert("RGB")


# ------------------------------------------------------------------------------------------------ H7: the hand swings out


def h7_plate(f):
    if f == F_H7_SMEAR:                                # the one smeared frame: H7b and H7c blurred together
        a, b = np.asarray(load("S1-H7b"), np.float32), np.asarray(load("S1-H7c"), np.float32)
        m = np.asarray(Image.fromarray((0.5 * a + 0.5 * b).astype(np.uint8)).filter(ImageFilter.BoxBlur(10)), np.float32)
        pl = np.asarray(load("S1-H7-plate"), np.float32)
        diff = (np.abs(a - pl).sum(2) + np.abs(b - pl).sum(2)) > 60
        al = np.asarray(Image.fromarray((ndimage.binary_dilation(diff, iterations=14) * 255).astype(np.uint8))
                        .filter(ImageFilter.GaussianBlur(8)), np.float32)[..., None] / 255
        sharp = 0.35 * a + 0.65 * b
        out = pl * (1 - al) + (0.5 * m + 0.5 * sharp) * al
        return Image.fromarray(out.clip(0, 255).astype(np.uint8))
    return load(seq(H7_SEQ, f))


# ------------------------------------------------------------------------------------------------ H8: boys and moth

def boys_setup():
    """Each boy: two whole drawings of the run (S1-H8-stride, S1-H8-pass, both drawn on H8-clean), cut out with the
    drawer's labelled masks (1 = smallest, last; 2 = middle; 3 = ringer, first), feet anchored."""
    ma = np.asarray(Image.open(PRJ / "art/hook-v2/frames2/H8-stride-final-mask.png"))
    mb = np.asarray(Image.open(PRJ / "art/hook-v2/frames2/H8-pass-comp-mask.png"))
    pa, pb = load("S1-H8-stride"), load("S1-H8-pass")
    pw, ph = pa.size
    ma = np.asarray(Image.fromarray(ma).resize((pw, ph), Image.NEAREST))
    mb = np.asarray(Image.fromarray(mb).resize((pw, ph), Image.NEAREST))

    def cut(plate, m, k):
        sel = (m == k)
        ys, xs = np.where(sel)
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        a = Image.fromarray((sel[y0:y1, x0:x1] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
        rgba = plate.crop((x0, y0, x1, y1)).convert("RGBA")
        rgba.putalpha(a)
        return rgba, np.array([x0, y0]), (x0, x1, y0, y1)

    vp = np.array([0.935 * pw, 0.495 * ph])           # the lane's far end
    boys = []
    for k, d0, period, off in ((1, 10.0, 3, 0), (2, 10.2, 4, 2), (3, 12.0, 4, 1)):
        ia, ta, (x0, x1, y0, y1) = cut(pa, ma, k)
        ib, tb, _ = cut(pb, mb, k)
        foot = np.array([(x0 + x1) / 2, y1 - 0.06 * (y1 - y0)])
        boys.append(dict(poses=[(ia, ta - foot), (ib, tb - foot)], foot=foot, d0=d0, period=period, off=off))
    return boys, vp


BOYS, VP = None, None
T_RUN0 = (F_H8 - SOFT / 2) / FPS                   # the drawn positions at the start of the soft cut
V_RUN = 5.0                                        # metres per second (depths d0 in metres)


def h8_plate(t):
    global BOYS, VP
    if BOYS is None:
        BOYS, VP = boys_setup()
    im = load("H8-clean").copy()
    dxp = BOY_DX * (im.width / 1.09) / W                      # output px to plate px at the shot's mean zoom
    dt = max(0.0, t - T_RUN0)
    fr = round(dt * FPS)
    for b in sorted(BOYS, key=lambda b: -b["d0"]):            # far first
        s = b["d0"] / (b["d0"] + V_RUN * dt)
        p = VP + (b["foot"] - VP) * s
        img, off = b["poses"][((fr + b["off"]) // b["period"]) % 2]
        sw, sh = img.size
        spr = img.resize((max(1, round(sw * s)), max(1, round(sh * s))), Image.LANCZOS)
        x, y = p + off * s
        im.paste(spr, (round(x + dxp), round(y)), spr)
    return im


def lamp_pos(name):
    a = np.asarray(load(name).convert("L"), dtype=np.float32)
    top = a[: int(a.shape[0] * 0.45)]
    sm = np.asarray(Image.fromarray(top.astype(np.uint8)).filter(ImageFilter.GaussianBlur(12)), dtype=np.float32)
    y, x = np.unravel_index(np.argmax(sm), sm.shape)
    return x, y


LAMPS = {}


def moth(im, name, t, seed):
    """A small pale moth fluttering around the porch lamp (never looped: sum of incommensurate sines)."""
    if name not in LAMPS:
        LAMPS[name] = lamp_pos(name)
    lx, ly = LAMPS[name]
    r = im.width * 0.045
    x = lx + r * (0.9 * math.sin(2.3 * t + seed) + 0.5 * math.sin(5.1 * t + 2 * seed) + 0.2 * math.sin(13.7 * t))
    y = ly + r * 0.7 * (0.8 * math.cos(1.9 * t + seed) + 0.5 * math.sin(4.3 * t + seed) + 0.25 * math.sin(11.3 * t))
    flap = abs(math.sin(t * 2 * math.pi * 9))
    sz = im.width / 1440 * 5
    d = ImageDraw.Draw(im, "RGBA")
    d.ellipse((x - sz * (0.6 + 0.8 * flap), y - sz * 0.5, x + sz * (0.6 + 0.8 * flap), y + sz * 0.5), fill=(236, 226, 196, 200))
    return im


# ------------------------------------------------------------------------------------------------ H9

def h9_plate(f):
    for (na, _), (nb, at) in zip(H9_SEQ, H9_SEQ[1:]):
        if at - H9_XF / 2 <= f < at + H9_XF / 2:
            u = ease((f - (at - H9_XF / 2) + 0.5) / H9_XF)
            return Image.blend(load(na), load(nb), u)
    return load(seq(H9_SEQ, f))


# ------------------------------------------------------------------------------------------------ frames

def h6_base(f):
    """H6a / H6b laugh bob in the laugh windows, swapped every H6_SWAP frames. With S1-H6r1/r2 (the ringer laughing
    with his body) the laugh windows cycle a > r1 > b > r2 so the ringer is never frozen; during his words the bob
    keeps H6a/H6b (his mouth is pasted from the lip flap) with r1/r2 on his open-mouth frames."""
    body = {"S1-H6r1", "S1-H6r2"} <= HAVE
    for a, b in H6_BOB:
        if a <= f < b:
            k = (f - a) // H6_SWAP
            if body:
                return ["S1-H6r1", "S1-H6b", "S1-H6r2", "S1-H6a"][k % 4]
            return "S1-H6b" if k % 2 == 0 else "S1-H6a"
    if body and st(LIP_B, f) >= 2:
        return "S1-H6r1" if (f // H6_SWAP) % 2 == 0 else "S1-H6r2"
    return "S1-H6a"


def plate_for(sid, f):
    t = f / FPS
    if sid == "H1":
        n = seq(H1_SEQ, f)
        if n == "S1-H1c":
            s = st(LIP_M, f)
            if f < round(1.12 * FPS):                  # her pants (to 1.12): lips parted, never shut (QA v6 #2)
                s = max(s, 1)
            return load({0: "S1-H1c-m-closed", 1: "S1-H1c-m-parted"}.get(s, "S1-H1c"))
        return load(n)
    if sid == "H2":
        return h2_plate(f)
    if sid == "H3":
        return load(seq(H3_SEQ, f))
    if sid == "H4":
        return load(seq(H4_SEQ, f))
    if sid == "H5":
        return load("S1-H5")
    if sid in ("H6", "H6C"):
        base = h6_base(f) if sid == "H6" else H6C_NAME
        s = st(LIP_B, f)
        if base.startswith("S1-H6r"):                  # the ringer's body laugh: his drawn laughing mouth, no paste
            return moth(load(base).copy(), "S1-H6a", t, 1.0)
        name = {0: f"{base}-m-closed", 1: f"{base}-m-half"}.get(s, base)
        return moth(load(name).copy(), "S1-H6a", t, 1.0)
    if sid == "H7":
        return h7_plate(f)
    if sid == "H8":
        return moth(h8_plate(t), "H8-clean", t, 2.0)
    if sid == "H9":
        return h9_plate(f)
    raise KeyError(sid)


def view(im, z, fx, fy, dx=0.0, dy=0.0):
    iw, ih = im.size
    cw = iw / z
    ch = cw * H / W
    if ch > ih:
        ch = ih
        cw = ch * W / H
    x = min(max(fx * iw - cw / 2 + dx * cw / W, 0), iw - cw)
    y = min(max(fy * ih - ch / 2 + dy * ch / H, 0), ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))


def shot_index(f):
    return max(i for i, s in enumerate(SHOTS) if s[1] <= f)


def cam(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = SHOTS[i]
    f1 = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else NF
    if sid == "H8":
        u = ease((f - (f0 - SOFT / 2) + 6) / (f1 - (f0 - SOFT / 2) + 12))
    elif sid == "H4":
        u = ((f - f0 + 1) / (f1 - f0)) ** 2                          # accelerating with the fall, never stops
    elif sid == "H9":
        u = (f - f0) / (NF - f0)                                      # constant 1%/s, on through the dissolve
    else:
        u = ease((f - f0 + 6) / (f1 - f0 + 12))                       # moves straddle the cut: in motion on both sides
    z, fx, fy = z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u
    dy = 0.0
    if sid == "H5":                                                   # the impact: a short decaying jolt
        k = f - f0
        if k < 5:
            dy = 9 * (0.45 ** k) * (1 if k % 2 == 0 else -1)
            z += 0.01 * 0.45 ** k
    return z, fx, fy, dy


def render_shot(i, f):
    z, fx, fy, dy = cam(i, f)
    sid = SHOTS[i][0]
    im = view(plate_for(sid, f), z, fx, fy, 0.0, dy)
    if sid == "H9" and f >= F_FADE:                                   # fade to black, 0.4 s (sound fades with it)
        im = Image.blend(im, Image.new("RGB", im.size), ease((f - F_FADE + 1) / (NF - F_FADE)))
    return im


def frame(f):
    i = shot_index(f)
    sid = SHOTS[i][0]
    im = render_shot(i, f)
    if sid == "H8" and f < F_H8 + SOFT / 2:                           # the one soft cut: H7 > H8, 4 frames
        u = (f - (F_H8 - SOFT / 2) + 0.5) / SOFT
        im = Image.blend(render_shot(i - 1, f), im, ease(u))
    elif sid == "H6C" and f >= F_H8 - SOFT / 2:
        u = (f - (F_H8 - SOFT / 2) + 0.5) / SOFT
        im = Image.blend(im, render_shot(i + 1, f), ease(u))
    return im


def main():
    args = sys.argv[1:]
    name = args[0] if args else "hook-test"
    sync_sources()
    if "--frames" in args:
        fr = [int(x) for x in args[args.index("--frames") + 1].split(",")]
        (HERE / "work").mkdir(exist_ok=True)
        for f in fr:
            frame(f).save(HERE / "work" / f"{name}-f{f:03d}.png")
        return
    dst = HERE / f"{name}.mp4"
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  thud {F_THUD}  phone {F_PHONE}  H7 {F_H7}  lift {F_LIFT}  H8 {F_H8}  H6c {F_H6C}  H9 {F_H9}  fade {F_FADE}  audio {AUDIO.name}")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{LEN:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(NF):
        ff.stdin.write(frame(f).tobytes())
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
