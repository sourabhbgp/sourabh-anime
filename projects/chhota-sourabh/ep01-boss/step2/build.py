#!/usr/bin/env python3
"""Step 2 of ep 01: step 1's approved cuts, timing and camera (step1/build.py MOVE), with the drawn motion from
step2/shots/<id>/seq.json swapped in per frame, plus the sunglasses glint overlay on shot 03.
Usage: python3 build.py [name]   (upscales new drawings first, writes out/<name>.mp4, default step2-v1)"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = Path(__file__).parent
EP = HERE.parent
ROOT = EP.parents[2]
spec = importlib.util.spec_from_file_location("s1", EP / "step1/build.py")
s1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s1)
FPS, W, H = s1.FPS, s1.W, s1.H
SHOTS, TOTAL, MOVE, ease, view = s1.SHOTS, s1.TOTAL, s1.MOVE, s1.ease, s1.view
SHOTDIR = HERE / "shots"
HD = HERE / "hd"
SCALE = 1440 / 941
GLINT = (2.38, 2.85)                       # seconds: light sweep across the lenses (glint SFX at 2.38)
LENS_BOX = (372, 585, 603, 662)            # board pixels of S1-03 (both lenses)
SHIFT = {"05": 0.25}   # seconds: 05 slide drawings land on the MEASURED chair-slide onset (7.88), not the json 7.75
LENSES = [(390, 602, 486, 650), (504, 595, 591, 630)]   # lens interiors, board pixels


def load_seqs():
    seqs = {}
    for s in SHOTS:
        f = SHOTDIR / s["id"] / "seq.json"
        if f.exists():
            seqs[s["id"]] = sorted(json.load(open(f)), key=lambda e: e["from"])
    return seqs


def upscale_all(seqs):
    """Upscale each drawing once (skip ones already done), one file per call so one failure cannot stop the rest."""
    done = set()
    for sid, seq in seqs.items():
        for e in seq:
            src = SHOTDIR / sid / e["img"]
            out = HD / sid / (Path(e["img"]).stem + "-hd.png")
            if out in done or (out.exists() and out.stat().st_mtime >= src.stat().st_mtime):
                done.add(out)
                continue
            out.parent.mkdir(parents=True, exist_ok=True)
            tmp = out.parent / Path(e["img"]).name
            tmp.write_bytes(src.read_bytes())
            for attempt in range(3):
                subprocess.run(["zsh", str(ROOT / "scripts/upscale_art.sh"), str(tmp)], capture_output=True)
                if out.exists():
                    break
            tmp.unlink(missing_ok=True)
            if not out.exists():
                raise SystemExit(f"upscale failed: {src}")
            done.add(out)
    print("upscaled:", len(done))


CACHE = {}


def hd(path):
    if path not in CACHE:
        if len(CACHE) > 60:
            CACHE.clear()
        CACHE[path] = Image.open(path).convert("RGB")
    return CACHE[path]


def lens_mask():
    """Dark lens pixels inside the two lens shapes only (not the frame, not the hair)."""
    base = Image.open(EP / "board/frames/S1-03.png").convert("L")
    shape = Image.new("L", base.size, 0)
    d = ImageDraw.Draw(shape)
    for box in LENSES:
        d.rounded_rectangle(box, radius=14, fill=255)
    dark = base.point(lambda v: 255 if v < 70 else 0)
    m = ImageChops.multiply(dark, shape)
    m = m.resize((round(base.width * SCALE), round(base.height * SCALE)), Image.BILINEAR)
    return m.filter(ImageFilter.GaussianBlur(1.5))


LENS = None


def glint(im, t):
    global LENS
    if LENS is None:
        LENS = lens_mask()
    u = ease((t - GLINT[0]) / (GLINT[1] - GLINT[0]))
    x0, y0, x1, y1 = [round(v * SCALE) for v in LENS_BOX]
    cx = x0 + (x1 - x0 + 120) * u - 60
    band = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(band)
    d.polygon([(cx - 30, y1 + 20), (cx + 14, y1 + 20), (cx + 74, y0 - 20), (cx + 30, y0 - 20)], fill=255)
    d.polygon([(cx + 26, y1 + 20), (cx + 36, y1 + 20), (cx + 96, y0 - 20), (cx + 86, y0 - 20)], fill=200)
    band = band.filter(ImageFilter.GaussianBlur(3))
    a = ImageChops.multiply(band, LENS)
    return Image.composite(Image.new("RGB", im.size, (255, 255, 255)), im, a)


def render(s, t, seqs):
    sid = s["id"]
    z0, z1, fx, fy, _, poses = MOVE[sid]
    a, b = s["start"] - 0.2, s["end"] + 0.2
    z = z0 + (z1 - z0) * ease((t - a) / (b - a))
    if sid in seqs:
        e = [e for e in seqs[sid] if e["from"] + SHIFT.get(sid, 0) <= t + 0.5 / FPS] or seqs[sid][:1]
        im = hd(HD / sid / (Path(e[-1]["img"]).stem + "-hd.png"))
        if sid == "03" and GLINT[0] <= t <= GLINT[1]:
            im = glint(im, t)
        return view(im, z, fx, fy)
    if sid == "03" and GLINT[0] <= t <= GLINT[1]:
        return view(glint(s1.img("03"), t), z, fx, fy)
    return s1.render(s, t)


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "step2-v1"
    seqs = load_seqs()
    print("drawn shots:", sorted(seqs))
    upscale_all(seqs)
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    n = round(TOTAL * FPS)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(s1.AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(out / f"{name}.mp4")],
        stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        i = max(j for j, s in enumerate(SHOTS) if s["start"] <= t or j == 0)
        s = SHOTS[i]
        frame = render(s, t, seqs)
        if i + 1 < len(SHOTS):
            nx = SHOTS[i + 1]
            d = MOVE[nx["id"]][4] / FPS
            if d and t > nx["start"] - d / 2:
                frame = Image.blend(frame, render(nx, t, seqs), ease((t - (nx["start"] - d / 2)) / d))
        if i > 0:
            d = MOVE[s["id"]][4] / FPS
            if d and t < s["start"] + d / 2:
                frame = Image.blend(render(SHOTS[i - 1], t, seqs), frame, ease((t - (s["start"] - d / 2)) / d))
        if t > TOTAL - s1.FADE_END:
            frame = Image.blend(frame, Image.new("RGB", (W, H)), ease((t - (TOTAL - s1.FADE_END)) / s1.FADE_END))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()
    print(out / f"{name}.mp4")


if __name__ == "__main__":
    main()
