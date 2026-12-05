"""Own check of video/r6/<name>.mp4 (BUILD-R6-BRIEF.md). From the repo root:
  .venv-parler/bin/python projects/reel14-darwaza/video/r6/check_r6.py hook-s4-r6
1. camera: per shot start/end scale and speed from the build's log (<name>-cam.json); camera.png plots the speed.
2. joins: frame diffs around every cut and dissolve; strips.jpg steps each one.
3. lip flap: open/closed counts per talking shot (the build's states) + mouth crops from the MP4 (mouths.jpg).
4. black / frozen frames, safe-zone sheet, loudness and length of the MP4 (after AAC).
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
name = sys.argv[1]
mp4 = HERE / f"{name}.mp4"
OUT = HERE / "work" / f"check-{name}"
OUT.mkdir(parents=True, exist_ok=True)
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("b6", HERE / "build_r6.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
S3, S4, FR = B.F_S3, B.F_S4, B.FR
NF = B.NF

# ---------- 1. camera ----------
cam = {int(k): v for k, v in json.load(open(HERE / f"{name}-cam.json")).items()}
HK_CUTS, HK_N = [0, 17, 38, 47, 95], ["H1", "H3", "H4 fall", "H5 thud", "H9f"]
S2_CUTS, S2_N = [202, 262, 343, 382], ["S2 A", "S2 02a/b", "S2 03a/b", "S2 02c/d"]
runs = {}
for f, ents in sorted(cam.items()):
    seen = set()
    for tag, s in ents:
        if tag in seen:
            continue                                   # the fall's smear frame logs sub-frames: keep the first
        seen.add(tag)
        if tag == "hook":
            tag = HK_N[max(k for k in range(5) if HK_CUTS[k] <= f)]
        elif tag == "s2":
            tag = S2_N[max(k for k in range(4) if S2_CUTS[k] <= f)]
        runs.setdefault(tag, []).append((f, s))
print("CAMERA (scale = full view / box width; speed = scale change per frame, 1e-4)")
print(f"{'shot':10s} {'frames':>11s} {'start':>7s} {'end':>7s} {'push':>6s} {'speed min..max':>16s} {'max step':>9s}")
rows = []
for tag, v in runs.items():
    fr = np.array([a for a, _ in v]); sc = np.array([b for _, b in v])
    sp = np.diff(sc); acc = np.abs(np.diff(sp)) if len(sp) > 1 else np.zeros(1)
    gap = "" if len(fr) < 2 or np.diff(fr).max() == 1 else "  GAP"
    rows.append((tag, fr, sc))
    print(f"{tag:10s} {fr[0]:5d}-{fr[-1]:5d} {sc[0]:7.4f} {sc[-1]:7.4f} {sc[-1] / sc[0]:6.3f} "
          f"{sp.min() * 1e4:7.2f} .. {sp.max() * 1e4:6.2f}   {acc.max() * 1e4:7.3f}{gap}")
pw, ph = 1900, 300
im = Image.new("RGB", (pw, ph), "white"); dr = ImageDraw.Draw(im)
cols = [(200, 40, 40), (40, 90, 200), (30, 150, 60), (160, 60, 170)]
y0 = 250
for lv in (0, 1, 2, 3, 4):
    dr.line([(0, y0 - lv * 50), (pw, y0 - lv * 50)], fill=(225, 225, 225)); dr.text((2, y0 - lv * 50 - 11), f"{lv}e-4", fill="grey")
dr.line([(0, y0 - 150), (pw, y0 - 150)], fill=(255, 170, 170))
for k, (tag, fr, sc) in enumerate(rows):
    c = cols[k % 4]
    sp = np.diff(sc) * 1e4
    if len(sp):
        dr.line([(x * pw / NF, y0 - min(max(s, -0.8), 4.8) * 50) for x, s in zip(fr[1:], sp)], fill=c, width=2)
    dr.text((fr[0] * pw / NF, 8 + 11 * (k % 4)), tag, fill=c)
dr.text((4, 270), "per-frame camera speed (scale/frame, 1e-4); red line = 3e-4, the one rate; H4/H5 off the chart "
        "(approved action)", fill="black")
im.save(OUT / "camera.png")

# ---------- 2. joins ----------
W, H = 270, 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt",
                      "rgb24", "-"], capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
g = v.astype(np.float32).mean(3); n = len(v)
d = np.abs(np.diff(g, axis=0)).mean((1, 2))
blk = [i for i in range(n) if g[i].mean() < 12]
print(f"\nFRAMES {n} ({n / 30:.2f} s); black {blk[:1]}..{blk[-1:]} ({len(blk)})")
print("frozen (diff<0.02, not black):", [i + 1 for i in range(len(d)) if d[i] < 0.02 and g[i + 1].mean() >= 12])
L = lambda key: S3 + FR[key]
T = [("cut", 17, "H1>H3"), ("cut", 38, "fall"), ("cut", 47, "THUD"), ("cut", 95, "H9f"),
     ("cut", 202, "bloom>S2 (bloom)"), ("dis7", 214, "S2 Mummy in (00a)"), ("dis", 231, "S2 00a>00b"),
     ("cut", 262, "S2 02a (bolt)"), ("cut", 343, "S2 03a Ungli"), ("cut", 382, "S2 02c jump"),
     ("dis", B.J0, "hug>shoes"), ("dis", B.JF, "04b>b1 TIME"), ("cut", B.JB2, "b1>b2 foot"),
     ("cut", B.JB3, "b2>b3 step"), ("cut", L("s01a"), "b3>01a honk"), ("cut", L("s02f"), "01a>02f"),
     ("cut", L("s02b"), "02f>feet"), ("cut", L("touch"), "02b>02c touch"), ("cut", L("s03a"), "02c>03a"),
     ("cut", L("cab_door"), "03a>03c-cu SLAM"), ("cut", L("L3"), "03c-cu>03b Aaoge"), ("cut", L("L4"), "03b>04f laugh"),
     ("cut", L("wide"), "04f>04c"), ("cut", L("ungli"), "04c>05a ungli"), ("cut", L("smile"), "05a>05b-cu"),
     ("dis", S3 + B.X05C, "05b-cu>05c-cu feat"), ("dis", S4, "S3>S4 TIME"), ("dis", S4 + 110, "S4 1>1b"),
     ("cut", S4 + 156, "1b>2 gust"), ("cut", S4 + 186, "02c>02a Mummy!"), ("cut", S4 + 260, "2>3 her room"),
     ("dis12", S4 + 290, "03c>03a face only"), ("cut", S4 + 338, "03a>03b"), ("dis30", S4 + B.S4_END, "to black")]
print("\nJOINS (cut: diff on the cut frame vs max of 3 around; dissolve: per-frame diffs inside)")
strips = []
for kind, f, lab in T:
    if kind == "cut":
        around = [d[k - 1] for k in list(range(f - 3, f)) + list(range(f + 1, f + 4))]
        print(f"{f:5d} cut       {lab:20s} step {d[f - 1]:5.1f}  around max {max(around):4.1f}")
        a, b, st = f - 3, f + 4, 1
    else:
        nn = {"dis": B.D, "dis7": 7, "dis12": 12, "dis30": 30}[kind]
        inside = d[f - 1:f + nn]
        print(f"{f:5d} dissolve {nn:2d} {lab:20s} inside {inside.min():4.1f}..{inside.max():4.1f} "
              f"(max/median {inside.max() / max(np.median(inside), 1e-6):3.1f})")
        a, b, st = f - 2, f + nn + 3, max(1, nn // 7)
    idx = list(range(max(0, a), min(n, b), st))
    strips.append((f"{f} {lab}", np.concatenate([v[k] for k in idx], 1)))
sw = max(s.shape[1] for _, s in strips)
sheet = Image.new("RGB", (sw // 2, len(strips) * (H // 2 + 14)), "white"); dr = ImageDraw.Draw(sheet)
for i, (lab, s) in enumerate(strips):
    sheet.paste(Image.fromarray(s).resize((s.shape[1] // 2, H // 2)), (0, i * (H // 2 + 14) + 14))
    dr.text((3, i * (H // 2 + 14)), lab, fill="black")
sheet.save(OUT / "strips.jpg", quality=80)

# ---------- 3. lip flap ----------
print("\nLIP FLAP (open / closed frames in each talking shot; flips = mouth changes)")
TALK = [("S3 03b tease (Mummy)", B.LIP_M, FR["L3"], FR["L4"] - 1, S3, (0.25, 0.42, 0.45, 0.55)),
        ("S3 04f/g laugh (Beta)", B.LIP_B, FR["L4"], FR["wide"] - 1, S3, (0.40, 0.30, 0.75, 0.55)),
        ("S4 02a/b Pahunch (Beta)", B.LIP_4, 186, 233, S4, (0.30, 0.30, 0.65, 0.45))]
mouths = []
for lab, states, a, b, off, box in TALK:
    o = [1 if B.st(states, k) >= 2 else 0 for k in range(a, b + 1)]
    print(f"  {lab:26s} frames {off + a}-{off + b}: open {sum(o)}, closed {len(o) - sum(o)}, flips {int(np.abs(np.diff(o)).sum())}")
    x0, y0, x1, y1 = int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)
    mouths.append(np.concatenate([v[off + k, y0:y1, x0:x1] for k in range(a, min(b + 1, a + 24))], 1))
mw = max(m.shape[1] for m in mouths)
ms = Image.new("RGB", (mw, sum(m.shape[0] for m in mouths)), "white"); y = 0
for m in mouths:
    ms.paste(Image.fromarray(m), (0, y)); y += m.shape[0]
ms.save(OUT / "mouths.jpg", quality=85)

# ---------- 4. safe zone, loudness, length ----------
subprocess.run(["bash", str(ROOT / ".claude/skills/reel/scripts/safe_zone_sheet.sh"), str(mp4), str(OUT / "safezone.png")],
               check=True)
r = subprocess.run(["ffmpeg", "-nostats", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
print("\nMP4 loudness:", " ".join(r[r.rfind("Summary:"):].split()))
print("streams:", subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0",
                                  str(mp4)], capture_output=True, text=True).stdout.split())
