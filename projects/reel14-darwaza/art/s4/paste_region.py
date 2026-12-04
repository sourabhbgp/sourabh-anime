"""Paste only a feathered box of an edit back onto its locked base plate.
usage: paste_region.py base raw out x0 y0 x1 y1 [feather]"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
base, raw, out = sys.argv[1:4]
x0, y0, x1, y1 = map(int, sys.argv[4:8])
f = int(sys.argv[8]) if len(sys.argv) > 8 else 24
B = Image.open(base).convert('RGB')
R = Image.open(raw).convert('RGB').resize(B.size, Image.LANCZOS)
m = Image.new('L', B.size, 0)
ImageDraw.Draw(m).rectangle((x0 + f, y0 + f, x1 - f, y1 - f), fill=255)
m = m.filter(ImageFilter.GaussianBlur(f / 2))
o = Image.composite(R, B, m)
d, n = os.path.dirname(out) or '.', os.path.basename(out)
tmp = os.path.join(d, '.' + n[:-4] + '.tmp.png')
o.save(tmp); os.replace(tmp, out); print('ok', out)
