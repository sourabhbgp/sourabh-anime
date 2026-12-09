"""mstrip.py <dir> <a> <b> <box x0,y0,x1,y1> <wav> <out> [cols]: mouth crops per frame labelled with frame and voice dB"""
import sys, numpy as np
from scipy.io import wavfile
from PIL import Image, ImageDraw
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); box = tuple(int(v) for v in sys.argv[4].split(","))
sr, x = wavfile.read(sys.argv[5]); x = x.astype(np.float64) / (np.iinfo(x.dtype).max if x.dtype.kind == "i" else 1); x = x.mean(1) if x.ndim > 1 else x; spf = sr / 30
out = sys.argv[6]; cols = int(sys.argv[7]) if len(sys.argv) > 7 else 16
w, h = box[2] - box[0], box[3] - box[1]
n = b - a; rows = (n + cols - 1) // cols
S = Image.new("RGB", (cols * w, rows * (h + 14)), "white"); dr = ImageDraw.Draw(S)
for i, f in enumerate(range(a, b)):
    s = x[int(f * spf):int((f + 1) * spf)]; db = 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
    im = Image.open(f"{d}/f{f:04d}.png").crop(box)
    X, Y = (i % cols) * w, (i // cols) * (h + 14)
    S.paste(im, (X, Y + 14)); dr.text((X + 2, Y + 1), f"{f} {db:.0f}", fill="red" if db > -13 else "black")
S.save(out, quality=90); print(out)
