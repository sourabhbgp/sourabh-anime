#!/usr/bin/env python3
"""Step 1 of ep 01: approved frames on the approved audio (A2), camera moves and transitions only.
Usage: python3 build.py [name]   (writes out/<name>.mp4, default step1-v2)"""
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
EP = HERE.parent
FPS, W, H = 30, 1080, 1920
T = json.load(open(EP / "audio/timing-A3.json"))
SHOTS = T["shots"]
TOTAL = T["total"]
AUDIO = EP / "audio/A3-bholu.wav"
FADE_END = 1.2
SFX = {s["sound"].split(" (")[0]: s["t"] for s in T["sfx"]}

# id: (zoom start, zoom end, focus x, focus y, dissolve frames INTO this shot (0 = hard cut),
#      [(frame, time it takes over)] : a pose change inside the shot, crossfaded over 10 frames)
MOVE = {
    "01": (1.00, 1.05, 0.40, 0.62, 0, [("01", 0)]),
    "02": (1.00, 1.02, 0.50, 0.40, 0, [("02", 0)]),
    "03": (1.00, 1.10, 0.50, 0.35, 0, [("03", 0)]),
    "04": (1.00, 1.04, 0.55, 0.22, 0, [("04", 0)]),
    "05": (1.00, 1.06, 0.50, 0.40, 0, [("05a", 0), ("05", SFX["chair slide"] - 0.02, 0)]),
    "06": (1.00, 1.08, 0.30, 0.48, 0, [("06", 0)]),
    "08": (1.00, 1.06, 0.58, 0.45, 0, [("08", 0)]),
    "09": (1.00, 1.05, 0.55, 0.55, 0, [("09m", 0), ("09n", SFX["fingertip tick on the steel plate rim"] - 0.4, 0)]),
    "11": (1.00, 1.10, 0.62, 0.42, 0, [("11", 0)]),
    "12": (1.00, 1.06, 0.50, 0.40, 0, [("12", 0)]),
    "13": (1.00, 1.04, 0.50, 0.55, 0, [("13", 0)]),
    "14": (1.00, 1.00, 0.50, 0.55, 0, [("14", 0)]),
    "15": (1.00, 1.06, 0.65, 0.40, 0, [("15", 0)]),
    "16": (1.00, 1.04, 0.60, 0.45, 0, [("16", 0)]),
    "16b": (1.00, 1.08, 0.45, 0.40, 0, [("16b", 0)]),
    "17": (1.00, 1.10, 0.45, 0.38, 0, [("17", 0)]),
    "18": (1.14, 1.20, 0.50, 0.42, 0, [("18", 0)]),
    "19": (1.05, 1.00, 0.50, 0.55, 3, [("19", 0)]),
}
POSE_X = 10 / FPS

IMGS = {}


def img(name):
    if name not in IMGS:
        IMGS[name] = Image.open(HERE / f"hd/S1-{name}-hd.png").convert("RGB")
    return IMGS[name]


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def view(im, z, fx, fy):
    iw, ih = im.size
    cw, ch = iw / z, ih / z
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))


def render(s, t):
    z0, z1, fx, fy, _, poses = MOVE[s["id"]]
    a, b = s["start"] - 0.2, s["end"] + 0.2
    z = z0 + (z1 - z0) * ease((t - a) / (b - a))
    cur = poses[0][0]
    frame = view(img(cur), z, fx, fy)
    for p in poses[1:]:
        name, at = p[0], p[1]
        x = p[2] if len(p) > 2 else POSE_X
        if t >= at:
            frame = view(img(name), z, fx, fy) if x == 0 else Image.blend(frame, view(img(name), z, fx, fy), ease((t - at) / x))
    return frame


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "step1-v4"
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    n = round(TOTAL * FPS)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(out / f"{name}.mp4")],
        stdin=subprocess.PIPE)
    for f in range(n):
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
    print(out / f"{name}.mp4")


if __name__ == "__main__":
    main()
