"""Reel 14 Darwaza r12: put re-rendered frames (work/<name>-fNNNN.png, r12 frames) into the picture-only render and
re-encode it with the build's own settings, then mux the r12 mix. Used for the door-opening and switch fixes found in
the frame check (so the whole 4859 frames need not be rendered again).
Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r12/splice_r12.py <src.mp4> <name> <dst.mp4>
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
src, name, dst = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 1080, 1920
rep = {int(p.stem.split("-f")[-1]): p for p in (HERE / "work").glob(f"{name}-f*.png")}
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                        "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", dst],
                       stdin=subprocess.PIPE)
f = n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    if f in rep:
        b = np.asarray(Image.open(rep[f]).convert("RGB"), np.uint8).tobytes(); n += 1
    enc.stdin.write(b); f += 1
enc.stdin.close(); enc.wait()
print("frames", f, "replaced", n)
