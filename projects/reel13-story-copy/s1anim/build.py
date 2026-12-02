#!/usr/bin/env python3
"""Reel 13 Scene 1, step 2 build: approved plates on the approved audio (media/s1/S1-mix.wav), camera moves,
soft dissolves, the agents' drawn motion (shots/<id>/seq.json) swapped in per frame, and a rain overlay on the
windows. Shots without a seq.json fall back to their plates (a/b crossfaded).
Usage: python3 projects/reel13-story-copy/s1anim/build.py [name]   (writes s1anim/out/<name>.mp4)"""
import json
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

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
# rain on the window glass: boxes as fractions of the frame (x0, y0, x1, y1)
RAIN = {
    "02": [(0.0, 0.02, 0.30, 0.48)],
    "03": [(0.0, 0.0, 0.52, 0.40)],
    "05": [(0.0, 0.02, 0.20, 0.50), (0.25, 0.20, 0.33, 0.42)],
    "07": [(0.0, 0.15, 0.18, 0.50), (0.25, 0.25, 0.38, 0.50)],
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


# rain: streak layers pre-drawn once at 1440 width, scrolled down over time
RNG = random.Random(13)
RAIN_TILE = None


def rain_tile(w, h):
    tile = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(tile)
    for _ in range(int(w * h / 2600)):
        x, y = RNG.uniform(0, w), RNG.uniform(0, h)
        ln = RNG.uniform(18, 46)
        d.line([(x, y), (x - ln * 0.12, y + ln)], fill=RNG.randint(60, 150), width=1)
    return tile.filter(ImageFilter.GaussianBlur(0.6))


GLASS = {}


def rain(sid, im, t):
    global RAIN_TILE
    if sid not in RAIN:
        return im
    w, h = im.size
    if RAIN_TILE is None or RAIN_TILE.size != (w, h):
        RAIN_TILE = rain_tile(w, h)
    key = (sid, id(im))
    if key not in GLASS:
        if len(GLASS) > 40:
            GLASS.clear()
        lum = np.asarray(im.convert("L"), dtype=np.float32)
        box = np.zeros_like(lum)
        for x0, y0, x1, y1 in RAIN[sid]:
            box[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 1
        glass = np.clip((lum - 95) / 60, 0, 1) * box          # bright glass and sky only, not bars or wall
        GLASS[key] = Image.fromarray((glass * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    off = int(t * 900) % h
    streaks = Image.fromarray(np.roll(np.asarray(RAIN_TILE), off, axis=0))
    alpha = Image.fromarray((np.asarray(streaks, dtype=np.float32) * np.asarray(GLASS[key], dtype=np.float32) / 255 * 0.55).astype(np.uint8))
    return Image.composite(Image.new("RGB", im.size, (225, 232, 240)), im, alpha)


def render(s, t):
    z0, z1, fx, fy, _ = MOVE[s["id"]]
    a, b = s["start"] - 0.2, s["end"] + 0.2
    z = z0 + (z1 - z0) * ease((t - a) / (b - a))
    return view(rain(s["id"], base(s, t), t), z, fx, fy)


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
