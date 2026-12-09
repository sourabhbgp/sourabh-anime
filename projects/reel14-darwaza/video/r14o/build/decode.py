"""decode r14n picture-lock frames (list) to <outdir>/n%04d.png. usage: decode.py <outdir> f1,f2,..|a-b"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
SRC = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14n/darwaza-r14n-pic.mp4"
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
fs = set()
for t in sys.argv[2].split(","):
    if "-" in t:
        a, b = map(int, t.split("-")); fs.update(range(a, b))
    else:
        fs.add(int(t))
lo, hi = min(fs), max(fs) + 1
src = sys.argv[3] if len(sys.argv) > 3 else SRC
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"select='between(n\\,{lo}\\,{hi-1})'", "-vsync", "0",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
FB = 1080 * 1920 * 3
for f in range(lo, hi):
    b = p.stdout.read(FB)
    if len(b) < FB: break
    if f in fs:
        Image.fromarray(np.frombuffer(b, np.uint8).reshape(1920, 1080, 3)).save(out / f"n{f:04d}.png", compress_level=1)
p.wait(); print("decoded", len(fs))
