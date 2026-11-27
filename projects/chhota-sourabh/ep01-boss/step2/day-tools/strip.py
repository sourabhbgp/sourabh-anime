#!/usr/bin/env python3
"""strip.py SHOT x0 y0 x1 y1 OUT [step_frames] [beat]: crop of the shot's seq every N frames, labelled time (+word)."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
EP = Path(__file__).resolve().parents[2]
T = json.load(open(EP / "audio/timing-A3.json"))
sid = sys.argv[1]; box = tuple(int(v) for v in sys.argv[2:6]); out = sys.argv[6]
step = int(sys.argv[7]) if len(sys.argv) > 7 else 2
beat = {b["id"]: b for b in T["beats"]}.get(sys.argv[8]) if len(sys.argv) > 8 else None
s = {x["id"]: x for x in T["shots"]}[sid]
seq = json.load(open(EP / "step2/shots" / sid / "seq.json"))
tiles = []
f = round(s["start"] * 30)
while f < round(s["end"] * 30):
    t = f / 30
    e = [e for e in seq if e["from"] <= t + 1e-6][-1]
    c = Image.open(EP / "step2/shots" / sid / e["img"]).convert("RGB").crop(box)
    c = c.resize((120, round(120 * c.height / c.width)))
    lab = Image.new("RGB", (120, c.height + 26), "white"); lab.paste(c, (0, 26))
    w = ""
    if beat:
        for x in beat["words"]:
            if x["s"] <= t <= x["e"]:
                w = x["w"]
    d = ImageDraw.Draw(lab); d.text((2, 2), f"{t:.2f}", fill="black")
    if w: d.text((50, 2), "WORD", fill="red")
    tiles.append(lab); f += step
cols = 14
rows = (len(tiles) + cols - 1) // cols
h = tiles[0].height
sh = Image.new("RGB", (cols * 122, rows * (h + 2)), "grey")
for i, tl in enumerate(tiles):
    sh.paste(tl, ((i % cols) * 122, (i // cols) * (h + 2)))
sh.save(out)
