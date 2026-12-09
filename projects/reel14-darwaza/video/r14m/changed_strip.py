"""r14m: contact strip of every changed range (r14l on top, r14m under it, every 8th frame) > reviews/r14m/changed.png"""
import subprocess
import numpy as np
from PIL import Image, ImageDraw
TW, TH = 108, 192
R = [("s5 office", 1138, 1364, 0), ("s6 echo (85 > 73 f)", 1635, 1720, 0), ("s9 swipe point", 2343, 2857, -12),
     ("s10b bell", 2917, 2962, -12), ("s10 two-shot", 3443, 3584, -12), ("s10 close", 3584, 3732, -12),
     ("s10 bow", 3768, 3870, -12), ("s10 last picture", 4093, 4243, -12)]
def frames(path, want):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={TW}:{TH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    out, f = {}, 0
    while True:
        b = p.stdout.read(TW * TH * 3)
        if len(b) < TW * TH * 3: break
        if f in want: out[f] = Image.frombuffer("RGB", (TW, TH), b)
        f += 1
    return out
wl = {f for _, a, b, _ in R for f in range(a, b, 8)}
wm = set()
for name, a, b, sh in R:
    n = 73 if name.startswith("s6") else b - a
    wm |= {a + sh + k for k in range(0, n, 8)}
L, M = frames("video/r14/darwaza-r14l.mp4", wl), frames("video/r14m/darwaza-r14m.mp4", wm)
COLS = 32; rows = []
for name, a, b, sh in R:
    n = 73 if name.startswith("s6") else b - a
    lt = [L[f] for f in range(a, b, 8)]; mt = [M[a + sh + k] for k in range(0, n, 8)]
    k = max(len(lt), len(mt)); nr = (k + COLS - 1) // COLS
    im = Image.new("RGB", (COLS * TW, 22 + nr * 2 * TH + 6), (16, 16, 16)); d = ImageDraw.Draw(im)
    d.text((6, 4), f"{name}: r14l [{a}, {b}) top, r14m [{a + sh}, {a + sh + n}) bottom, every 8th frame", fill=(240, 240, 240))
    for r_, lst in enumerate((lt, mt)):
        for i, t in enumerate(lst):
            im.paste(t, ((i % COLS) * TW, 22 + ((i // COLS) * 2 + r_) * TH))
    rows.append(im)
sheet = Image.new("RGB", (COLS * TW, sum(r.height for r in rows)), (0, 0, 0)); y = 0
for r in rows: sheet.paste(r, (0, y)); y += r.height
sheet.save("reviews/r14m/changed.png"); print(sheet.size)
