"""strip.py out.jpg cols scale f1 f2 ... | a:b[:step]  [--crop x0,y0,x1,y1 in 540x960 coords] [--gamma g]"""
import sys
from PIL import Image, ImageDraw
from pathlib import Path
D = Path(__file__).resolve().parents[1]
args = sys.argv[1:]
crop = None; gamma = None
if "--crop" in args:
    i = args.index("--crop"); crop = tuple(int(v) for v in args[i+1].split(",")); del args[i:i+2]
if "--gamma" in args:
    i = args.index("--gamma"); gamma = float(args[i+1]); del args[i:i+2]
out, cols, scale = args[0], int(args[1]), float(args[2])
fr = []
for a in args[3:]:
    if ":" in a:
        p = [int(v) for v in a.split(":")]; fr += list(range(p[0], p[1] + 1, p[2] if len(p) > 2 else 1))
    else: fr.append(int(a))
ims = []
for f in fr:
    im = Image.open(D / "frames" / f"f{f:04d}.jpg")
    if crop: im = im.crop(crop)
    if gamma: im = im.point(lambda v: int(255 * (v / 255) ** (1 / gamma)))
    im = im.resize((int(im.width * scale), int(im.height * scale)))
    ims.append((f, im))
w, h = ims[0][1].size
rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (w * cols, h * rows), "black"); dr = ImageDraw.Draw(S)
for k, (f, im) in enumerate(ims):
    x, y = (k % cols) * w, (k // cols) * h
    S.paste(im, (x, y)); dr.rectangle([x, y, x + 92, y + 13], fill="black"); dr.text((x + 2, y + 1), f"f{f} {f/24:.3f}", fill="yellow")
S.save(D / out, quality=88); print(out, S.size)
