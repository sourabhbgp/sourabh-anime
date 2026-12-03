#!/usr/bin/env python3
"""Ep 02 final v9 join (V9-BRIEF.md): v9/open/frames + v9/end/pre (02 insert, 03W, 03c, A) + v9/B/frames-post
+ v9/end/frames (C, D, E, last). Hard cuts only. Writes final/v9/render/f%04d.png (hard links), timing-v9.json,
out/final-v9-nomusic.mp4 (silent picture) and out/final-v9-sheet.jpg (every 9th frame).
v7 and v8 files are untouched (final/timing.json is not written).
Run from ep02-barber: uv run --with opencv-python-headless --with numpy python final/build_v9.py"""
import json, os, shutil, subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / "v9"))
import timeline9 as T

st, total = T.starts()
segs = [(H / "v9/open/frames", T.N_OPEN), (H / "v9/end/pre", T.N_INS + T.N_WIDE + T.N_CLOSE + T.N_A),
        (H / "v9/B/frames-post", T.N_B), (H / "v9/end/frames", T.N_C + T.N_D + T.N_E + T.N_LAST)]
out = H / "v9/render"
if out.exists():
    shutil.rmtree(out)
out.mkdir()
f = 0
for d, n in segs:
    files = sorted(d.glob("f*.png"))
    assert len(files) == n, (d, len(files), n)
    for p in files:
        os.link(p, out / f"f{f:04d}.png"); f += 1
t = T.reel()
assert t["total_frames"] == f == total, (t["total_frames"], f)
json.dump(t, open(H / "timing-v9.json", "w"), indent=1)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", str(out / "f%04d.png"), "-c:v", "libx264", "-crf", "15",
                "-pix_fmt", "yuv420p", str(H / "out/final-v9-nomusic.mp4")], check=True)
import cv2, numpy as np  # noqa: E402
ims = []
for i in range(0, f, 9):
    im = cv2.resize(cv2.imread(str(out / f"f{i:04d}.png")), (180, 320), interpolation=cv2.INTER_AREA)
    cv2.rectangle(im, (0, 0), (92, 16), (0, 0, 0), -1)
    cv2.putText(im, f"{i} {i / 30:.2f}s", (2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (255, 255, 255), 1)
    ims.append(im)
while len(ims) % 13:
    ims.append(np.zeros_like(ims[0]))
cv2.imwrite(str(H / "out/final-v9-sheet.jpg"), np.vstack([np.hstack(ims[r:r + 13]) for r in range(0, len(ims), 13)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
print("frames", f, "=", round(f / 30, 2), "s; P", t["P"], t["P_t"], "song src at 0", t["song_src_at_0"])
