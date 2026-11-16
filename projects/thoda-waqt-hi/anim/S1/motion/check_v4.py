"""Frame-by-frame sheets of the spots fixed in v4 round 3 (QA-v4 issues 1 to 5). Reads the rendered mp4.
  python check_v4.py [S1-motion-v4.mp4 | S1-motion-v4-30fps.mp4]  -> work/v4/check-<fps>/*.png
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
MP4 = HERE.parent / (sys.argv[1] if len(sys.argv) > 1 else "S1-motion-v4.mp4")
FPS = 30 if "30fps" in MP4.name else 24
OUT = HERE / "work" / "v4" / f"check-{FPS}"
OUT.mkdir(parents=True, exist_ok=True)


def frames(t0, t1):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-t", f"{t1 - t0:.4f}", "-i", str(MP4),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
    return [(round((t0 * FPS)) / FPS + i / FPS, Image.fromarray(f)) for i, f in enumerate(a)]


def sheet(name, t0, t1, box, scale, cols=8, step=1):
    tiles = []
    for t, im in frames(t0, t1)[::step]:
        tl = im.crop(box)
        tl = tl.resize((round(tl.width * scale), round(tl.height * scale)))
        ImageDraw.Draw(tl).text((4, 4), f"{t:.3f}", fill=(255, 255, 0))
        tiles.append(tl)
    w, h = tiles[0].size
    s = Image.new("RGB", (cols * w, ((len(tiles) + cols - 1) // cols) * h))
    for i, tl in enumerate(tiles):
        s.paste(tl, ((i % cols) * w, (i // cols) * h))
    s.save(OUT / f"{name}.png")
    print(name, len(tiles), "tiles")


sheet("1-dissolve-635", 6.20, 6.50, (200, 450, 880, 1250), 0.5, cols=8)          # issue 3: 2 blend frames
sheet("2-drop-on-hand", 30.12, 30.55, (0, 0, 540, 1400), 0.32, cols=11)           # issue 1: the drop falls, lands
sheet("2b-drop-zoom", 30.12, 30.55, (90, 980, 330, 1220), 0.9, cols=11)
sheet("3-grip-swap", 30.62, 30.88, (0, 700, 1080, 1700), 0.3, cols=8)            # issue 4: hard swap
sheet("4-face-shot15", 31.1, 39.6, (360, 760, 760, 1060), 0.5, cols=14, step=2)     # issue 2: press + one catch
sheet("5-tear1", 31.5, 34.7, (330, 700, 730, 1100), 0.7, cols=10, step=3)        # issue 5: tear 1 bigger
sheet("6-shot9-settle", 19.0, 20.31, (0, 0, 1080, 1920), 0.2, cols=11)                # the water settles (jb jc jd je)
sheet("6b-shot9-boot", 19.0, 20.31, (500, 150, 1080, 650), 0.4, cols=11)
