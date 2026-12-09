"""vsheet.py <video> <a> <b> <step> <wav> <out> [w]: contact sheet of frames [a,b) every step, labelled with frame and voice dB"""
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile
v, a, b, st, wav, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
W = int(sys.argv[7]) if len(sys.argv) > 7 else 120; H = W * 16 // 9
sr, x = wavfile.read(wav); x = x.astype(np.float64) / (np.iinfo(x.dtype).max if x.dtype.kind == "i" else 1); x = x.mean(1) if x.ndim > 1 else x; spf = sr / 30
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"select='between(n\\,{a}\\,{b-1})',scale={W}:{H}", "-vsync", "0",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
fs = list(range(a, b, st)); cols = 20; rows = (len(fs) + cols - 1) // cols
S = Image.new("RGB", (cols * W, rows * (H + 12)), "white"); d = ImageDraw.Draw(S); i = 0
for f in range(a, b):
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    if (f - a) % st: continue
    s = x[int(f * spf):int((f + 1) * spf)]; db = 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
    X, Y = (i % cols) * W, (i // cols) * (H + 12)
    S.paste(Image.frombytes("RGB", (W, H), buf), (X, Y + 12)); d.text((X + 1, Y), f"{f} {db:.0f}", fill="red" if db > -20 else "black"); i += 1
p.wait(); S.save(out, quality=85); print(out, S.size)
