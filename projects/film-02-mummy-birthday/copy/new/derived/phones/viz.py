import sys, json
from PIL import Image, ImageDraw
plate, cj, out = sys.argv[1], sys.argv[2], sys.argv[3]
c = json.loads(cj)
im = Image.open(plate).convert("RGB"); d = ImageDraw.Draw(im)
d.line([tuple(p) for p in c] + [tuple(c[0])], fill=(255, 0, 0), width=2)
for p in c: d.ellipse([p[0]-4, p[1]-4, p[0]+4, p[1]+4], outline=(0, 255, 0), width=2)
xs=[p[0] for p in c]; ys=[p[1] for p in c]
im.crop((int(min(xs))-60, int(min(ys))-60, int(max(xs))+60, int(max(ys))+60)).save(out)
