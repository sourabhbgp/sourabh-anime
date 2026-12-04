"""Own check of video/r4/<name>.mp4 (BUILD-R4-BRIEF.md): frame diffs (black, frozen, every cut/dissolve), frame-stepped
strips at every transition, a contact sheet every 1 s, the tease lip flap vs her voice, loudness of the MP4 (after AAC).
Run from the repo root: .venv-parler/bin/python projects/reel14-darwaza/video/r4/check_r4.py hook-s2-s3-r4
Writes video/r4/work/check-<name>/ (strips.jpg, contact.jpg) and prints the numbers used in CHECK.md.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
name = sys.argv[1]
mp4 = HERE / f"{name}.mp4"
OUT = HERE / "work" / f"check-{name}"; OUT.mkdir(parents=True, exist_ok=True)
FR = json.load(open(PRJ / "sound/s3/scene3-r4.json"))["frames_map"]
S3 = 571
W, H = 270, 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
g = v.astype(np.float32).mean(3)
n = len(v)
print("frames", n, "length", round(n / 30, 3))
print("black (mean<12):", [i for i in range(n) if g[i].mean() < 12][:3], "...", [i for i in range(n) if g[i].mean() < 12][-1:])
d = np.abs(np.diff(g, axis=0)).mean((1, 2))
print("frozen (diff<0.02):", [i + 1 for i in range(len(d)) if d[i] < 0.02 and g[i + 1].mean() >= 12])
print("big changes (diff>8):", [(i + 1, round(float(d[i]), 1)) for i in range(len(d)) if d[i] > 8])

# planned transitions (reel frame, label)
T = [(5, "H1c"), (17, "H3a"), (47, "thud"), (95, "H9f"), (155, "still in"), (186, "still out/soft"), (223, "S2 open"),
     (238, "00a"), (262, "00b"), (283, "02a"), (346, "02b"), (364, "03a"), (373, "03b bell dead"), (403, "02c"),
     (421, "02d"), (481, "shoes 04b"), (571, "fade>b1"), (S3 + FR["b2"], "b2"), (S3 + FR["b3"], "b3"),
     (S3 + FR["s01a"], "01a"), (S3 + FR["s02f"], "02f"), (S3 + FR["s02b"], "02b"), (S3 + FR["touch"], "02c"),
     (S3 + FR["s03a"], "03a"), (S3 + FR["cab_door"], "slam 03c"), (S3 + FR["zoom03"] + 14, "cu in"),
     (S3 + FR["pull03"], "cu out"), (S3 + FR["pull03"] + 8, "03c>03b"), (S3 + FR["s04"], "04f"), (S3 + FR["wide"], "04c"),
     (S3 + FR["ungli"], "05a"), (S3 + FR["smile"], "05b face"), (S3 + FR["zoom05"] + 17, "cu in"),
     (S3 + FR["s05c"], "05c"), (S3 + FR["catch"], "catch"), (S3 + FR["out"] + 6, "to black")]
print("\ntransition  max step in -3..+4  (frame diffs)")
rows = []
for f, lab in T:
    ds = [round(float(d[k - 1]), 1) for k in range(max(1, f - 3), min(n - 1, f + 5))]
    print(f"{f:5d} {lab:16s} {ds}")
    strip = np.concatenate([v[k] for k in range(max(0, f - 3), min(n, f + 5))], 1)
    rows.append((f, lab, strip))
sw = max(r[2].shape[1] for r in rows)
sheet = Image.new("RGB", (sw // 2, len(rows) * (H // 2 + 14)), "white"); dr = ImageDraw.Draw(sheet)
for i, (f, lab, s) in enumerate(rows):
    im = Image.fromarray(s).resize((s.shape[1] // 2, H // 2))
    sheet.paste(im, (0, i * (H // 2 + 14) + 14)); dr.text((3, i * (H // 2 + 14)), f"{f} {lab} (frames {f - 3}..{f + 4})", fill="black")
sheet.save(OUT / "strips.jpg", quality=80)
# contact sheet every 1 s
idx = list(range(0, n, 30))
cols = 10; cw, ch = 135, 240
cs = Image.new("RGB", (cols * cw, ((len(idx) + cols - 1) // cols) * (ch + 12)), "white"); dr = ImageDraw.Draw(cs)
for i, f in enumerate(idx):
    x, y = (i % cols) * cw, (i // cols) * (ch + 12)
    cs.paste(Image.fromarray(v[f]).resize((cw, ch)), (x, y + 12)); dr.text((x + 2, y), f"{f / 30:.0f}s", fill="black")
cs.save(OUT / "contact.jpg", quality=80)

# lip flap on the tease: mouth darkness in the video vs her voice envelope, best lag
from scipy.signal import correlate
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(PRJ / "sound/s3/stems/r4/voice-mummy.wav"), "-ac", "1",
                                  "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
f0, f1 = FR["pull03"] + 4 + 16, FR["L3_end"]                  # after the pull-out has settled
env = np.array([np.sqrt(np.mean(a[int(k / 30 * 48000):int((k + 1) / 30 * 48000)] ** 2)) for k in range(f0, f1)])
full = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"select='between(n\\,{S3 + f0}\\,{S3 + f1 - 1})'",
                       "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
fv = np.frombuffer(full, np.uint8).reshape(-1, 1920, 1080).astype(np.float32)
var = fv.std(0)                                                  # the mouth is where the picture changes most
ys, xs = np.unravel_index(np.argsort(var.ravel())[-400:], var.shape)
y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
mouth = -fv[:, y0:y1, x0:x1].mean((1, 2))
m = (mouth - mouth.mean()) / (mouth.std() + 1e-9); e_ = (env - env.mean()) / (env.std() + 1e-9)
best = max(range(-4, 5), key=lambda L: float(np.mean(np.roll(m, -L)[4:-4] * e_[4:-4])))
print(f"\nlip flap tease frames {S3 + f0}-{S3 + f1}: mouth box x {x0}-{x1} y {y0}-{y1}; corr at lag 0 "
      f"{np.mean(m[4:-4] * e_[4:-4]):.2f}, best lag {best} frames ({np.mean(np.roll(m, -best)[4:-4] * e_[4:-4]):.2f})")
# loudness of the MP4 audio
r = subprocess.run(["ffmpeg", "-nostats", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
tail = r[r.rfind("Summary:"):]
print("MP4 loudness:", " ".join(tail.split()))
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0", str(mp4)],
                     capture_output=True, text=True).stdout.split()
print("streams:", dur)
