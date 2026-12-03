"""contact sheet: sheet.py <dumpdir> <first frame> <last frame> <step> <out> [crop x0 y0 x1 y1] [scale]"""
import sys
from PIL import Image, ImageDraw
d, a, b, st, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
box = tuple(map(int, sys.argv[6:10])) if len(sys.argv) > 9 else None
sc = float(sys.argv[10]) if len(sys.argv) > 10 else 0.25
ims = []
for f in range(a, b + 1, st):
    im = Image.open(f"{d}/f{f:04d}.png")
    if box:
        im = im.crop(box)
    im = im.resize((int(im.width * sc), int(im.height * sc)))
    ImageDraw.Draw(im).text((4, 4), f"{f} {f/30:.2f}", fill=(255, 255, 0))
    ims.append(im)
cols = min(6, len(ims))
rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (cols * ims[0].width, rows * ims[0].height))
for i, im in enumerate(ims):
    S.paste(im, ((i % cols) * im.width, (i // cols) * im.height))
S.save(out)
