"""Plate-size frame check of a shot's seq.json (no camera, no upscale): every frame in a window, a contact sheet,
and the frame-to-frame change outside nothing (to see pops). Usage: seqchk.py SHOT T0 T1 [x0 y0 x1 y1] [gain]"""
import json, sys
from fx import *
from PIL import Image, ImageEnhance
sid, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
bx = tuple(int(v) for v in sys.argv[4:8]) if len(sys.argv) > 7 else None
gain = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
seq = sorted(json.load(open(S4 / "shots" / sid / "seq.json")), key=lambda e: e["from"])
cells, prev, steps = [], None, []
for f in range(round(t0 * 30), round(t1 * 30)):
    t = f / 30
    e = [x for x in seq if x["from"] <= t + 1e-3][-1] if any(x["from"] <= t + 1e-3 for x in seq) else seq[0]
    im = Image.open(S4 / "shots" / sid / e["img"]).convert("RGB")
    if bx: im = im.crop(bx)
    a = np.asarray(im, np.float32)
    if prev is not None: steps.append((round(t, 3), round(float(np.abs(a - prev).mean()), 2), e["img"]))
    prev = a
    c = im.resize((im.width * 220 // im.height, 220))
    cells.append(ImageEnhance.Brightness(c).enhance(gain) if gain != 1 else c)
cw = cells[0].width; n = 10
sheet = Image.new("RGB", (cw * n, 220 * ((len(cells) + n - 1) // n)))
for i, c in enumerate(cells): sheet.paste(c, ((i % n) * cw, (i // n) * 220))
sheet.save(CHK / f"seq-{sid}.jpg", quality=85)
for s in steps:
    if s[1] > 0.3: print(s)
