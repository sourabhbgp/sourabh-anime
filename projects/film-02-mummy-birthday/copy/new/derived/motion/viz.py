#!/usr/bin/env python3
"""viz: draw the motion CFG (steam sources and rise, mote bands and face exclusions, flicker ellipses) on the panels
-> render/motion/viz-<sid>.jpg.  python3 new/derived/motion/viz.py [sids]"""
import os, re, sys, math
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import patch as M
OUT = os.path.join(M.COPY, "render/motion"); os.makedirs(OUT, exist_ok=True)
def panel_of(html, sid, s):
    i, j = M.shot_span(html, sid, s); return re.compile(r'<img class="panel" src="assets/([^"]+)"').search(html, i, j).group(1)
for sid in (sys.argv[1:] or list(M.CFG)):
    html = open(os.path.join(M.WIDE, sid + ".html")).read(); cfg = M.CFG[sid]; tiles = []
    items = [(c["shot"], "steam", c) for c in cfg.get("steam", [])] + [(c["shot"], "motes", c) for c in cfg.get("motes", [])] + \
            [(c["shot"], "flicker", c) for c in cfg.get("flicker", [])]
    for s, kind, c in items:
        im = Image.open(os.path.join(M.COPY, panel_of(html, sid, s))).convert("RGB").resize((1920, 1081)).crop((0, 0, 1920, 1080))
        d = ImageDraw.Draw(im)
        if kind == "steam":
            x0, x1 = c["x"]; y = c["y"]; r1 = c["rise"][1]; dr0, dr1 = c["drift"]; w, h = c["size"]
            d.rectangle([x0 - w / 2, y - r1 - h * 0.65, x1 + w / 2 + max(0, dr1), y + h * 0.35], outline=(0, 255, 255), width=3)
            d.line([x0, y, x1, y], fill=(255, 0, 0), width=5)
            if c["haze"]: hx, hy, hw, hh, _ = c["haze"]; d.ellipse([hx - hw / 2, hy - hh / 2, hx + hw / 2, hy + hh / 2], outline=(255, 255, 0), width=2)
        elif kind == "motes":
            (ax, ay), (bx, by), w = c["a"], c["b"], c["w"]; L = math.hypot(bx - ax, by - ay); nx, ny = -(by - ay) / L * w / 2, (bx - ax) / L * w / 2
            d.polygon([(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], outline=(0, 255, 255), width=4)
            for ex, ey, er in c["ex"]: d.ellipse([ex - er, ey - er, ex + er, ey + er], outline=(255, 0, 0), width=4)
        else:
            m = re.search(r"ellipse ([\d.]+)px ([\d.]+)px at ([\d.]+)px ([\d.]+)px", c["grad"]); rx, ry, cx, cy = map(float, m.groups())
            d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=(0, 255, 255), width=4)
        d.text((10, 10), f"{sid}-{s} {kind}", fill=(255, 255, 0)); tiles.append(im.resize((640, 360)))
    cols = 3; sheet = Image.new("RGB", (640 * cols, 360 * ((len(tiles) + cols - 1) // cols)))
    for k, t in enumerate(tiles): sheet.paste(t, ((k % cols) * 640, (k // cols) * 360))
    sheet.save(os.path.join(OUT, f"viz-{sid}.jpg"), quality=85); print(sid, len(tiles))
