#!/usr/bin/env python3
"""Frame checks of a render (light: reads the mp4, no build).
  check.py <mp4> diff                        frame-to-frame change (mean abs, grey levels) and its spikes
  check.py <mp4> strip <t0> <t1> x y w h [scale] [name]   every frame of a region, labelled with time and the word
                                              being spoken (timing-s456.json), into out/chk-<name>.jpg
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s456anim/check.py <mp4> ..."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).parent
T = json.load(open(HERE / "timing-s456.json"))
W, H, FPS = 1080, 1920, 30


def frames(mp4, t0=None, t1=None, vf=None, size=(W, H)):
    cmd = ["ffmpeg", "-v", "error"]
    if t0 is not None:
        cmd += ["-ss", f"{t0:.3f}"]
    cmd += ["-i", str(mp4)]
    if t1 is not None:
        cmd += ["-t", f"{t1 - t0:.3f}"]
    if vf:
        cmd += ["-vf", vf]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = size[0] * size[1] * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(size[1], size[0], 3)


def word_at(t):
    for v in T["voice"]:
        for w in v["words"]:
            if w["start"] - 0.05 <= t <= w["end"]:
                return w["w"]
    return ""


def cut_at(t):
    return next((s["id"] for s in T["shots"] if abs(s["start"] - t) < 0.25 and s["start"] > 0), None)


def diff(mp4):
    prev, d = None, []
    for f in frames(mp4, vf="scale=270:480", size=(270, 480)):
        f = f.astype(np.int16)
        if prev is not None:
            d.append(float(np.abs(f - prev).mean()))
        prev = f
    d = np.array(d)
    med = float(np.median(d))
    print(f"frames {len(d) + 1}, median step {med:.2f}")
    for i in np.where(d > max(4 * med, 2.0))[0]:
        t = (i + 1) / FPS
        print(f"  {t:7.3f} (frame {i + 1}) step {d[i]:.2f} {'cut ' + cut_at(t) if cut_at(t) else ''}")


def strip(mp4, t0, t1, x, y, w, h, scale=1.0, name="strip"):
    tiles = []
    for k, f in enumerate(frames(mp4, t0, t1)):
        t = t0 + k / FPS
        im = Image.fromarray(f[y:y + h, x:x + w].copy())
        if scale != 1.0:
            im = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, im.width, 13), fill=(0, 0, 0))
        d.text((2, 1), f"{t:.2f} {word_at(t)[:16]}", fill=(255, 255, 0))
        tiles.append(im)
    cols = max(1, min(len(tiles), 1800 // tiles[0].width))
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tiles[0].width, rows * tiles[0].height))
    for i, im in enumerate(tiles):
        sheet.paste(im, ((i % cols) * im.width, (i // cols) * im.height))
    out = HERE / "out" / f"chk-{name}.jpg"
    sheet.save(out, quality=88)
    print(out, len(tiles), "frames")


if __name__ == "__main__":
    mp4, mode = sys.argv[1], sys.argv[2]
    if mode == "diff":
        diff(mp4)
    else:
        a = sys.argv[3:]
        strip(mp4, float(a[0]), float(a[1]), *map(int, a[2:6]), float(a[6]) if len(a) > 6 else 1.0,
              a[7] if len(a) > 7 else "strip")
