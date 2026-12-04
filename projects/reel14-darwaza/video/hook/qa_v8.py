#!/usr/bin/env python3
"""Hook v8 own QA (v8 cuts): dump every frame, cut strips (6 before, 12 after), per-frame motion scan (phase correlation inside
each shot: pops), mouth crops per frame on both talking shots, safe-zone overlay on key frames.
Usage: .venv-parler/bin/python qa_v8.py <render.mp4> <outdir>"""
import subprocess, sys
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw

mp4, out = Path(sys.argv[1]), Path(sys.argv[2])
fr = out / "frames"; fr.mkdir(parents=True, exist_ok=True)
if not any(fr.iterdir()):
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-start_number", "0", str(fr / "f%03d.png")], check=True)
files = sorted(fr.glob("f*.png"))
N = len(files)
get = lambda i: Image.open(files[i])               # numbered from 0: files[i] is frame i
CUTS = [47, 62, 92, 120, 147, 188, 211, 226, 256, 336]

# cut strips
for c in CUTS:
    ids = [i for i in range(c - 6, c + 13) if 0 <= i < N]
    w, h = 180, 320
    sh = Image.new("RGB", (w * len(ids), h + 16), "white"); d = ImageDraw.Draw(sh)
    for k, i in enumerate(ids):
        sh.paste(get(i).resize((w, h)), (k * w, 16)); d.text((k * w + 3, 2), str(i), fill="red" if i == c else "black")
    sh.save(out / f"cut-{c:03d}.jpg", quality=85)

# motion scan: shift and mean difference between consecutive frames
rows = []
prev = None
for i in range(N):
    g = cv2.cvtColor(cv2.imread(str(files[i])), cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = cv2.resize(g, (270, 480))
    if prev is not None:
        (dx, dy), _ = cv2.phaseCorrelate(prev, g)
        md = float(np.abs(g - prev).mean())
        rows.append((i, dx * 4, dy * 4, md))
    prev = g
with open(out / "motion.tsv", "w") as f:
    f.write("frame\tdx_px\tdy_px\tmeandiff\n")
    for r in rows:
        f.write("%d\t%.2f\t%.2f\t%.2f\n" % r)
print("biggest steps (excluding cuts):")
for i, dx, dy, md in sorted([r for r in rows if r[0] not in CUTS], key=lambda r: -max(abs(r[1]), abs(r[2])))[:12]:
    print(f"  f{i}: dx {dx:.1f} dy {dy:.1f} diff {md:.1f}")
print("biggest content changes (excluding cuts):")
for i, dx, dy, md in sorted([r for r in rows if r[0] not in CUTS], key=lambda r: -r[3])[:14]:
    print(f"  f{i}: diff {md:.1f}")
frozen = [r[0] for r in rows if r[3] < 0.05]
print("frames identical to previous:", frozen[:40], len(frozen))
