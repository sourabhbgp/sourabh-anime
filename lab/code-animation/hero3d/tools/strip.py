#!/usr/bin/env python3
"""Contact strips from rendered clip frames.
strip.py out.png mode frames [crop=x0,y0,x1,y1] [h=height] [cols=n]   frames: 60,62,64 or 60-80:2
Crop is in 1080x1920 pixels. Each cell is labelled with its frame number."""
import sys
from PIL import Image, ImageDraw
out, mode, spec = sys.argv[1:4]
opts = dict(a.split('=') for a in sys.argv[4:])
fr = []
for part in spec.split(','):
    if '-' in part:
        r, _, st = part.partition(':')
        a, b = map(int, r.split('-'))
        fr += list(range(a, b + 1, int(st or 1)))
    else:
        fr.append(int(part))
crop = tuple(map(int, opts['crop'].split(','))) if 'crop' in opts else None
H = int(opts.get('h', 480))
cols = int(opts.get('cols', len(fr)))
cells = []
for f in fr:
    im = Image.open(f"shots/{opts.get('clip', 'anim')}-frames/{mode}/f{f:04d}.png").convert('RGB')
    if crop: im = im.crop(crop)
    im = im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
    ImageDraw.Draw(im).text((6, 4), str(f), fill=(200, 0, 0))
    cells.append(im)
w = cells[0].width
rows = (len(cells) + cols - 1) // cols
sheet = Image.new('RGB', (w * cols + 4 * (cols - 1), H * rows + 4 * (rows - 1)), (30, 30, 30))
for i, c in enumerate(cells):
    sheet.paste(c, ((i % cols) * (w + 4), (i // cols) * (H + 4)))
sheet.save(out)
print(out, sheet.size)
