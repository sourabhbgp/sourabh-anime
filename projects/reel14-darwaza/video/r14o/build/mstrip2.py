"""mstrip2.py <video> <a> <b> <x0,y0,x1,y1> <wav> <out> [scale] [cols]: per-frame crops (decoded straight from the video), labelled frame + voice dB"""
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile
import warnings; warnings.filterwarnings("ignore")
v, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); box = tuple(int(t) for t in sys.argv[4].split(","))
wav, out = sys.argv[5], sys.argv[6]; sc = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0; cols = int(sys.argv[8]) if len(sys.argv) > 8 else 16
sr, x = wavfile.read(wav); x = x.astype(np.float64) / (np.iinfo(x.dtype).max if x.dtype.kind == "i" else 1); x = x.mean(1) if x.ndim > 1 else x; spf = sr / 30
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"select='between(n\\,{a}\\,{b-1})'", "-vsync", "0",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
w, h = int((box[2] - box[0]) * sc), int((box[3] - box[1]) * sc); n = b - a; rows = (n + cols - 1) // cols
S = Image.new("RGB", (cols * w, rows * (h + 12)), "white"); d = ImageDraw.Draw(S)
for i, f in enumerate(range(a, b)):
    buf = p.stdout.read(1080 * 1920 * 3)
    if len(buf) < 1080 * 1920 * 3: break
    im = Image.frombytes("RGB", (1080, 1920), buf).crop(box).resize((w, h))
    s = x[int(f * spf):int((f + 1) * spf)]; db = 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
    X, Y = (i % cols) * w, (i // cols) * (h + 12)
    S.paste(im, (X, Y + 12)); d.text((X + 1, Y), f"{f} {db:.0f}", fill="red" if db > -13 else ("black" if db > -35 else "gray"))
p.wait(); S.save(out, quality=88); print(out, S.size)
