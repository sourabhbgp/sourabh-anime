#!/usr/bin/env python3
"""Ep 02 final v6 join (V6-BRIEF.md): opening (v6/open/frames) + brush insert, wide, close and pickup (v6/end/pre) +
the forearm shot (v6/B/frames) + the ending (v6/end/frames). Hard cuts only. Writes final/v6/render/f%04d.png (hard
links), final/timing.json and out/final-v6-nomusic.mp4 (silent picture for the mix scripts).
Run from ep02-barber: ../../../.venv-parler/bin/python final/build_v6.py"""
import json, os, shutil, subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / "v6"))
import timeline as T

B = json.load(open(H / "v6/B/timing.json")); END = json.load(open(H / "v6/end/timing.json"))
ss = END.get("snip_soft"); END["snip_soft"] = ss if isinstance(ss, list) else ([ss] if ss is not None else [])
PRE = END["pre"]
# B reframed: the boy's shock mouth sat about 40 px inside the bottom 420 px (Instagram's UI). The frame moves up 110 px
# (the bottom 220 rows, cape and trousers, stretched to fill) and gets a slow 3.5 % push so the held arm drawings never freeze.
from PIL import Image
BP = H / "v6/B/frames-post"
if BP.exists():
    shutil.rmtree(BP)
BP.mkdir()
UP = 110
for i, p in enumerate(sorted((H / "v6/B/frames").glob("f*.png"))):
    im = Image.open(p).convert("RGB")
    pad = Image.new("RGB", (1080, 1920 + UP))
    pad.paste(im.crop((0, 0, 1080, 1700)), (0, 0))
    pad.paste(im.crop((0, 1700, 1080, 1920)).resize((1080, 220 + UP), Image.BICUBIC), (0, 1700))
    z = 1.0 + 0.035 * i / max(B["frames"] - 1, 1)
    w, h = 1080 / z, 1920 / z
    x0, y0 = (1080 - w) * 0.35, UP + (1920 - h) * 0.6
    pad.resize((1080, 1920), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).save(BP / p.name)
segs = [(H / "v6/open/frames", T.N_OPEN), (H / "v6/end/pre", PRE["frames"]), (BP, B["frames"]), (H / "v6/end/frames", END["frames"])]
out = H / "v6/render"
if out.exists():
    shutil.rmtree(out)
out.mkdir()
f = 0
for d, n in segs:
    files = sorted(d.glob("f*.png"))
    assert len(files) == n, (d, len(files), n)
    for p in files:
        os.link(p, out / f"f{f:04d}.png"); f += 1
t = T.reel(B=B, END=END, PRE=dict(grab=PRE["grab"] - PRE["P"]))
assert t["total_frames"] == f, (t["total_frames"], f)
assert PRE["frames"] == 144 and PRE["P"] == 96
json.dump(t, open(H / "timing.json", "w"), indent=1)
json.dump(t, open(H / "timing-v6.json", "w"), indent=1)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", str(out / "f%04d.png"), "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p",
                str(H / "out/final-v6-nomusic.mp4")], check=True)
print("frames", f, "=", round(f / 30, 2), "s; P", t["P"], t["P_t"])
