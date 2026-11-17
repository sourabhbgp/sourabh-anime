"""v5 strips (walkcut): #1 the turn (10 frames around the b > c swap, full size + a strip), the walk's last 8 drawings
and the cut to the feet, and the P4 > P5 hard cut. Reads S6S7-v5.mp4 (24 fps). Run: .venv-parler/bin/python work/post_v5.py"""
import json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "work" / "v5-strips"
OUT.mkdir(exist_ok=True)
mp4 = HERE / "S6S7-v5.mp4"
W, H = 1080, 1920
class _F:                                   # only the frames asked for (the whole file would be 2.7 GB)
    def __init__(self):
        self.c = {}

    def __getitem__(self, i):
        if i not in self.c:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"select=eq(n\\,{i})", "-frames:v", "1",
                                  "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
            self.c[i] = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        return self.c[i]


F = _F()
t_of = lambda i: -0.35 + i / 24
i_of = lambda t: int(round((t + 0.35) * 24))


def strip(name, idx, scale, cols, crop=None, labels=None):
    tiles = []
    for k, i in enumerate(idx):
        im = Image.fromarray(F[i])
        if crop:
            im = im.crop(crop)
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        ImageDraw.Draw(im).text((6, 6), f"#{i} t {t_of(i):.3f} {labels[k] if labels else ''}", fill=(255, 255, 0))
        tiles.append(im)
    w, h = tiles[0].size
    sh = Image.new("RGB", (w * cols, h * ((len(tiles) + cols - 1) // cols)))
    for k, im in enumerate(tiles):
        sh.paste(im, ((k % cols) * w, (k // cols) * h))
    sh.save(OUT / f"{name}.jpg", quality=90)
    return OUT / f"{name}.jpg"


# 1: the turn. The b > c swap is on v3 24 fps frame TURN_F; v5 t = TURN_F/24 - 1.81
tj = json.loads((HERE / "timing-v5.json").read_text())
sw = [v for v in tj["inner_swaps"]["4"] if v[2] == "S6-04c"][0][0] - 1.81
c = i_of(sw)
idx = list(range(c - 5, c + 5))
d = OUT / "turn-fullsize"
d.mkdir(exist_ok=True)
for i in idx:
    Image.fromarray(F[i]).save(d / f"f{i:04d}_{t_of(i):.3f}.png")
print("turn swap at t", round(sw, 3), "frame", c, "->", strip("turn-10frames", idx, 0.36, 10))
print("turn face", strip("turn-10frames-face", idx, 0.9, 5, crop=(150, 280, 750, 880)))
# frame-to-frame change around the swap (a pop reads as a spike)
dd = [float(np.abs(F[i + 1].astype(np.int16) - F[i].astype(np.int16)).mean()) for i in range(c - 8, c + 8)]
print("turn frame diffs", [round(x, 1) for x in dd])
# the walk: last 8 drawings (walk-06..walk-13 at their chart times) + the cut to the feet
ch = json.loads((HERE / "moves/walk/frames/chart.json").read_text())["drawings"]
dr = [d_ for d_ in ch if d_["plate"] <= "walk-13.png"][-8:]
idx = [i_of(d_["time"]) for d_ in dr] + [i_of(t) for t in (1.42, 1.46, 1.50, 1.54, 1.58, 1.62)]
lab = [d_["plate"][:-4] for d_ in dr] + ["hold/cut"] * 6
print("walk", strip("walk-last8-and-cut", idx, 0.3, 7, labels=lab))
print("walk arm (full res)", strip("walk-touch-arm", [i_of(1.334), i_of(1.375), i_of(1.42)], 1.0, 3, crop=(0, 600, 640, 1100)))
# 2: the lean hard cut (v3 323/24 > v5 11.648)
c = i_of(323 / 24 - 1.81)
print("lean", strip("lean-hardcut", list(range(c - 4, c + 4)), 0.3, 8))
dd = [float(np.abs(F[i + 1].astype(np.int16) - F[i].astype(np.int16)).mean()) for i in range(c - 3, c + 3)]
print("lean frame diffs", [round(x, 1) for x in dd])
