"""python crops.py LABEL x0 y0 x1 y1 [step_s] [--v4]: full-size crops (screen %) of the strip every step s, tiled."""
import sys, glob
from pathlib import Path
from PIL import Image, ImageDraw
H = Path(__file__).resolve().parent
lab = sys.argv[1]; x0, y0, x1, y1 = map(float, sys.argv[2:6])
step = float(sys.argv[6]) if len(sys.argv) > 6 and not sys.argv[6].startswith("--") else 0.5
which = "v4" if "--v4" in sys.argv else "v5"
fs = sorted(glob.glob(str(H / f"s_{lab}_{which}" / "*.png")))
n0 = int(Path(fs[0]).stem[1:])
pick = [f for f in fs if (int(Path(f).stem[1:]) - n0) % round(step * 24) == 0]
tiles = []
for f in pick:
    im = Image.open(f)
    W, Hh = im.size
    c = im.crop((int(x0 * W / 100), int(y0 * Hh / 100), int(x1 * W / 100), int(y1 * Hh / 100)))
    ImageDraw.Draw(c).text((4, 4), f"{int(Path(f).stem[1:]) / 24:.2f}", fill=(255, 0, 0))
    tiles.append(c)
cols = min(len(tiles), int(sys.argv[sys.argv.index("--cols") + 1]) if "--cols" in sys.argv else 4)
rows = (len(tiles) + cols - 1) // cols
w, h = tiles[0].size
o = Image.new("RGB", (w * cols, h * rows))
for i, t in enumerate(tiles):
    o.paste(t, ((i % cols) * w, (i // cols) * h))
o.save(H / f"crops_{lab}_{which}.jpg", quality=90)
print(o.size, len(tiles))
