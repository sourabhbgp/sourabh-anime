#!/usr/bin/env python3
"""Reel 14 Darwaza, scene 1 hook: approved board frames (hd/) on the approved audio (sound/hook/hook-final.wav),
reel 13's method (plates, camera push/pull per shot, whole drawings swapped per frame, ffmpeg pipe).

Every cut time comes from sound/hook/hook-final.json (re-read at each render): the thud = the hard cut into H5, the
bell stop = the finger lift in H7 (cut from H6 three frames before it), H8 starts 0.8 s after the stop, the last 1.0 s
is the dissolve into the scene 2 placeholder (H8's clean plate in a bright afternoon grade). Lip flap from the voice
stems (scripts/lipflap.py). Mouth drawings: mouths.py; H8 clean plate and boys: prep_h8.py; all upscaled into hd/.

Usage: .venv-parler/bin/python projects/reel14-darwaza/video/hook/build.py <name> [--frames a,b,c]
   writes video/hook/<name>.mp4 (never overwrites), or with --frames only PNG stills into work/<name>-fNNN.png
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
SND = PRJ / "sound/hook"
HD = HERE / "hd"
FPS, W, H = 30, 1080, 1920

J = json.load(open(SND / "hook-final.json"))
AUDIO = SND / J["files"]["mix"]
S = J["sounds"]
LEN = J["length_s"]
NF = math.ceil(LEN * FPS)
F_THUD = round(S["thud"] * FPS)                 # H5 starts ON the thud (4.000 -> 120)
F_LIFT = int(S["stop"] * FPS + 1e-6)            # first frame with the finger off (bell dead at stop)
F_H7 = F_LIFT - 3                               # cut on action, 3 frames before the lift
F_H8 = round((S["stop"] + 0.80) * FPS)          # H7 is 0.8 s (plan)
F_DIS = round((LEN - 1.0) * FPS)                # last 1.0 s: dissolve into scene 2 (placeholder)
SOFT = 6                                        # H7 > H8 soft cut, frames
assert F_THUD == 120, F_THUD

# shot table: id, first frame, camera (z0, z1, fx0, fy0, fx1, fy1) over the shot
SHOTS = [
    ("H1", 0, (1.00, 1.05, 0.47, 0.36, 0.47, 0.36)),     # push in 3%/s into her urgency; holds her face through
                                                         # "aa rahi" (Whisper 1.16-1.68), cut on "hoon"
    ("H2", 51, (1.05, 1.07, 0.50, 0.56, 0.50, 0.50)),    # 0.3 s insert: hand pushes, phone drops (1.72)
    ("H3a", 60, (1.36, 1.38, 0.66, 0.64, 0.66, 0.64)),   # step 1: the lifting heel (same drawing, closer)
    ("H3b", 78, (1.06, 1.08, 0.44, 0.62, 0.44, 0.62)),   # step 2: the toe catches the runner (cut 3 f before)
    ("H4", 96, (1.00, 1.045, 0.45, 0.55, 0.36, 0.62)),   # the fall, 3 whole drawings; camera follows her, accelerating
    ("H5", F_THUD, (1.00, 1.012, 0.42, 0.52, 0.42, 0.52)),
    ("H6", 147, (1.05, 1.00, 0.45, 0.40, 0.45, 0.40)),   # slight pull
    ("H7", F_H7, (1.00, 1.012, 0.50, 0.45, 0.50, 0.45)),
    ("H8", F_H8, (1.55, 1.00, 0.15, 0.41, 0.50, 0.50)),  # the one big move: leave her alone
]
FALL = [("S1-H4", 96), ("S1-H4ab", 104), ("S1-H4b", 109), ("S1-H4bc", 113), ("S1-H4c", 117)]   # 8,5,4,4,3 frames: a fall accelerates


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def ease_out(u):
    u = min(1.0, max(0.0, u))
    return 1 - (1 - u) ** 3


CACHE = {}


def load(name):
    if name not in CACHE:
        CACHE[name] = Image.open(HD / f"{name}-hd.png").convert("RGB")
    return CACHE[name]


def lip(stem, *cap):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(SND / J["files"]["stems"][stem]), "30", *cap],
                         capture_output=True, check=True, text=True).stdout
    return json.loads(out)["states"]


LIP_M = lip("voice-mummy", "--cap", "0.10", "1.12", "1")   # grunt and pants before the words (1.14): small breath shapes only
LIP_B = lip("voice-boy")


def st(states, f):
    return states[f] if f < len(states) else 0


# ------------------------------------------------------------------------------------------------ H8: boys and moth

def cut(plate, m, k, sx):
    sel = (m == k)
    ys, xs = np.where(sel)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    a = Image.fromarray((sel[y0:y1, x0:x1] * 255).astype(np.uint8))
    a = a.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.0))   # cut on the dark outline: no road halo
    rgba = plate.crop((x0, y0, x1, y1)).convert("RGBA")
    rgba.putalpha(a)
    return rgba, np.array([x0, y0]), (x0, x1, y0, y1)


def boys_setup():
    """Each boy: two whole drawings of the run (pose A = the approved H8 stride, pose B = the passing pose,
    run/H8-run-pass.png aligned to H8), both placed in plate coordinates so the head stays where it is drawn."""
    plate, pplate = load("S1-H8"), load("H8-run-pass")
    pw, ph = plate.size
    ma = np.asarray(Image.open(HERE / "drawings/H8-boys-mask.png").resize(plate.size, Image.NEAREST))
    mb = np.asarray(Image.open(HERE / "drawings/H8-boys-mask-pass.png").resize(plate.size, Image.NEAREST))
    sx = pw / 941
    vp = np.array([0.935 * pw, 0.495 * ph])     # the lane's far end
    boys = []
    # C (smallest, last, quick short steps), B, A (ringer, first); period in frames per drawing, frame offset
    for k, d0, period, off in ((1, 10.0, 3, 0), (2, 10.2, 4, 2), (3, 12.0, 4, 1)):
        ia, ta, (x0, x1, y0, y1) = cut(plate, ma, k, sx)
        ib, tb, _ = cut(pplate, mb, k, sx)
        foot = np.array([(x0 + x1) / 2, y1 - 0.06 * (y1 - y0)])
        boys.append(dict(poses=[(ia, ta - foot), (ib, tb - foot)], foot=foot, d0=d0, period=period, off=off))
    return boys, vp


BOYS, VP = None, None
T_RUN0 = F_H8 / FPS - SOFT / 2 / FPS          # the drawn positions at the start of the soft cut
V_RUN = 5.0                                    # running speed, metres per second (depths d0 in metres)


def h8_plate(t):
    global BOYS, VP
    if BOYS is None:
        BOYS, VP = boys_setup()
    im = load("H8-clean").copy()
    dt = max(0.0, t - T_RUN0)
    fr = round(dt * FPS)
    for b in sorted(BOYS, key=lambda b: -b["d0"]):            # far first
        s = b["d0"] / (b["d0"] + V_RUN * dt)
        p = VP + (b["foot"] - VP) * s
        img, off = b["poses"][((fr + b["off"]) // b["period"]) % 2]     # stride / passing, every 3 to 4 frames
        sw, sh = img.size
        spr = img.resize((max(1, round(sw * s)), max(1, round(sh * s))), Image.LANCZOS)
        x, y = p + off * s
        im.paste(spr, (round(x), round(y)), spr)
    return im


def lamp_pos(name):
    a = np.asarray(load(name).convert("L"), dtype=np.float32)
    top = a[: int(a.shape[0] * 0.45)]
    sm = np.asarray(Image.fromarray(top.astype(np.uint8)).filter(ImageFilter.GaussianBlur(12)), dtype=np.float32)
    y, x = np.unravel_index(np.argmax(sm), sm.shape)
    return x, y


LAMPS = {}


def moth(im, name, t, seed):
    """A small pale moth fluttering around the porch lamp (alive, never looped: sum of incommensurate sines)."""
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


# ------------------------------------------------------------------------------------------------ frames

def plate_for(sid, f):
    t = f / FPS
    if sid == "H1":
        s = st(LIP_M, f)
        return load({0: "H1-m-closed", 1: "S1-H1", 2: "S1-H1", 3: "H1-m-aa"}[s])
    if sid == "H2":
        return load("S1-H2")
    if sid in ("H3a", "H3b"):
        return load("S1-H3")
    if sid == "H4":
        return load([n for n, at in FALL if at <= f][-1])
    if sid == "H5":
        return load("S1-H5")
    if sid == "H6":
        s = st(LIP_B, f)
        return moth(load({0: "H6-m-closed", 1: "H6-m-half", 2: "S1-H6", 3: "S1-H6"}[s]).copy(), "S1-H6", t, 1.0)
    if sid == "H7":
        return load("H7-press" if f < F_LIFT else "S1-H7")
    if sid == "H8":
        im = moth(h8_plate(t), "S1-H8", t, 2.0)
        if f >= F_DIS:
            im = Image.blend(im, load("H8-afternoon").resize(im.size), ease((f - F_DIS + 1) / (NF - F_DIS)))
        return im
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


def render_shot(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = SHOTS[i]
    f1 = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else NF
    if sid == "H8":
        u = ease((f - (f0 - SOFT / 2) + 8) / (NF - (f0 - SOFT / 2) + 8))   # the pull: in motion at the soft cut, eases out at the very end
    elif sid == "H4":
        u = ((f - f0 + 1) / (f1 - f0)) ** 2                                # accelerating with the fall
    else:
        u = ease((f - f0 + 6) / (f1 - f0 + 12))                           # moves straddle the cut: in motion on both sides
    z, fx, fy = z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u
    dx = dy = 0.0
    if sid == "H5":                                                       # the impact: a short decaying camera jolt
        k = f - f0
        if k < 5:
            dy = 9 * (0.45 ** k) * (1 if k % 2 == 0 else -1)
            z += 0.01
    return view(plate_for(sid, f), z, fx, fy, dx, dy)


def frame(f):
    i = shot_index(f)
    im = render_shot(i, f)
    sid = SHOTS[i][0]
    # the one soft cut: H7 > H8, 6 frames centred on H8's start
    if sid == "H8" and f < SHOTS[i][1] + SOFT / 2:
        u = (f - (SHOTS[i][1] - SOFT / 2) + 0.5) / SOFT
        im = Image.blend(render_shot(i - 1, f), im, ease(u))
    elif sid == "H7" and f >= F_H8 - SOFT / 2:
        u = (f - (F_H8 - SOFT / 2) + 0.5) / SOFT
        im = Image.blend(im, render_shot(i + 1, f), ease(u))
    return im


def main():
    args = sys.argv[1:]
    name = args[0] if args else "hook-test"
    if "--frames" in args:
        fr = [int(x) for x in args[args.index("--frames") + 1].split(",")]
        (HERE / "work").mkdir(exist_ok=True)
        for f in fr:
            frame(f).save(HERE / "work" / f"{name}-f{f:03d}.png")
        return
    dst = HERE / f"{name}.mp4"
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  thud {F_THUD}  lift {F_LIFT}  H7 {F_H7}  H8 {F_H8}  dissolve {F_DIS}  audio {AUDIO.name}")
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
