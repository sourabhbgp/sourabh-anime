"""QA strips from the RENDER: for each talking face, crop the mouth area (following the camera push) on every 2nd
frame of its line and tile them. Also returns per-frame mean abs difference for the pop/ghost profile.
Run: ../H/py work/qa_strips.py <mp4> <outdir>"""
import sys, json, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, '.')
import build_slideshow as SS
mp4, out = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
N0 = SS.N0
FACES = {  # line: (shot id, plate x, plate y of mouth, crop half size in output px)
 "S1-l1b": ("S1-02", 462, 637, 60), "S1-l2": ("S1-02", 300, 659, 70), "S1-l4": ("S1-04", 490, 590, 120),
 "S1-l5": ("S1-06", 397, 456, 110), "S1-l6": ("S1-07", 262, 812, 55)}
ST = json.load(open("lipsync/states.json"))["lines"]
SH = {s["id"]: s for s in SS.SHOTS}


def to_out(s, t, px, py):
    x, y, w, h = SS.cam_box(s, t)
    pw, ph = 941, 1672
    bw, bh = (pw, pw * 16 / 9) if pw / ph <= 9 / 16 else (ph * 9 / 16, ph)
    ox, oy = (pw - bw) / 2, (ph - bh) / 2
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    sx, sy = W / (bw * w / 100), H / (bh * h / 100)
    return (px - x0) * sx, (py - y0) * sy


want = {}
for lid, (sid, px, py, r) in FACES.items():
    L = ST[lid]
    for n in range(L["first"], L["first"] + len(L["states"]), 2):
        want.setdefault(n, []).append(lid)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mp4, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
tiles = {k: [] for k in FACES}
prev = None
diffs = []
n = N0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    if prev is not None:
        diffs.append((n, float(np.abs(f.astype(np.int16) - prev).mean())))
    prev = f.astype(np.int16)
    for lid in want.get(n, []):
        sid, px, py, r = FACES[lid]
        s = SH[sid]; t = n / 30
        if not (s["a"] <= t < s["b"]):
            continue
        ox, oy = to_out(s, t, px, py)
        x0, y0 = int(ox - r), int(oy - r * 0.8)
        c = Image.fromarray(f).crop((x0, y0, x0 + 2 * r, y0 + int(1.6 * r))).resize((160, 128))
        tiles[lid].append((n, c))
    n += 1
from PIL import ImageDraw
for lid, ts in tiles.items():
    cols = 16
    rows = (len(ts) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 162, rows * 142), "white")
    for i, (n, c) in enumerate(ts):
        x, y = (i % cols) * 162, (i // cols) * 142
        sheet.paste(c, (x, y))
        st = ST[lid]["states"][n - ST[lid]["first"]]
        ImageDraw.Draw(sheet).text((x + 2, y + 129), f"{n} {n/30:.2f} s{st}", fill=(0, 0, 0))
    sheet.save(f"{out}/mouth-{lid}.png")
json.dump(diffs, open(f"{out}/diffs.json", "w"))
print("frames", n - N0)
