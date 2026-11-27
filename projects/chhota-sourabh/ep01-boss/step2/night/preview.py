"""preview of the night shots from seq.json (no camera moves): night/out/night-preview.mp4"""
import json, subprocess
from pathlib import Path
from PIL import Image
EP = Path(__file__).resolve().parents[2]
T = json.load(open(EP / "audio/timing-A3.json"))
ids = ["13", "14", "15", "16", "16b", "17", "18", "19"]
shots = [s for s in T["shots"] if s["id"] in ids]
t0, t1 = shots[0]["start"], shots[-1]["end"]
out = Path(__file__).parent / "out"; out.mkdir(exist_ok=True)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "942x1672", "-r", "30",
    "-i", "-", "-ss", str(t0), "-t", str(t1 - t0), "-i", str(EP / "audio/A3-bholu.wav"), "-map", "0:v", "-map", "1:a",
    "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out / "night-preview.mp4")], stdin=subprocess.PIPE)
cache = {}
for f in range(round(t0 * 30), round(t1 * 30)):
    t = f / 30
    s = [x for x in shots if x["start"] <= t + 1e-6][-1]
    seq = json.load(open(EP / f"step2/shots/{s['id']}/seq.json"))
    img = [e["img"] for e in seq if e["from"] <= t + 0.5 / 30][-1]
    k = (s["id"], img)
    if k not in cache:
        cache[k] = Image.open(EP / f"step2/shots/{s['id']}/{img}").convert("RGB").resize((942, 1672)).tobytes()
    ff.stdin.write(cache[k])
ff.stdin.close(); ff.wait(); print(out / "night-preview.mp4")
