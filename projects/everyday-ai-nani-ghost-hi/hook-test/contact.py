"""Contact sheet of frames pulled from an MP4 (or PNG stills), labelled, with the safe-zone lines.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/contact.py <video.mp4> <out.png> label=t [label=t ...]
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

src, out, items = sys.argv[1], sys.argv[2], sys.argv[3:]
TW, TH, COLS = 360, 640, 6
tiles = []
for it in items:
    label, t = it.rsplit("=", 1)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", t, "-i", src, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    im = Image.fromarray(np.frombuffer(raw[:1080 * 1920 * 3], np.uint8).reshape(1920, 1080, 3)).resize((TW, TH))
    d = ImageDraw.Draw(im)
    s = TW / 1080
    for y in (230, 1500):
        d.line([(0, y * s), (TW, y * s)], fill=(255, 60, 60))
    d.line([(940 * s, 900 * s), (940 * s, 1500 * s)], fill=(255, 60, 60))
    for x in (60,):
        d.line([(x * s, 0), (x * s, TH)], fill=(255, 60, 60))
    d.rectangle([0, 0, TW, 22], fill=(0, 0, 0))
    d.text((6, 4), f"{label}  {t}s", fill=(255, 255, 120))
    tiles.append(im)
rows = (len(tiles) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * TW, rows * TH), (40, 40, 40))
for i, im in enumerate(tiles):
    sheet.paste(im, ((i % COLS) * TW, (i // COLS) * TH))
sheet.save(out)
print(out, sheet.size)
