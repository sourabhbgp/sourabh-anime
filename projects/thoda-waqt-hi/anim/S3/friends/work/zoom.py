import sys
from PIL import Image, ImageDraw
src, x0, y0, x1, y1, k, out = sys.argv[1], *map(int, sys.argv[2:7]), sys.argv[7]
im = Image.open(src).convert("RGB").crop((x0, y0, x1, y1)).resize(((x1-x0)*k, (y1-y0)*k), Image.NEAREST)
d = ImageDraw.Draw(im)
for x in range(x0, x1):
    if x % 5 == 0:
        d.line([((x-x0)*k, 0), ((x-x0)*k, im.size[1])], fill=(0, 255, 255) if x % 10 == 0 else (0, 120, 120), width=1)
        if x % 10 == 0: d.text(((x-x0)*k+2, 2), str(x), fill=(255, 255, 0))
for y in range(y0, y1):
    if y % 5 == 0:
        d.line([(0, (y-y0)*k), (im.size[0], (y-y0)*k)], fill=(0, 255, 255) if y % 10 == 0 else (0, 120, 120), width=1)
        if y % 10 == 0: d.text((2, (y-y0)*k+2), str(y), fill=(255, 255, 0))
im.save(out)
