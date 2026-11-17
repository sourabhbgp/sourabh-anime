"""Glass-track debug sheet + numbers for any list of plates.  python glassdbg.py gif|<tag>"""
import sys, json, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw
which = sys.argv[1]; sys.argv = ['x']
import composite as C
if which == "gif":
    names = ["S3-07b"] + [n for _, n in C.GIF_CHART]
    plates = [C.load(C.FR / f"{n}.png") for n in names]
else:
    d = C.HERE / "frames" / which
    ch = json.load(open(d / "chart.json"))
    names = [x["plate"] for x in ch["drawings"]]
    plates = [C.load(C.FR / "S3-07b.png")] + [C.load(d / n) for n in names]
    names = ["S3-07b"] + names
gt, cc = C.glass_track(plates)
xs = np.array([g['x'] for g in gt]); ys = np.array([g['y'] for g in gt])
res = dict(names=names, glass=gt, c_centre=cc, step=np.round(np.hypot(np.diff(xs), np.diff(ys)), 1).tolist(),
           accel=np.round(np.hypot(np.diff(xs, 2), np.diff(ys, 2)), 1).tolist())
json.dump(res, open(C.HERE / "work" / f"glass-{which}.json", "w"), indent=1)
print("step", res["step"]); print("accel", res["accel"]); print("ncc", [g["ncc"] for g in gt])
tiles = []
for n, p, P in zip(names, gt, plates):
    im = Image.fromarray(P[880:1240, 120:560].astype(np.uint8)); dr = ImageDraw.Draw(im)
    x, y = p["x"] - 120, p["y"] - 880
    dr.rectangle((x - 35, y - 21, x + 35, y + 21), outline=(255, 0, 0), width=2); dr.text((4, 4), n[:12], fill=(255, 0, 0))
    tiles.append(im)
cols = 7; rows = (len(tiles) + cols - 1) // cols
s = Image.new("RGB", (440 * cols, 360 * rows))
for i, t in enumerate(tiles): s.paste(t, ((i % cols) * 440, (i // cols) * 360))
s.resize((440 * cols * 2 // 3, 360 * rows * 2 // 3)).save(C.HERE / "work" / f"glass-{which}.png")
