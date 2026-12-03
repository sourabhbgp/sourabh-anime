#!/usr/bin/env python3
"""Ep 02 final v8 join (v7 with hair treatment B on every face; CHANGES-v8.md). Same segments, frame counts and timing
as v7 (asserted against timing-v7.json): the v8 opening (v8/open/frames), the v8 pre frames (v8/end/pre: brush insert,
wide, close, pickup), the forearm shot (v8/B/frames, reframed exactly as build_v6.py did), the v8 ending (v8/end/frames).
Sound is v7's, untouched: the v7 mix WAVs (out/mix-clean-v7.wav, out/mix-preview-v7.wav) muxed as v7 did.
Writes final/v8/render/f%04d.png (hard links), out/final-v8-nomusic.mp4 (silent), out/final-v8-nomusic-clean.mp4,
out/preview-sarjo-v8.mp4, out/final-v8-sheet.jpg.
Run from ep02-barber: ../../../.venv-parler/bin/python final/build_v8.py"""
import json, os, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / "v7"))
import timeline7 as T

B = json.load(open(H / "v8/B/timing.json")); END = json.load(open(H / "v8/end/timing.json"))
PRE = END["pre"]
assert PRE["frames"] == 144 and PRE["P"] == 96
# the forearm shot reframed as build_v6.py (up 110 px, bottom 220 rows stretched, slow 3.5 % push)
BP = H / "v8/B/frames-post"
if BP.exists():
    shutil.rmtree(BP)
BP.mkdir()
UP = 110
for i, p in enumerate(sorted((H / "v8/B/frames").glob("f*.png"))):
    im = Image.open(p).convert("RGB")
    pad = Image.new("RGB", (1080, 1920 + UP))
    pad.paste(im.crop((0, 0, 1080, 1700)), (0, 0))
    pad.paste(im.crop((0, 1700, 1080, 1920)).resize((1080, 220 + UP), Image.BICUBIC), (0, 1700))
    z = 1.0 + 0.035 * i / max(B["frames"] - 1, 1)
    w, h = 1080 / z, 1920 / z
    x0, y0 = (1080 - w) * 0.35, UP + (1920 - h) * 0.6
    pad.resize((1080, 1920), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).save(BP / p.name)
segs = [(H / "v8/open/frames", T.N_OPEN), (H / "v8/end/pre", PRE["frames"]), (BP, B["frames"]), (H / "v8/end/frames", END["frames"])]
out = H / "v8/render"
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
t7 = json.load(open(H / "timing-v7.json"))
assert t == t7, "v8 timing differs from v7"
assert t["total_frames"] == f == 463, f
O = H / "out"
vid = O / "final-v8-nomusic.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", str(out / "f%04d.png"), "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", str(vid)], check=True)
TOTAL = f / 30
for a, o in ((O / "mix-clean-v7.wav", O / "final-v8-nomusic-clean.mp4"), (O / "mix-preview-v7.wav", O / "preview-sarjo-v8.mp4")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(a), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", f"{TOTAL}", str(o)], check=True)
    print("out", o)
# sheet: every 9th frame
picks = list(range(0, f, 9))
th = [Image.open(out / f"f{i:04d}.png").resize((180, 320)) for i in picks]
cols = 13; rows = (len(th) + cols - 1) // cols
sh = Image.new("RGB", (cols * 180, rows * 320), "white"); d = ImageDraw.Draw(sh)
for k, (im, i) in enumerate(zip(th, picks)):
    x, y = (k % cols) * 180, (k // cols) * 320
    sh.paste(im, (x, y)); d.text((x + 4, y + 4), f"{i} {i/30:.2f}s", fill=(255, 0, 0))
sh.save(O / "final-v8-sheet.jpg", quality=85)
print("frames", f, "=", round(TOTAL, 2), "s; P", t["P"], t["P_t"])
