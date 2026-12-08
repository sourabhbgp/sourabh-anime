"""Reel 14 Darwaza r13: put the fix frames (work/<name>-fNNNN.png, r13 frames: h6fix = the S6 echo boys' in-betweens)
into the picture-only render, re-encode with the build's settings and mux the r13 flight mix in the same pass.
Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r13/splice_r13.py <src-video.mp4> <name> <dst.mp4>
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
src, name, dst = sys.argv[1], sys.argv[2], sys.argv[3]
if Path(dst).exists():
    raise SystemExit(f"{dst} exists: new name per render")
AUDIO = PRJ / "sound/r13/reel-r13-flight.wav"
W, H, NF = 1080, 1920, 4981
rep = {int(p.stem.split("-f")[-1]): p for p in (HERE / "work").glob(f"{name}-f*.png")}
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                        "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16",
                        "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                        "-t", f"{NF / 30:.3f}", dst], stdin=subprocess.PIPE)
f = n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    if f in rep:
        b = np.asarray(Image.open(rep[f]).convert("RGB"), np.uint8).tobytes(); n += 1
    enc.stdin.write(b); f += 1
enc.stdin.close(); enc.wait()
print("frames", f, "replaced", n, sorted(rep))
