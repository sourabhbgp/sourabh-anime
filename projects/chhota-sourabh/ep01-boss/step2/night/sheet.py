"""sheet.py out.png x0 y0 x1 y1 scale img... : side-by-side crops with labels"""
import sys
from PIL import Image, ImageDraw
out, x0, y0, x1, y1, sc = sys.argv[1], *map(int, sys.argv[2:6]), float(sys.argv[6])
ims = sys.argv[7:]
w, h = int((x1 - x0) * sc), int((y1 - y0) * sc)
cols = min(len(ims), 4); rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (cols * w, rows * (h + 18)), "white"); d = ImageDraw.Draw(S)
for i, p in enumerate(ims):
    im = Image.open(p).convert("RGB")
    if im.size != (941, 1672): im = im.resize((941, 1672))
    c = im.crop((x0, y0, x1, y1)).resize((w, h), Image.LANCZOS)
    S.paste(c, ((i % cols) * w, (i // cols) * (h + 18) + 18)); d.text(((i % cols) * w + 4, (i // cols) * (h + 18) + 3), p.split('/')[-1], fill="black")
S.save(out)
