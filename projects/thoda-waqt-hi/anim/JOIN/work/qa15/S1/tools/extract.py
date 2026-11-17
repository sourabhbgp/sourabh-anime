"""Extract frames 0..899 of the film at 540x960 JPEG + per-frame diff stats + 2 fps contact sheets."""
import subprocess, numpy as np, json, sys
from PIL import Image, ImageDraw
from pathlib import Path
D = Path(__file__).resolve().parents[1]
F = D.parents[2] / "thoda-waqt-S1-S5.mp4"
W, H = 540, 960
N = 900
p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-i", str(F), "-frames:v", str(N),
                      "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
prev = None; stats = []
sheet_frames = []
for i in range(N):
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    a = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    Image.fromarray(a).save(D / "frames" / f"f{i:04d}.jpg", quality=88)
    g = a.astype(np.float32).mean(2)
    if prev is not None:
        d = np.abs(g - prev)
        stats.append({"f": i, "t": round(i / 24, 3), "mean": round(float(d.mean()), 3),
                      "p99": round(float(np.percentile(d, 99)), 2), "luma": round(float(g.mean()), 2)})
    else:
        stats.append({"f": 0, "t": 0, "mean": 0, "p99": 0, "luma": round(float(g.mean()), 2)})
    prev = g
    if i % 12 == 0: sheet_frames.append((i, Image.fromarray(a).resize((270, 480))))
(D / "diff.json").write_text(json.dumps(stats))
# sheets 6x3
for s in range(0, len(sheet_frames), 18):
    chunk = sheet_frames[s:s + 18]
    im = Image.new("RGB", (270 * 6, 480 * 3), "black"); dr = ImageDraw.Draw(im)
    for k, (i, t) in enumerate(chunk):
        x, y = (k % 6) * 270, (k // 6) * 480
        im.paste(t, (x, y)); dr.rectangle([x, y, x + 110, y + 16], fill="black")
        dr.text((x + 3, y + 3), f"{i/24:6.2f}s f{i}", fill="yellow")
    im.save(D / "sheets" / f"sheet_{s//18:02d}.jpg", quality=85)
print("done", len(stats))
