"""Draw a clear closed-smile mouth line by hand (anti-aliased) when the local model only gives a wide grin (S1-02j,
Sourabh 2026-10-28: "his mouth reads as missing"). Line from P0 to P1 along the face's tilt, a gentle sag in the middle
and small upturned corners, tapered ends, line-art colour. Usage: draw_mouth.py <in> <out> x0,y0 x1,y1 [sag] [width]"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
(x0, y0), (x1, y1) = [tuple(map(float, p.split(","))) for p in sys.argv[3:5]]
sag = float(sys.argv[5]) if len(sys.argv) > 5 else 4.0
wid = float(sys.argv[6]) if len(sys.argv) > 6 else 4.5
CURL = float(sys.argv[7]) if len(sys.argv) > 7 else 2.0
im = Image.open(src).convert("RGB"); W, H = im.size
K = 4
ov = Image.new("L", (W * K, H * K), 0); d = ImageDraw.Draw(ov)
dx, dy = x1 - x0, y1 - y0; ln = math.hypot(dx, dy); ux, uy = dx / ln, dy / ln; nx, ny = -uy, ux  # n points down the face
N = 120
for i in range(N + 1):
    t = i / N
    off = sag * math.sin(math.pi * t)
    curl = 0.0
    if t < 0.1: curl = -CURL * (1 - t / 0.1) ** 2
    if t > 0.9: curl = -CURL * ((t - 0.9) / 0.1) ** 2
    px = x0 + dx * t + nx * (off + curl); py = y0 + dy * t + ny * (off + curl)
    w = wid * (0.45 + 0.55 * math.sin(math.pi * min(1, max(0, t * 0.9 + 0.05))))
    r = w / 2 * K
    d.ellipse((px * K - r, py * K - r, px * K + r, py * K + r), fill=255)
m = np.asarray(ov.resize((W, H), Image.LANCZOS)).astype(float)[..., None] / 255
a = np.asarray(im).astype(float)
col = np.array([16, 11, 12], float)
Image.fromarray(np.clip(a * (1 - m) + col * m, 0, 255).round().astype(np.uint8)).save(out)
print(out)
