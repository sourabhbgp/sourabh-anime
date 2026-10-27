"""Cut a ChatGPT 2x2 grid at its white gutters (found per side), upscale each panel with Real-ESRGAN, save 1920x1080.
Usage: cut_grid.py <grid.png> <out_dir> name1 name2 name3 name4 (order: top-left, top-right, bottom-left, bottom-right)"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

grid, out, names = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:7]
im = Image.open(grid).convert("RGB")
a = np.asarray(im).astype(int)
white = a.min(axis=2) > 225
W, H = im.size
cols = np.where(white.mean(axis=0) > 0.8)[0]
cols = cols[(cols > W * 0.35) & (cols < W * 0.65)]
x0, x1 = cols.min(), cols.max() + 1
rows = np.where(white[:, :x0].mean(axis=1) > 0.8)[0]
rows = rows[(rows > H * 0.35) & (rows < H * 0.65)]
y0, y1 = rows.min(), rows.max() + 1
boxes = [(0, 0, x0, y0), (x1, 0, W, y0), (0, y1, x0, H), (x1, y1, W, H)]
esr = Path.home() / "tools/realesrgan"
for n, b in zip(names, boxes):
    raw = out / f"{n}.png"
    im.crop(b).save(raw)
    up = out / f"{n}-x.png"
    subprocess.run([str(esr / "realesrgan-ncnn-vulkan"), "-i", str(raw), "-o", str(up), "-m", str(esr / "models"),
                    "-n", "realesr-animevideov3", "-s", "3"], check=True, capture_output=True)
    Image.open(up).resize((1920, 1080), Image.LANCZOS).save(out / f"{n}-hd.png")
    up.unlink()
    print(n, b)
