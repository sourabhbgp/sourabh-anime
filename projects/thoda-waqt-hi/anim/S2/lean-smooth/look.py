"""look.py k [k...]: side-by-side crops (heads) of comps + raw + matte for checking.  -> work/look-<ks>.jpg"""
import sys
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
BOX = (200, 400, 760, 1140)
ks = sys.argv[1:]
tiles = []
for k in ks:
    p = HERE / "P599.png" if k == "P" else HERE / "comp" / f"D{k}.png"
    tiles.append(Image.open(p).convert("RGB").crop(BOX))
    if k != "P":
        tiles.append(Image.open(HERE / "comp" / f"matte-D{k}.png").convert("RGB").crop(BOX))
w, h = tiles[0].size
s = Image.new("RGB", (w * len(tiles), h))
for i, t in enumerate(tiles):
    s.paste(t, (i * w, 0))
sc = min(1.0, 1900 / s.size[0])
s.resize((int(s.size[0] * sc), int(s.size[1] * sc)), Image.LANCZOS).save(HERE / "work" / f"look-{'-'.join(ks)}.jpg", quality=92)
