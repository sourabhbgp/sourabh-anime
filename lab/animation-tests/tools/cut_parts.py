"""Cut a ChatGPT parts sheet (parts on a flat chroma background) into transparent PNGs.

Usage: .venv-parler/bin/python cut_parts.py <sheet.png> <out-dir> [min-area]
Writes part-01.png ... (ordered top-to-bottom, left-to-right) and parts.json with each bbox,
plus contact.png (numbered) to see which is which. Background colour is sampled from the corners.
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

src, out = Path(sys.argv[1]), Path(sys.argv[2])
min_area = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
out.mkdir(parents=True, exist_ok=True)

im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
h, w, _ = im.shape
corners = np.concatenate([im[:12, :12].reshape(-1, 3), im[:12, -12:].reshape(-1, 3),
                          im[-12:, :12].reshape(-1, 3), im[-12:, -12:].reshape(-1, 3)])
bg = np.median(corners, axis=0)
dist = np.sqrt(((im - bg) ** 2).sum(axis=2))

# alpha: 0 near the background colour, 1 far from it, soft ramp in between
alpha = np.clip((dist - 40) / 60, 0, 1)
fg = ndimage.binary_opening(alpha > 0.5, iterations=2)
fg = ndimage.binary_fill_holes(fg)
labels, n = ndimage.label(fg)
boxes = ndimage.find_objects(labels)

# despill: pull the background hue out of semi-transparent edge pixels
rgb = im.copy()
a3 = alpha[..., None]
edge = (a3 > 0) & (a3 < 1)
rgb = np.where(edge, np.clip((rgb - bg * (1 - a3)) / np.maximum(a3, 1e-3), 0, 255), rgb)

# magenta despill: no pixel may be more magenta than it is green (kills the purple fringe)
m = np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]
m = np.clip(m, 0, None) * (alpha < 0.999) + np.clip(m - 25, 0, None) * (alpha >= 0.999)
rgb[..., 0] -= m
rgb[..., 2] -= m
# harden the alpha a little so the edge band stays thin
alpha = np.clip((alpha - 0.15) / 0.7, 0, 1)

parts = []
for i, sl in enumerate(boxes, 1):
    if sl is None:
        continue
    area = int((labels[sl] == i).sum())
    if area < min_area:
        continue
    parts.append((sl, i, area))
parts.sort(key=lambda p: (round(p[0][0].start / 80), p[0][1].start))

meta, contact = [], Image.open(src).convert("RGB")
draw = ImageDraw.Draw(contact)
for k, (sl, i, area) in enumerate(parts, 1):
    y0, y1 = max(sl[0].start - 4, 0), min(sl[0].stop + 4, h)
    x0, x1 = max(sl[1].start - 4, 0), min(sl[1].stop + 4, w)
    mask = ndimage.binary_dilation(labels[y0:y1, x0:x1] == i, iterations=3)
    a = (alpha[y0:y1, x0:x1] * mask * 255).astype(np.uint8)
    rgba = np.dstack([rgb[y0:y1, x0:x1].astype(np.uint8), a])
    img = Image.fromarray(rgba, "RGBA")
    img.putalpha(img.getchannel("A").filter(ImageFilter.GaussianBlur(0.6)))
    name = f"part-{k:02d}.png"
    img.save(out / name)
    meta.append({"file": name, "x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0, "area": area})
    draw.rectangle([x0, y0, x1, y1], outline=(0, 200, 0), width=3)
    draw.text((x0 + 6, y0 + 4), str(k), fill=(0, 0, 0))
(out / "parts.json").write_text(json.dumps({"sheet": src.name, "bg": bg.tolist(), "parts": meta}, indent=1))
contact.save(out / "contact.png")
print(len(meta), "parts; bg", [int(v) for v in bg])
