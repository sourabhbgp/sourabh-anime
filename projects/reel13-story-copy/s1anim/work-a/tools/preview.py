#!/usr/bin/env python3
"""Preview one shot's seq.json at plate size with the scene mix: preview.py SHOT START END OUT.mp4"""
import json, subprocess, sys, tempfile
from pathlib import Path
shot, t0, t1, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
S = Path(__file__).resolve().parents[2] / "shots" / shot
mix = Path(__file__).resolve().parents[3] / "media/s1/S1-mix.wav"
seq = json.load(open(S / "seq.json"))
lines = []
for i, e in enumerate(seq):
    end = seq[i + 1]["from"] if i + 1 < len(seq) else t1
    lines += [f"file '{S / e['img']}'", f"duration {end - e['from']:.4f}"]
lines.append(f"file '{S / seq[-1]['img']}'")
f = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False); f.write("\n".join(lines)); f.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f.name, "-ss", str(t0), "-t",
                str(t1 - t0), "-i", str(mix), "-vf", "fps=30,pad=942:1672,format=yuv420p", "-c:v", "libx264", "-crf", "18",
                "-c:a", "aac", "-shortest", out], check=True)
print(out)
