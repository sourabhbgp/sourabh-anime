"""v5 checks (24 fps file): every frame against v4 and against the approved cloth compare renders, the cloth's step
rhythm inside shots 2 and 5, and strips of both shots with their joins.
  python check_v5.py   -> work/v5/checks.txt and work/v5/*.png
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
S1 = HERE.parent
OUT = HERE / "work" / "v5"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(S1 / "clothmodel"))
import masks                                           # noqa: E402

W, H = 540, 960                                         # half size is enough for the whole-frame comparisons


def read(path, size=(W, H), t0=None, dur=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{t0:.4f}", "-t", f"{dur:.4f}"] if t0 is not None else []) + \
          ["-i", str(path), "-vf", f"scale={size[0]}:{size[1]}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, size[1], size[0], 3).astype(np.int16)


lines = []
v5, v4 = read(S1 / "S1-motion-v5.mp4"), read(S1 / "S1-motion-v4.mp4")
d = np.abs(v5 - v4).mean(axis=(1, 2, 3))
SPANS = {"S1-01": (1.85, 3.95), "S1-03ha": (9.55, 11.25)}
inside = np.zeros(len(d), bool)
for a, b in SPANS.values():
    inside[int(a * 24) - 1:int(b * 24) + 2] = True
lines.append(f"frames v5 {len(v5)} v4 {len(v4)}")
lines.append(f"outside shots 2 and 5: max mean diff v5-v4 {d[~inside].max():.3f} (frames over 0.5: "
             f"{int((d[~inside] > 0.5).sum())})")
lines.append(f"inside shots 2 and 5: max mean diff v5-v4 {d[inside].max():.2f}")

# against the approved compare renders (right side = clothmodel/work/final-<plate>-right.mp4, scene window)
WIN = {"S1-01": (1.5, 4.2), "S1-03ha": (9.25, 11.5)}
for name, (a, b) in WIN.items():
    r = read(S1 / "clothmodel" / "work" / f"final-{name}-right.mp4")
    n0 = round(a * 24)
    dd = [float(np.abs(v5[n0 + i] - r[i]).mean()) for i in range(len(r))]
    lines.append(f"{name}: v5 vs approved compare, {len(r)} frames: mean {np.mean(dd):.2f} max {np.max(dd):.2f} "
                 f"(frame {n0 + int(np.argmax(dd))})")

# the cloth's step rhythm: per-frame change inside her skirt mask (screen space, from the full-size file)
for name, (a, b) in SPANS.items():
    full = read(S1 / "S1-motion-v5.mp4", size=(1080, 1920), t0=a, dur=b - a)
    base = read(S1 / "S1-motion-v4.mp4", size=(1080, 1920), t0=a, dur=b - a)
    diff_cloth = np.abs(full - base).mean(3)               # where v5 differs from v4 = the cloth
    region = diff_cloth.max(0) > 12
    steps = [float(np.abs(full[i + 1] - full[i]).mean(2)[region].mean()) for i in range(len(full) - 1)]
    lines.append(f"{name} cloth region {int(region.sum())} px; frame-to-frame change: " +
                 " ".join(f"{x:.1f}" for x in steps))
    # strip: every frame of the shot, the cloth region's box, half size
    ys, xs = np.nonzero(region)
    box = (max(0, xs.min() - 30), max(0, ys.min() - 30), min(1080, xs.max() + 30), min(1920, ys.max() + 30))
    tiles = []
    for i, f in enumerate(full):
        im = Image.fromarray(f.astype(np.uint8)).crop(box)
        im = im.resize((im.width // 2, im.height // 2))
        ImageDraw.Draw(im).text((4, 4), f"{a + i / 24:.3f}", fill=(255, 255, 0))
        tiles.append(im)
    cols = 10
    w, h = tiles[0].size
    sh = Image.new("RGB", (cols * w, ((len(tiles) + cols - 1) // cols) * h))
    for i, im in enumerate(tiles):
        sh.paste(im, ((i % cols) * w, (i // cols) * h))
    sh.save(OUT / f"strip-{name}.png")

(OUT / "checks.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
