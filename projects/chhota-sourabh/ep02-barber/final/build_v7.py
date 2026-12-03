#!/usr/bin/env python3
"""Ep 02 final v7 join (BASELINE-BRIEF.md, v6 by subtraction): the 3.5 s one-plate opening (v7/open/frames) + v6 from
the brush insert on, unchanged: brush insert, wide, close and pickup (v6/end/pre), the forearm shot as v6 framed it
(v6/B/frames-post, written by build_v6.py), the ending (v6/end/frames). Hard cuts only. Writes final/v7/render/f%04d.png
(hard links), final/timing.json (+ timing-v7.json) and out/final-v7-nomusic.mp4 (silent picture for the mix).
Run from ep02-barber: ../../../.venv-parler/bin/python final/build_v7.py"""
import json, os, shutil, subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / "v7"))
import timeline7 as T

B = json.load(open(H / "v6/B/timing.json")); END = json.load(open(H / "v6/end/timing.json"))
PRE = END["pre"]
assert PRE["frames"] == 144 and PRE["P"] == 96
segs = [(H / "v7/open/frames", T.N_OPEN), (H / "v6/end/pre", PRE["frames"]), (H / "v6/B/frames-post", B["frames"]), (H / "v6/end/frames", END["frames"])]
out = H / "v7/render"
if out.exists():
    shutil.rmtree(out)
out.mkdir()
f = 0
for d, n in segs:
    files = sorted(d.glob("f*.png"))
    assert len(files) == n, (d, len(files), n)
    for p in files:
        os.link(p, out / f"f{f:04d}.png"); f += 1
t = T.reel(B=B, END=END, PRE=PRE)
assert t["total_frames"] == f, (t["total_frames"], f)
json.dump(t, open(H / "timing.json", "w"), indent=1)
json.dump(t, open(H / "timing-v7.json", "w"), indent=1)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", str(out / "f%04d.png"), "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p",
                str(H / "out/final-v7-nomusic.mp4")], check=True)
print("frames", f, "=", round(f / 30, 2), "s; P", t["P"], t["P_t"], "song src at 0", t["song_src_at_0"])
