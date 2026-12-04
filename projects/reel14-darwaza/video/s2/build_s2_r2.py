#!/usr/bin/env python3
"""Reel 14 Darwaza, scene 2 r2 (FIX-HOOK-S2-R2-BRIEF.md, 2026-12-04): a copy of build_s2.py (r1, left untouched).
r2: shot 1 = SIDE view S2-01e 0, HARD CUT S2-01f 24, push 1.00 > 1.04 toward the door (crop pinned left); frames 0-14
open out of the hook's warm-white bloom (from the door) and grade bright > normal over 0.5 s; 02a > 02b a HARD CUT on
"Ungli" (117). Audio sound/s2/scene2-r2.wav (mix_s2_r2.py).
r1 docstring follows:
Reel 14 Darwaza, scene 2 rough r1 (BUILD-S2-BRIEF.md, 2026-12-04): 7.40 s, 222 frames at 30 fps, same method as
video/hook/build_short.py. Plan: director/PLAN-scene2.md. Audio: sound/s2/scene2-r1.wav (mix_s2.py).

Timeline (frames): shot 1 S2-01c 0, 4-frame dissolve to S2-01d 24 (22-25) | HARD CUT on her pull (latch) 54:
shot 2 S2-02a, 3-frame dissolve to S2-02b 117 (116-118) | HARD CUT on "hatao" 135: shot 3 S2-03a, HARD CUT S2-03b 144
(the bell dies on this frame), 4-frame dissolve to S2-03-plate 152 (150-153) | 4-frame dissolve 3>4 (160-163):
shot 4 S2-04 (= S0-schoolshoes) 162-221. Every shot an eased push that never stops.

Usage: .venv-parler/bin/python projects/reel14-darwaza/video/s2/build_s2.py <name> [--frames a,b,c]
   writes video/s2/<name>.mp4 (never overwrites), or with --frames only PNG stills into work/<name>-fNNN.png
"""
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
BOARD = PRJ / "board/frames"
SRC = HERE / "src"
AUDIO = PRJ / "sound/s2/scene2-r2.wav"
FPS, W, H = 30, 1080, 1920
NF = 222

# id, first frame, camera (z0, z1, fx0, fy0, fx1, fy1): push toward the subject
SHOTS = [
    ("S1", 0, (1.00, 1.04, 0.20, 0.46, 0.20, 0.46)),     # r2: toward the door (crop pinned left), side view
    ("S2", 54, (1.00, 1.05, 0.56, 0.38, 0.56, 0.36)),    # on Beta at the switch
    ("S3", 135, (1.00, 1.06, 0.50, 0.42, 0.50, 0.42)),   # the switch insert
    ("S4", 162, (1.00, 1.06, 0.55, 0.58, 0.55, 0.58)),   # the kicked-off shoes, slow, to the end
]
# drawings per shot: (name, first frame, dissolve frames into it, centred on the first frame; 0 = cut)
SEQ = {
    "S1": [("S2-01e", 0, 0), ("S2-01f", 24, 0)],                  # r2: hard cut
    "S2": [("S2-02a", 54, 0), ("S2-02b", 117, 0)],                # r2: hard cut on "Ungli"
    "S3": [("S2-03a", 135, 0), ("S2-03b", 144, 0), ("S2-03-plate", 152, 4)],
    "S4": [("S2-04", 162, 0)],
}
SHOT_DISSOLVE = {"S4": 4}           # 3>4: 4-frame dissolve centred on 162; the other cuts are hard
NAMES = ["S2-01e", "S2-01f", "S2-02a", "S2-02b", "S2-03a", "S2-03b", "S2-03-plate", "S2-04"]


def sync_sources():
    """Copy any approved board frame newer than its src copy (S2-04 = S0-schoolshoes), upscale to <name>-hd.png."""
    SRC.mkdir(exist_ok=True)
    for n in NAMES:
        b, s = BOARD / f"{n}.png", SRC / f"{n}.png"
        if not s.exists() or b.stat().st_mtime > s.stat().st_mtime:
            shutil.copy2(b, s)
            print("  refreshed", n)
        hd = SRC / f"{n}-hd.png"
        if not hd.exists() or s.stat().st_mtime > hd.stat().st_mtime:
            subprocess.run(["zsh", str(ROOT / "scripts/upscale_art.sh"), str(s)], check=True)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


