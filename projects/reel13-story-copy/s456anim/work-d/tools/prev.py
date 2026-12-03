"""Quick preview of one shot's seq.json at plate size, the build's Scene 5 grade applied (gain, gamma, vignette):
prev.py <id> [--raw] [--dump]  -> work-d/prev-<id>.mp4 (and work-d/dump-<id>/f%04d.png with --dump)."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
P = "projects/reel13-story-copy/s456anim"
sid = sys.argv[1]
T = {s["id"]: s for s in json.load(open(f"{P}/timing-s456.json"))["shots"]}[sid]
GRADE = {"51": (0.80, 1.18, 0.35), "52": (0.82, 1.15, 0.35), "53": (0.82, 1.15, 0.30)}
D = f"{P}/shots/{sid}"
seq = sorted(json.load(open(f"{D}/seq.json")), key=lambda e: e["from"])
out = f"{P}/work-d/prev-{sid}.mp4"
dump = f"{P}/work-d/dump-{sid}"
if "--dump" in sys.argv:
    os.makedirs(dump, exist_ok=True)
w, h = Image.open(f"{D}/{seq[0]['img']}").size
gain, gamma, vig = GRADE[sid]
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
dd = np.sqrt(((xx / w - 0.5) / 0.75) ** 2 + ((yy / h - 0.5) / 0.75) ** 2)
GM = (1 - vig * np.clip(dd, 0, 1) ** 2)[..., None]
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w - w % 2}x{h}",
                       "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out],
                      stdin=subprocess.PIPE)
cache = {}
for f in range(round(T["start"] * 30), round(T["end"] * 30)):
    t = f / 30
    k = max([i for i, e in enumerate(seq) if e["from"] <= t + 0.5 / 30] or [0])
    e = seq[k]
    key = (e["img"], k if e.get("fade") else 0, f if e.get("fade") and t < e["from"] + e["fade"] else 0)
    if key not in cache:
        a = np.asarray(Image.open(f"{D}/{e['img']}").convert("RGB"), np.float32)
        if e.get("fade") and k and t < e["from"] + e["fade"]:
            u = (t - e["from"]) / e["fade"]; u = u * u * (3 - 2 * u)
            b = np.asarray(Image.open(f"{D}/{seq[k-1]['img']}").convert("RGB"), np.float32)
            a = b + (a - b) * u
        if "--raw" not in sys.argv:
            a = ((a / 255) ** gamma) * gain * GM * 255
        cache[key] = np.clip(a, 0, 255).astype(np.uint8)[:, :w - w % 2]
    fr = cache[key]
    ff.stdin.write(fr.tobytes())
    if "--dump" in sys.argv:
        Image.fromarray(fr).save(f"{dump}/f{f:04d}.png")
ff.stdin.close(); ff.wait(); print(out)
