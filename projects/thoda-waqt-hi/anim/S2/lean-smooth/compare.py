"""Lean-smooth compare: v14 | new through the real builder (same clock, camera, sound).
  .venv-parler/bin/python lean-smooth/compare.py            (holds anim/RENDER.lock while it renders)
Out: compare.mp4 (1080x960, 3 passes: 1x, 1x, half speed), compare-phone.mp4 (720x640), compare-zoom.mp4 (the two heads
1:1, half speed), check.json (which frames differ from v14), work/cmp/{old,new}/fNNNN.png
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.argv = [sys.argv[0], "--fps", "24"]
sys.path.insert(0, str(HERE))
import build_slideshow_v15 as V15            # noqa: E402

T0, T1 = 20.0, 24.5                           # v12/v14 clock: the held 16a, the lean 21.71-22.29, the first sobs
LOCK = HERE.parents[1] / "RENDER.lock"
W = HERE / "work" / "cmp"
ZOOM = (150, 330, 870, 1140)                  # output px: the two heads and shoulders (720x810)


def render():
    n0, n1 = round(T0 * 24), round(T1 * 24)
    diff = {}
    for mode in ("old", "new"):
        (W / mode).mkdir(parents=True, exist_ok=True)
    for n in range(n0, n1):
        V15.use(False)
        V15.b._cache.clear()
        a = V15.frame(n / 24)
        V15.use(True)
        c = V15.frame(n / 24)
        Image.fromarray(a).save(W / "old" / f"f{n:04d}.png")
        Image.fromarray(c).save(W / "new" / f"f{n:04d}.png")
        diff[n] = round(float(np.abs(a.astype(np.int16) - c).mean()), 3)
    changed = [n for n, d in diff.items() if d > 0]
    json.dump(dict(clock="v12/v14, 24 fps", rendered=[n0, n1 - 1], changed_frames=changed,
                   identical_outside=all(d == 0 for n, d in diff.items() if not 521 <= n <= 534), diff=diff),
              open(HERE / "check.json", "w"), indent=1)
    print("changed frames", changed[:1], "..", changed[-1:], "count", len(changed))


def label(im, text):
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 14 + 9 * len(text), 30), fill=(0, 0, 0))
    d.text((8, 8), text, fill=(255, 255, 255))
    return im


def side(n, size, crop=None):
    out = Image.new("RGB", (size[0] * 2, size[1]))
    for i, mode in enumerate(("old", "new")):
        im = Image.open(W / mode / f"f{n:04d}.png")
        if crop:
            im = im.crop(crop)
        im = im.resize(size, Image.LANCZOS)
        out.paste(label(im, ("v14  f%d" if i == 0 else "new  f%d") % n), (i * size[0], 0))
    return out


def video(name, size, crop, passes):
    """passes = list of speed factors (1 = real time, 2 = half speed)."""
    n0, n1 = round(T0 * 24), round(T1 * 24)
    tmp = W / name
    tmp.mkdir(exist_ok=True)
    k = 0
    for sp in passes:
        for n in range(n0, n1):
            fr = side(n, size, crop)
            for _ in range(sp):
                fr.save(tmp / f"{k:05d}.png")
                k += 1
    aud = []
    wav = V15.AUDIO
    for i, sp in enumerate(passes):
        f = tmp / f"a{i}.wav"
        af = [] if sp == 1 else ["-af", "atempo=0.5"]
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(T0), "-t", str(T1 - T0), "-i", str(wav), *af,
                        "-ar", "48000", "-ac", "2", str(f)], check=True)
        aud.append(f)
    lst = tmp / "a.txt"
    lst.write_text("".join(f"file '{f}'\n" for f in aud))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-r", "24", "-i", str(tmp / "%05d.png"), "-f", "concat", "-safe", "0",
                    "-i", str(lst), "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(HERE / name)],
                   check=True)
    for f in tmp.glob("*"):
        f.unlink()
    tmp.rmdir()
    print("wrote", name)


if __name__ == "__main__":
    while LOCK.exists():
        print("waiting for RENDER.lock", flush=True)
        time.sleep(10)
    LOCK.write_text(f"s2lean compare {os.getpid()} {time.ctime()}\n")
    try:
        if "--no-render" not in sys.argv:
            render()
        video("compare.mp4", (540, 960), None, [1, 1, 2])
        video("compare-phone.mp4", (360, 640), None, [1, 1])
        video("compare-zoom.mp4", (ZOOM[2] - ZOOM[0], ZOOM[3] - ZOOM[1]), ZOOM, [2, 2])
    finally:
        LOCK.unlink()