CACHE = {}


def load(name):
    if name not in CACHE:
        CACHE[name] = np.asarray(Image.open(SRC / f"{name}-hd.png").convert("RGB"), np.float32)
    return CACHE[name]


def view(arr, z, fx, fy):
    im = Image.fromarray(arr.astype(np.uint8))
    iw, ih = im.size
    cw = iw / z
    ch = cw * H / W
    if ch > ih:
        ch = ih
        cw = ch * W / H
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch)), np.float32)


def shot_index(f):
    return max(i for i, s in enumerate(SHOTS) if s[1] <= f)


def cam(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = SHOTS[i]
    f1 = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else NF
    u = ease((f - f0 + 6) / (f1 - f0 + 12))                        # already moving on the first frame, never stops
    return z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u


def plate(sid, f):
    """The drawing (with in-shot dissolves) for shot sid at frame f, before the camera."""
    seq = SEQ[sid]
    k = max(j for j, s in enumerate(seq) if s[1] - seq[j][2] // 2 <= f) if f >= seq[0][1] else 0
    name, at, n = seq[k]
    if n and f < at - n // 2 + n:                                  # inside the dissolve into this drawing
        a = (f - (at - n // 2) + 1) / (n + 1)
        return load(seq[k - 1][0]) * (1 - a) + load(name) * a
    return load(name)


def render_shot(i, f):
    sid = SHOTS[i][0]
    z, fx, fy = cam(i, f)
    return view(plate(sid, f), z, fx, fy)


def frame(f):
    i = shot_index(f)
    if i + 1 < len(SHOTS):                                         # a dissolve into the next shot that starts early
        nid, nf0 = SHOTS[i + 1][0], SHOTS[i + 1][1]
        n = SHOT_DISSOLVE.get(nid, 0)
        if n and f >= nf0 - n // 2:
            a = (f - (nf0 - n // 2) + 1) / (n + 1)
            return render_shot(i, f) * (1 - a) + render_shot(i + 1, f) * a
    if i > 0:
        sid, f0 = SHOTS[i][0], SHOTS[i][1]
        n = SHOT_DISSOLVE.get(sid, 0)
        if n and f < f0 - n // 2 + n:
            a = (f - (f0 - n // 2) + 1) / (n + 1)
            return render_shot(i - 1, f) * (1 - a) + render_shot(i, f) * a
    return render_shot(i, f)


OPEN_N, GRADE_N = 10, 15


def opening(a, f):
    """r2: frames 0-14 open out of the hook's warm-white bloom (from the door) and grade bright > normal."""
    if f >= GRADE_N:
        return a
    g = 1 - ease(f / (GRADE_N - 1))
    a = a * (1 + 0.22 * g) + 18 * g                                   # bright, lifted, warm
    a = a * np.array([1 + 0.04 * g, 1.0, 1 - 0.06 * g], np.float32)
    if f < OPEN_N:
        v = 1 - ease((f + 1) / OPEN_N)                                 # 0.88 white on frame 0, gone by frame 10
        z, fx, fy = cam(0, f)
        cw = 1440 / z; ch = cw * H / W; sc = W / cw
        y0 = min(max(fy * 2559 - ch / 2, 0), 2559 - ch)
        cx, cy = 352 * sc, (1729 - y0) * sc                            # the foot of the door in 01e, output px
        r = 300 + 2400 * v ** 1.3
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        m = np.exp(-(((xx - cx) ** 2 + ((yy - cy) * 0.8) ** 2) / (r * r)))
        amt = np.maximum(0.95 * v * m, 0.88 * v ** 1.5)[..., None]
        a = a * (1 - amt) + np.array([255, 247, 232], np.float32) * amt
    return a


def out(f):
    return Image.fromarray(np.clip(opening(frame(f), f) + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "scene2-test"
    sync_sources()
    if "--frames" in args:
        fr = [int(x) for x in args[args.index("--frames") + 1].split(",")]
        (HERE / "work").mkdir(exist_ok=True)
        for f in fr:
            out(f).save(HERE / "work" / f"{name}-f{f:03d}.png")
        return
    dst = HERE / f"{name}.mp4"
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  audio {AUDIO.name}")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{NF / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(NF):
        ff.stdin.write(out(f).tobytes())
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
