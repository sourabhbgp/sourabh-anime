#!/usr/bin/env python3
"""grid.py in.png out.png [x0 y0 x1 y1] [scale]: crop (optional) with a coordinate grid every 50 px (board pixels)."""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert("RGB")
box = tuple(int(v) for v in sys.argv[3:7]) if len(sys.argv) >= 7 else (0, 0, *im.size)
sc = float(sys.argv[7]) if len(sys.argv) >= 8 else 0.5
c = im.crop(box).resize((round((box[2]-box[0])*sc), round((box[3]-box[1])*sc)))
d = ImageDraw.Draw(c)
for x in range((box[0]//50+1)*50, box[2], 50):
    X = (x-box[0])*sc; d.line([(X,0),(X,c.height)], fill=(255,0,0) if x % 100 == 0 else (255,180,180), width=1)
    if x % 100 == 0: d.text((X+2, 2), str(x), fill=(255,0,0))
for y in range((box[1]//50+1)*50, box[3], 50):
    Y = (y-box[1])*sc; d.line([(0,Y),(c.width,Y)], fill=(0,0,255) if y % 100 == 0 else (180,180,255), width=1)
    if y % 100 == 0: d.text((2, Y+2), str(y), fill=(0,0,255))
c.save(sys.argv[2])
