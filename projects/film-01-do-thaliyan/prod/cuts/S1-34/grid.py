"""grid.py <rgba or rgb png> x0 y0 x1 y1 out [k]: a crop with a 25 px coordinate grid, to read positions by eye."""
import sys, numpy as np
from PIL import Image, ImageDraw
p, x0, y0, x1, y1, out = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]; k = int(sys.argv[7]) if len(sys.argv) > 7 else 2
im = Image.open(p)
if im.mode == 'RGBA':
    a = np.asarray(im.split()[3]); ys, xs = np.where(a > 128); print('solid bbox', xs.min(), ys.min(), xs.max(), ys.max())
    bg = Image.new('RGB', im.size, (255, 0, 255)); bg.paste(im, mask=im.split()[3]); im = bg
c = im.convert('RGB').crop((x0, y0, x1, y1)).resize(((x1 - x0) * k, (y1 - y0) * k), Image.LANCZOS); d = ImageDraw.Draw(c)
for x in range((x0 // 25 + 1) * 25, x1, 25):
    d.line([((x - x0) * k, 0), ((x - x0) * k, (y1 - y0) * k)], fill=(255, 255, 0) if x % 100 == 0 else (255, 255, 255), width=1)
    if x % 50 == 0: d.text(((x - x0) * k + 2, 2), str(x), fill=(255, 255, 0))
for y in range((y0 // 25 + 1) * 25, y1, 25):
    d.line([(0, (y - y0) * k), ((x1 - x0) * k, (y - y0) * k)], fill=(255, 255, 0) if y % 100 == 0 else (255, 255, 255), width=1)
    if y % 50 == 0: d.text((2, (y - y0) * k + 2), str(y), fill=(255, 255, 0))
c.save(out, quality=90)
