"""Every-frame strips of given reel ranges from a render: qa_ranges.py <mp4> <out.jpg> name:t0:t1:step[:x0,y0,x1,y1] ..."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
mp4, out = sys.argv[1], sys.argv[2]
specs = []
for s in sys.argv[3:]:
    p = s.split(":"); box = tuple(int(v) for v in p[4].split(",")) if len(p) > 4 else (0, 0, 1080, 1920)
    specs.append((p[0], round(float(p[1]) * 30), round(float(p[2]) * 30), int(p[3]), box))
need = {}
for i, (nm, a, b, st, box) in enumerate(specs):
    for n in range(a, b, st):
        need.setdefault(n, []).append(i)
got = {}
pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mp4, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
n = 0
while True:
    buf = pr.stdout.read(1080 * 1920 * 3)
    if len(buf) < 1080 * 1920 * 3:
        break
    if n in need:
        a = Image.fromarray(np.frombuffer(buf, np.uint8).reshape(1920, 1080, 3))
        for i in need[n]:
            box = specs[i][4]; w = 150; h = int(w * (box[3] - box[1]) / (box[2] - box[0]))
            got[(i, n)] = a.crop(box).resize((w, h))
    n += 1
rows = []
for i, (nm, a, b, st, box) in enumerate(specs):
    ims = [got[(i, k)] for k in range(a, b, st) if (i, k) in got]
    h = ims[0].size[1]
    R = Image.new("RGB", (150 * len(ims), h + 14), "black"); d = ImageDraw.Draw(R)
    for j, im in enumerate(ims):
        R.paste(im, (j * 150, 14)); d.text((j * 150 + 2, 0), f"{(a + j * st) / 30:.2f}", fill="yellow")
    rows.append(R)
W = max(r.size[0] for r in rows); H = sum(r.size[1] for r in rows)
S = Image.new("RGB", (W, H), "black"); y = 0
for r in rows:
    S.paste(r, (0, y)); y += r.size[1]
S.save(out, quality=88)
