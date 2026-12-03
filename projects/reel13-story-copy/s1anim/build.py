#!/usr/bin/env python3
"""Reel 13 Scene 1, step 2 build: approved plates on the approved audio (media/s1/S1-mix.wav), camera moves,
soft dissolves, the agents' drawn motion (shots/<id>/seq.json) swapped in per frame, and the motion design
overlays from ../motionfx.py (rain, drops, fans, window light, dust, micro drift; FX table below). Shots without a seq.json fall back to their plates (a/b crossfaded).
Usage: python3 projects/reel13-story-copy/s1anim/build.py [name]   (writes s1anim/out/<name>.mp4)"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionfx as mfx  # noqa: E402  (motion design overlays, shared with Scene 3)

HERE = Path(__file__).parent
PRJ = HERE.parent
ROOT = PRJ.parents[1]
T = json.load(open(HERE / "timing-s1.json"))
SHOTS, TOTAL = T["shots"], T["total"]
FPS, W, H = 30, 1080, 1920
AUDIO = ROOT / T["audio"]
BOARD = PRJ / "board/frames"
SHOTDIR, HD = HERE / "shots", HERE / "hd"
FADE_END = 0.5

# id: zoom start, zoom end, focus x, focus y, dissolve frames INTO this shot (0 = hard cut)
MOVE = {
    "01": (1.00, 1.05, 0.50, 0.45, 0),
    "02": (1.00, 1.04, 0.45, 0.42, 3),
    "03": (1.00, 1.06, 0.45, 0.40, 0),
    "04": (1.00, 1.05, 0.55, 0.40, 0),
    "05": (1.00, 1.03, 0.45, 0.42, 3),
    "06": (1.00, 1.06, 0.50, 0.50, 0),
    "07": (1.05, 1.00, 0.45, 0.50, 6),
}
# plate fallback when a shot has no seq.json: (plate, time it takes over, crossfade s)
PLATES = {
    "01": [("S1-01a", 0.0, 0), ("S1-01b", 0.95, 0.5)],
    "05": [("S1-05a", 15.47, 0), ("S1-05b", 17.6, 0.4)],
}
# motion design overlays per shot (motionfx.py, plate space, fractions of the frame). Glass boxes = Scene 1 v4's rain
# boxes (the mask keeps only bright glass inside them); fans turn; cloud light drifts from the windows; dust in the
# window light; micro drift on the emotional closes (03 his lines, 06 the fingers on the burnt food).
FX = {
    "01": mfx.Shot(seed=11, light=0.07, light_side="topleft", glass_light=0),
    "02": mfx.Shot(seed=12, glass=[(0.0, 0.02, 0.30, 0.48)], fans=[mfx.Fan((0.66, 0.105), 0.28, phase=0.4)],
                   motes=[(0.08, 0.14, 0.50, 0.42)], n_motes=14),
    "03": mfx.Shot(seed=13, glass=[(0.0, 0.0, 0.52, 0.40)], drop_size=1.5, motes=[(0.0, 0.05, 0.55, 0.42)],
                   n_motes=16, drift=3.0),
    "04": mfx.Shot(seed=14, glass=[(0.0, 0.0, 0.20, 0.30)], fans=[mfx.Fan((0.645, 0.10), 0.25, phase=1.1)]),
    "05": mfx.Shot(seed=15, glass=[(0.0, 0.02, 0.20, 0.50), (0.25, 0.20, 0.33, 0.42)],
                   fans=[mfx.Fan((0.667, 0.10), 0.27, phase=2.0, root=0.3, cut_hub=True,   # fix 1: offset brackets, ellipse below the disc
                                 cut=[[(958 / 1440, 287 / 2559), (985 / 1440, 294 / 2559), (1010 / 1440, 296 / 2559),
                                       (1035 / 1440, 293 / 2559), (1056 / 1440, 283 / 2559), (1064 / 1440, 314 / 2559),
                                       (952 / 1440, 314 / 2559)]])], motes=[(0.05, 0.14, 0.45, 0.40)], n_motes=12),
    "06": mfx.Shot(seed=16, light=0.07, light_side="topleft", glass_light=0, drift=2.5),
    "07": mfx.Shot(seed=17, glass=[(0.0, 0.15, 0.18, 0.50), (0.25, 0.25, 0.38, 0.50)],
                   fans=[mfx.Fan((0.66, 0.095), 0.24, phase=0.7)], motes=[(0.05, 0.18, 0.42, 0.45)], n_motes=10),
}


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def upscale(src):
    out = HD / src.parent.name / (src.stem + "-hd.png")
    if out.exists() and out.stat().st_mtime >= src.stat().st_mtime:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.parent / src.name
    tmp.write_bytes(src.read_bytes())
    for _ in range(3):
        subprocess.run(["zsh", str(ROOT / "scripts/upscale_art.sh"), str(tmp)], capture_output=True)
        if out.exists():
            break
    tmp.unlink(missing_ok=True)
    if not out.exists():
        raise SystemExit(f"upscale failed: {src}")
    return out


CACHE = {}


def load(path):
    if path not in CACHE:
        if len(CACHE) > 80:
            CACHE.clear()
        CACHE[path] = Image.open(path).convert("RGB")
    return CACHE[path]


def view(im, z, fx, fy):
    iw, ih = im.size
    cw, ch = iw / z, ih / z
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))


def seqs():
    out = {}
    for s in SHOTS:
        f = SHOTDIR / s["id"] / "seq.json"
        if f.exists():
            out[s["id"]] = [(upscale(SHOTDIR / s["id"] / e["img"]), e["from"]) for e in sorted(json.load(open(f)), key=lambda e: e["from"])]
    return out


SEQ = {}
PLATE_HD = {}


def base(s, t):
    sid = s["id"]
    if sid in SEQ:
        cur = [p for p, at in SEQ[sid] if at <= t + 0.5 / FPS] or [SEQ[sid][0][0]]
        return load(cur[-1])
    poses = PLATES.get(sid, [(s["plates"][0], s["start"], 0)])
    im = load(PLATE_HD[poses[0][0]])
    for name, at, x in poses[1:]:
        if t >= at:
            nxt = load(PLATE_HD[name])
            im = nxt if not x else Image.blend(im, nxt, ease((t - at) / x))
    return im


def render(s, t):
    """One frame of shot s at scene time t: drawing -> motion design overlays (plate space) -> camera."""
    z0, z1, fx, fy, _ = MOVE[s["id"]]
    a, b = s["start"] - 0.2, s["end"] + 0.2
    z = z0 + (z1 - z0) * ease((t - a) / (b - a))
    fxs = FX.get(s["id"])
    im = base(s, t)
    if fxs is None:
        return view(im, z, fx, fy)
    im = fxs.apply(im, t - s["start"], rain_t=t)
    if fxs.drift:                                   # handheld micro drift needs a little room: +1% zoom
        z += 0.01
        dx, dy = fxs.drift_at(t)
        fx, fy = fx + dx / (W * z), fy + dy / (H * z)
    return view(im, z, fx, fy)


def main():
    global SEQ
    name = sys.argv[1] if len(sys.argv) > 1 else "s1-step2"
    for s in SHOTS:
        for p in s["plates"]:
            PLATE_HD[p] = upscale(BOARD / f"{p}.png")
    SEQ = seqs()
    print("drawn shots:", sorted(SEQ))
    (HERE / "out").mkdir(exist_ok=True)
    dst = HERE / "out" / f"{name}.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(round(TOTAL * FPS)):
        t = f / FPS
        i = max(j for j, s in enumerate(SHOTS) if s["start"] <= t or j == 0)
        s = SHOTS[i]
        frame = render(s, t)
        if i + 1 < len(SHOTS):
            nx = SHOTS[i + 1]
            d = MOVE[nx["id"]][4] / FPS
            if d and t > nx["start"] - d / 2:
                frame = Image.blend(frame, render(nx, t), ease((t - (nx["start"] - d / 2)) / d))
        if i > 0:
            d = MOVE[s["id"]][4] / FPS
            if d and t < s["start"] + d / 2:
                frame = Image.blend(render(SHOTS[i - 1], t), frame, ease((t - (s["start"] - d / 2)) / d))
        if t > TOTAL - FADE_END:
            frame = Image.blend(frame, Image.new("RGB", (W, H)), ease((t - (TOTAL - FADE_END)) / FADE_END))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
