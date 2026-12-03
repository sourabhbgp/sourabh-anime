"""Quick preview of one shot's seq.json at plate size with the mix: prev.py <id> <start> <end>."""
import json, subprocess, sys
from PIL import Image
sid, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
D = f"projects/reel13-story-copy/s3anim/shots/{sid}"
seq = sorted(json.load(open(f"{D}/seq.json")), key=lambda e: e["from"])
out = f"projects/reel13-story-copy/s3anim/work-c/prev-{sid}.mp4"
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "940x1672",
                       "-r", "30", "-i", "-", "-ss", str(a), "-t", str(b - a), "-i",
                       "projects/reel13-story-copy/media/s3/S3-mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                       "-crf", "16", "-pix_fmt", "yuv420p", "-shortest", out], stdin=subprocess.PIPE)
cache = {}
for f in range(round(a * 30), round(b * 30)):
    t = f / 30
    e = [x for x in seq if x["from"] <= t + 1e-3][-1]
    if e["img"] not in cache:
        cache[e["img"]] = Image.open(f"{D}/{e['img']}").convert("RGB").crop((0, 0, 940, 1672)).tobytes()
    ff.stdin.write(cache[e["img"]])
ff.stdin.close(); ff.wait(); print(out)
