#!/usr/bin/env python3
"""preview.py T0 T1 OUT.mp4 : quick 540x960 preview of the drawn seqs (no camera moves) with the A3 audio."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image
EP = Path(__file__).resolve().parents[2]
T = json.load(open(EP / "audio/timing-A3.json"))
t0, t1, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
cache = {}
def im(p):
    if p not in cache:
        cache[p] = Image.open(p).convert("RGB").resize((540, 960), Image.LANCZOS)
    return cache[p]
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "540x960", "-r", "30",
                       "-i", "-", "-ss", str(t0), "-t", str(t1 - t0), "-i", str(EP / "audio/A3-bholu.wav"),
                       "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out],
                      stdin=subprocess.PIPE)
for f in range(round(t0 * 30), round(t1 * 30)):
    t = f / 30
    s = [s for s in T["shots"] if s["start"] <= t][-1]
    seqf = EP / "step2/shots" / s["id"] / "seq.json"
    if seqf.exists():
        seq = json.load(open(seqf))
        e = [e for e in seq if e["from"] <= t + 1e-6] or seq[:1]
        p = seqf.parent / e[-1]["img"]
    else:
        p = EP / f"board/frames/S1-{s['id']}.png"
    ff.stdin.write(im(str(p)).tobytes())
ff.stdin.close(); ff.wait(); print(out)
