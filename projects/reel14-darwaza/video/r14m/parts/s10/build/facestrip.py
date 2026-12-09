"""facestrip.py <dir> <a> <b> <out> x0,y0,x1,y1 [w] : every frame's crop in a grid, labeled with frame + chart state"""
import sys
sys.path.insert(0, ".")
from pathlib import Path
from PIL import Image, ImageDraw
d, a, b, out = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
box = tuple(map(int, sys.argv[5].split(",")))
w = int(sys.argv[6]) if len(sys.argv) > 6 else 120
lab = {}
try:
    import s10fix
    lab = {f: s for f, s in s10fix.CHART12.items()}
except Exception:
    pass
fr = list(range(a, b))
h = int(w * (box[3] - box[1]) / (box[2] - box[0]))
cols = 15
rows = (len(fr) + cols - 1) // cols
S = Image.new("RGB", (cols * w, rows * (h + 14)), "white")
dr = ImageDraw.Draw(S)
for i, f in enumerate(fr):
    im = Image.open(d / f"f{f:04d}.png").convert("RGB").crop(box).resize((w, h), Image.LANCZOS)
    x, y = (i % cols) * w, (i // cols) * (h + 14)
    S.paste(im, (x, y + 14)); dr.text((x + 2, y + 1), f"{f} {lab.get(f, '')}", fill="black")
S.save(out)
