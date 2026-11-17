"""cstrip.py out.jpg cols scale x0,y0,x1,y1 frames... (full-res coords; frames as a:b:step or single) [--gamma g]"""
import sys
from PIL import Image, ImageDraw
from pathlib import Path
D = Path(__file__).resolve().parents[1]
args = sys.argv[1:]; gamma = None
if "--gamma" in args:
    i = args.index("--gamma"); gamma = float(args[i+1]); del args[i:i+2]
out, cols, scale = args[0], int(args[1]), float(args[2]); box = tuple(int(v) for v in args[3].split(","))
fr = []
for a in args[4:]:
    if ":" in a:
        p = [int(v) for v in a.split(":")]; fr += list(range(p[0], p[1] + 1, p[2] if len(p) > 2 else 1))
    else: fr.append(int(a))
fr = [f for f in fr if (D / "full" / f"f{f:04d}.jpg").exists()]
ims = []
for f in fr:
    im = Image.open(D / "full" / f"f{f:04d}.jpg").crop(box)
    if gamma: im = im.point(lambda v: int(255 * (v / 255) ** (1 / gamma)))
    if scale != 1: im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    ims.append((f, im))
w, h = ims[0][1].size; rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (w * cols, h * rows), "black"); dr = ImageDraw.Draw(S)
for k, (f, im) in enumerate(ims):
    x, y = (k % cols) * w, (k // cols) * h
    S.paste(im, (x, y)); dr.rectangle([x, y, x + 92, y + 13], fill="black"); dr.text((x + 2, y + 1), f"f{f} {f/24:.3f}", fill="yellow")
S.save(D / out, quality=90); print(out, S.size, len(ims))
