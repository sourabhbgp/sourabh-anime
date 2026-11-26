#!/usr/bin/env python3
"""Step 1 of ep 01: the 19 approved frames on the approved audio, camera moves and transitions only.
Usage: python3 build.py   (writes out/step1-v1.mp4)"""
import json
import subprocess
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
EP = HERE.parent
FPS, W, H = 30, 1080, 1920
T = json.load(open(EP / "audio/timing-A.json"))
SHOTS = {s["id"]: s for s in T["shots"]}
TOTAL = T["total"] if isinstance(T.get("total"), (int, float)) else SHOTS["19"]["end"]
FADE_END = 2.5

# id: (zoom start, zoom end, focus x, focus y, dissolve frames INTO this shot; 0 = hard cut)
MOVE = {
    "01": (1.00, 1.05, 0.40, 0.62, 0),
    "02": (1.00, 1.02, 0.50, 0.40, 0),
    "03": (1.00, 1.06, 0.50, 0.40, 0),
    "04": (1.00, 1.04, 0.55, 0.22, 5),
    "05": (1.05, 1.00, 0.50, 0.45, 5),
    "06": (1.00, 1.04, 0.35, 0.45, 5),
    "07": (1.00, 1.06, 0.55, 0.45, 4),
    "08": (1.00, 1.04, 0.55, 0.45, 5),
    "09": (1.00, 1.05, 0.60, 0.50, 5),
    "10": (1.00, 1.03, 0.55, 0.55, 4),
    "11": (1.00, 1.05, 0.30, 0.40, 5),
    "12": (1.00, 1.06, 0.50, 0.40, 6),
    "13": (1.00, 1.03, 0.50, 0.55, 0),
    "14": (1.00, 1.02, 0.50, 0.55, 6),
    "15": (1.00, 1.04, 0.60, 0.40, 6),
    "16": (1.00, 1.05, 0.45, 0.45, 6),
    "17": (1.00, 1.04, 0.50, 0.45, 6),
    "18": (1.00, 1.04, 0.45, 0.40, 6),
    "19": (1.05, 1.00, 0.50, 0.55, 8),
}

IMGS = {k: Image.open(HERE / f"hd/S1-{k}-hd.png").convert("RGB") for k in MOVE}


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def render(k, t):
    """Shot k at time t (its move runs from start minus half its dissolve to end plus half the next)."""
    s = SHOTS[k]
    z0, z1, fx, fy, _ = MOVE[k]
    a, b = s["start"] - 0.2, s["end"] + 0.2
    z = z0 + (z1 - z0) * ease((t - a) / (b - a))
    im = IMGS[k]
    iw, ih = im.size
    cw, ch = iw / z, ih / z
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))


def main():
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    order = [f"{i:02d}" for i in range(1, 20)]
    n = round(TOTAL * FPS)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(EP / "audio/A-bholu.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out / "step1-v1.mp4")],
        stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        i = max(j for j, k in enumerate(order) if SHOTS[k]["start"] <= t or j == 0)
        k = order[i]
        frame = render(k, t)
        # dissolve into the next shot, centred on the cut
        if i + 1 < len(order):
            nk = order[i + 1]
            d = MOVE[nk][4] / FPS
            cut = SHOTS[nk]["start"]
            if d and t > cut - d / 2:
                frame = Image.blend(frame, render(nk, t), ease((t - (cut - d / 2)) / d))
        if i > 0:
            d = MOVE[k][4] / FPS
            cut = SHOTS[k]["start"]
            if d and t < cut + d / 2:
                frame = Image.blend(render(order[i - 1], t), frame, ease((t - (cut - d / 2)) / d))
        if t > TOTAL - FADE_END:
            frame = Image.blend(frame, Image.new("RGB", (W, H)), ease((t - (TOTAL - FADE_END)) / FADE_END))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()
    print(out / "step1-v1.mp4")


if __name__ == "__main__":
    main()
