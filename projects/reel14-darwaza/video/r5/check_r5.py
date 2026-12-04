"""Own check of video/r5/<name>.mp4 (BUILD-R5-BRIEF.md). From the repo root:
  .venv-parler/bin/python projects/reel14-darwaza/video/r5/check_r5.py hook-s2-s3-r5
1. camera: the scale of every frame from the build's own log (<name>-cam.json): per shot start/end scale, ratio,
   speed (scale change per frame) min/max, the biggest frame-to-frame speed change; camera.png plots it.
2. transitions: frame diffs around every cut and dissolve (evenness inside a dissolve = no pop), strips.jpg.
3. black / frozen frames, safe-zone sheet, loudness and length of the MP4 (after AAC).
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
name = sys.argv[1]
mp4 = HERE / f"{name}.mp4"
OUT = HERE / "work" / f"check-{name}"; OUT.mkdir(parents=True, exist_ok=True)
sys.argv = [sys.argv[0]]
import importlib.util
spec = importlib.util.spec_from_file_location("b5", HERE / "build_r5.py"); B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

# ---------- 1. camera ----------
cam = {int(k): v for k, v in json.load(open(HERE / f"{name}-cam.json")).items()}
HK_CUTS = [0, 17, 38, 47, 95, 223]
S2_CUTS = [223, 283, 364, 403, B.J0 + B.D]
runs = {}                                            # shot label -> [(frame, scale)]
for f, ents in sorted(cam.items()):
    seen = set()
    for tag, s in ents:
        if tag in seen:
            continue                                 # the fall's smear frame logs sub-frames: keep the first
        seen.add(tag)
        if tag == "hook":
            i = max(k for k in range(5) if HK_CUTS[k] <= f); tag = ["H1", "H3", "H4 fall", "H5 thud", "H9f"][i]
        elif tag == "s2":
            i = max(k for k in range(4) if S2_CUTS[k] <= f); tag = ["S2 A", "S2 02a/b", "S2 03a/b", "S2 02c/d"][i]
        runs.setdefault(tag, []).append((f, s))
print("CAMERA (scale = full view / box width; speed = scale change per frame)")
print(f"{'shot':10s} {'frames':>11s} {'start':>7s} {'end':>7s} {'ratio':>6s} {'speed min..max (1e-4/f)':>24s} {'max jump':>9s}")
rows = []
for tag, v in runs.items():
    fr = np.array([a for a, _ in v]); sc = np.array([b for _, b in v])
    sp = np.diff(sc); acc = np.abs(np.diff(sp)) if len(sp) > 1 else np.zeros(1)
    gaps = np.diff(fr).max() if len(fr) > 1 else 1
    rows.append((tag, fr, sc))
    print(f"{tag:10s} {fr[0]:5d}-{fr[-1]:5d} {sc[0]:7.4f} {sc[-1]:7.4f} {sc[-1] / sc[0]:6.3f} "
          f"{sp.min() * 1e4:11.2f} .. {sp.max() * 1e4:6.2f}   {acc.max() * 1e4:7.3f}" + ("" if gaps == 1 else "  GAP"))
pw, ph = 1400, 420                                   # plot without matplotlib: scale (top) and speed (bottom)
im = Image.new("RGB", (pw, ph), "white"); dr = ImageDraw.Draw(im); nf = 1480
cols = [(200, 40, 40), (40, 90, 200), (30, 150, 60), (160, 60, 170)]
for k, (tag, fr, sc) in enumerate(rows):
    c = cols[k % 4]
    dr.line([(x * pw / nf, 200 - (s - 0.95) / 0.30 * 190) for x, s in zip(fr, sc)], fill=c, width=2)
    dr.text((fr[0] * pw / nf, 4 + 10 * (k % 3)), tag, fill=c)
    sp = np.diff(sc) * 1e4
    dr.line([(x * pw / nf, 410 - min(max(s, -20), 20) / 20 * 90 - 90) for x, s in zip(fr[1:], sp)], fill=c, width=2)
dr.line([(0, 320), (pw, 320)], fill=(180, 180, 180)); dr.text((4, 205), "speed 1e-4/frame (+-20, clipped); grey = 0", fill="black")
im.save(OUT / "camera.png")

# ---------- 2/3. frames ----------
W, H = 270, 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
g = v.astype(np.float32).mean(3); n = len(v)
d = np.abs(np.diff(g, axis=0)).mean((1, 2))
blk = [i for i in range(n) if g[i].mean() < 12]
print(f"\nFRAMES {n} ({n / 30:.2f} s); black {blk[:1]}..{blk[-1:]} ({len(blk)})")
print("frozen (diff<0.02, not black):", [i + 1 for i in range(len(d)) if d[i] < 0.02 and g[i + 1].mean() >= 12])
X, D = B.X, B.D
T = [("cut", 17, "H1>H3"), ("cut", 38, "fall"), ("cut", 47, "THUD"), ("cut", 95, "H9f"), ("cut", 223, "S2 open"),
     ("cut", 283, "S2 02a"), ("cut", 364, "S2 03a"), ("cut", 403, "S2 02c"),
     ("dis", B.J0, "S2>shoes"), ("dis", B.JF, "04b>b1"), ("cut", B.J1 + 1, "b3>01a"),
     ("dis", X["02f"], "01a>02f"), ("dis", X["02b"], "02f>02b"), ("cut", B.L("touch"), "02b>02c touch"),
     ("dis", X["03a"], "02c>03a"), ("dis", X["03ccu"], "03a>03c-cu SLAM"), ("dis", X["03b"], "03c-cu>03b"),
     ("dis", X["04f"], "03b>04f"), ("dis", X["04c"], "04f>04c"), ("dis", X["05a"], "04c>05a"),
     ("dis", X["05bcu"], "05a>05b-cu"), ("dis", X["05ccu"], "05b-cu>05c-cu"), ("dis", X["black"], "to black")]
print("\nTRANSITIONS  (cut: diff on the cut frame vs the max of 3 frames around; dissolve: per-frame diffs inside)")
strips = []
for kind, f, lab in T:
    if kind == "cut":
        around = [d[k - 1] for k in list(range(f - 3, f)) + list(range(f + 1, f + 4))]
        print(f"{f:5d} cut {lab:18s} step {d[f - 1]:5.1f}  around max {max(around):4.1f}")
        a, b = f - 3, f + 4
    else:
        inside = d[f - 1:f + D]                          # diffs into frames f..f+D
        out_ = [d[k - 1] for k in list(range(f - 3, f)) + list(range(f + D + 1, f + D + 4))]
        print(f"{f:5d} dissolve {D} f {lab:18s} inside {inside.min():4.1f}..{inside.max():4.1f} (max/median "
              f"{inside.max() / max(np.median(inside), 1e-6):3.1f})  outside max {max(out_):4.1f}")
        a, b = f - 2, f + D + 3
    idx = list(range(max(0, a), min(n, b), 1 if kind == "cut" else 3))
    strips.append((f"{f} {lab}", np.concatenate([v[k] for k in idx], 1)))
sw = max(s.shape[1] for _, s in strips)
sheet = Image.new("RGB", (sw // 2, len(strips) * (H // 2 + 14)), "white"); dr = ImageDraw.Draw(sheet)
for i, (lab, s) in enumerate(strips):
    sheet.paste(Image.fromarray(s).resize((s.shape[1] // 2, H // 2)), (0, i * (H // 2 + 14) + 14)); dr.text((3, i * (H // 2 + 14)), lab, fill="black")
sheet.save(OUT / "strips.jpg", quality=80)
subprocess.run(["bash", str(ROOT / ".claude/skills/reel/scripts/safe_zone_sheet.sh"), str(mp4), str(OUT / "safezone.png")], check=True)
r = subprocess.run(["ffmpeg", "-nostats", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print("\nMP4 loudness:", " ".join(r[r.rfind("Summary:"):].split()))
print("streams:", subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0", str(mp4)],
                                 capture_output=True, text=True).stdout.split())
