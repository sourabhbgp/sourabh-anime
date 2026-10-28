# Overlays and contact strip for the 3D turn guides.
# usage: python turn3d_check.py GUIDE_DIR OUT_DIR
#   overlay-start.png = turn-01 at 50% over S1-02m; overlay-end.png = last turn over S1-02n;
#   strip.png = all turn guides (4x2) + depth row; prints proxy silhouette bbox per frame.
import sys, os, glob
from PIL import Image, ImageDraw
import numpy as np

FINAL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
turns = sorted(glob.glob(os.path.join(g, "turn-*.png")))
depths = sorted(glob.glob(os.path.join(g, "depth-*.png")))

def bbox_rows(p):
    a = np.asarray(Image.open(p).convert("L")).astype(int)
    m = np.abs(a - a[5, 1915]) > 12  # differs from plain bg
    ys, xs = np.nonzero(m)
    hair = np.asarray(Image.open(p).convert("RGB")).max(2) < 40
    hy, hx = np.nonzero(hair[:700])
    return (xs.min(), xs.max(), ys.min(), ys.max()), (hx.min(), hx.max(), hy.min(), hy.max()) if len(hx) else None

for p in turns:
    print(os.path.basename(p), "fig bbox", bbox_rows(p)[0], "dark(hair+lines) bbox", bbox_rows(p)[1])

def overlay(guide, plate, name):
    a = Image.open(os.path.join(FINAL, "art/graded3", plate)).convert("RGB")
    b = Image.open(guide).convert("RGB")
    o = Image.blend(a, b, 0.5); d = ImageDraw.Draw(o)
    d.text((20, 1050), f"{os.path.basename(guide)} 50% over {plate}", fill=(255, 0, 0))
    o.save(os.path.join(out, name))

if turns:
    overlay(turns[0], "S1-02m.png", "overlay-start.png")
    overlay(turns[-1], "S1-02n.png", "overlay-end.png")
    tw, th = 480, 270
    rows = 4 if depths else 2
    S = Image.new("RGB", (tw * 4, th * rows), "white"); d = ImageDraw.Draw(S)
    for i, p in enumerate(turns):
        S.paste(Image.open(p).convert("RGB").resize((tw, th)), ((i % 4) * tw, (i // 4) * th))
        d.text(((i % 4) * tw + 6, (i // 4) * th + 4), os.path.basename(p), fill=(255, 0, 0))
    for i, p in enumerate(depths):
        S.paste(Image.open(p).convert("RGB").resize((tw, th)), ((i % 4) * tw, (2 + i // 4) * th))
        d.text(((i % 4) * tw + 6, (2 + i // 4) * th + 4), os.path.basename(p), fill=(255, 0, 0))
    S.save(os.path.join(out, "strip.png"))
