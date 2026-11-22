"""Darwaza Hook (H), video step 1 (v2: redrawn tired-state frames, audio v2, H-02 is a slip): the approved board frames on the approved audio. Slideshow only.

No lip sync, no in-betweens, no motion design (ANIM-BRIEF-H-STEP1.md). Reuses the Thoda Waqt S1 v2 method:
sub-pixel LANCZOS zoom boxes (float crop boxes, so the push never steps a whole pixel), eased dissolves.

Timing (30 fps, from audio/H/timing.json):
  H-01  a->b pose swap 10 fr from 0.300 (ding 0.03, dong 0.53; b fully in at 0.633, before "Sourabh?" 0.68).
        Push 1.00 to 1.064 (konte box) over all of H-01. Soft 0.4 s dissolve into H-02 from 2.767 (centre 2.967,
        first footfall 3.02).
  H-02  a->b 10 fr 3.167 to 3.500 (the slip on the tiles 3.50). Push 1.00 to 1.04 toward the feet. HARD cut at 3.600.
  H-03  hard in at 3.600 (one frame before the glasses clatter 3.64). a->b 10 fr 3.700 to 4.033 (glasses stop,
        body flat by the thud 4.08). Push 1.00 to 1.04 toward the glasses. Soft 0.4 s dissolve into H-04 from
        4.067 (centre 4.267, the audio's muffle point 4.28).
  H-04  locked, full frame, no move: fully in at 4.467, held to 6.0.

Run: .venv-parler/bin/python build_slideshow.py (needs numpy + Pillow) [--strip T0 T1]   (strip = full-res PNG frames in _strip/ for checking)
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FRAMES = PROJ / "board/frames"
AUDIO = PROJ / "audio/H/H-mix.wav"
OUT = HERE / "H-slideshow-v2.mp4"
W, H, FPS = 1080, 1920, 30
FR = 1 / FPS
END = json.load(open(PROJ / "audio/H/timing.json"))["total"]  # 6.0
XD = 0.4  # soft join


def f(n):
    return n / FPS


FULL = [0.0, 0.0, 100.0, 100.0]


def toward(s, cx, cy):
    w = 100.0 / s
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


# Shots: plates, visible window (a, b) incl. dissolves, camera (from, to) over the window, pose fades
# [(from_i, to_i, start, frames)], join out: ("dissolve", start) | ("hard", t) | None.
SHOTS = [
    dict(id="H-01", plates=["H-01a", "H-01b"], cam=(FULL, [3.0, 2.0, 94.0, 94.0]),
         fades=[(0, 1, f(9), 10)], out=("dissolve", f(83))),
    dict(id="H-02", plates=["H-02a", "H-02b"], cam=(FULL, toward(1.04, 55, 55)),
         fades=[(0, 1, f(95), 10)], out=("hard", f(108))),
    dict(id="H-03", plates=["H-03a", "H-03b"], cam=(FULL, toward(1.04, 48, 64)),
         fades=[(0, 1, f(111), 10)], out=("dissolve", f(122))),
    dict(id="H-04", plates=["H-04"], cam=None, fades=[], out=None),
]
# visible windows
t = 0.0
for s in SHOTS:
    s["a"] = t
    o = s["out"]
    if o is None:
        s["b"] = END
    elif o[0] == "hard":
        s["b"] = o[1]; t = o[1]
    else:
        s["b"] = o[1] + XD; t = o[1]


def cos_ease(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def soft(x):  # half linear, half cosine: starts and keeps moving, never stops inside the shot
    x = min(1.0, max(0.0, x))
    return 0.5 * x + 0.5 * cos_ease(x)


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(4)]


_cache = {}


def plate(name):
    if name not in _cache:
        im = Image.open(FRAMES / f"{name}.png").convert("RGB")
        pw, ph = im.size
        if pw / ph > 9 / 16:
            bh, bw = ph, ph * 9 / 16
        else:
            bw, bh = pw, pw * 16 / 9
        _cache[name] = (im, (pw - bw) / 2, (ph - bh) / 2, bw, bh)
    return _cache[name]


def render_plate(name, box):
    im, ox, oy, bw, bh = plate(name)
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      dtype=np.float32)


def render_shot(s, t):
    box = FULL if s["cam"] is None else lerp(*s["cam"], soft((t - s["a"]) / (s["b"] - s["a"])))
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, j, st, n in s["fades"]:
        k = cos_ease((t - st) / (n * FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[j] += k
    img = None
    for name, k in zip(s["plates"], w):
        if k > 1e-4:
            a = render_plate(name, box) * k
            img = a if img is None else img + a
    return img


def frame(t):
    out = None
    for i, s in enumerate(SHOTS):
        if not (s["a"] <= t < s["b"]):
            continue
        k = 1.0
        prev = SHOTS[i - 1]["out"] if i else None
        if prev and prev[0] == "dissolve":
            k = cos_ease((t - prev[1]) / XD)
        if s["out"] and s["out"][0] == "dissolve":
            k = min(k, 1 - cos_ease((t - s["out"][1]) / XD))
        if k <= 1e-4:
            continue
        a = render_shot(s, t) * k
        out = a if out is None else out + a
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def main():
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1 = float(sys.argv[i + 1]), float(sys.argv[i + 2])
        d = HERE / "_strip"
        d.mkdir(exist_ok=True)
        for n in range(round(t0 * FPS), round(t1 * FPS)):
            Image.fromarray(frame(f(n))).save(d / f"f{n:04d}.png")
        return
    nframes = round(END * FPS)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-shortest",
         "-movflags", "+faststart", str(OUT)], stdin=subprocess.PIPE)
    for n in range(nframes):
        enc.stdin.write(frame(f(n)).tobytes())
    enc.stdin.close()
    enc.wait()
    for s in SHOTS:
        print(s["id"], "visible", round(s["a"], 3), "to", round(s["b"], 3))
    print("frames", nframes, "->", OUT)


if __name__ == "__main__":
    main()
