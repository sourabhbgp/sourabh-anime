import sys
from PIL import Image, ImageDraw, ImageFont
f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 22)
for p in sys.argv[2:]:
    im = Image.open(p).convert("RGB"); sc = 0.5; im = im.resize((int(im.width * sc), int(im.height * sc))); d = ImageDraw.Draw(im)
    for x in range(0, 1441, 80): d.line([(x * sc, 0), (x * sc, im.height)], fill=(255, 0, 0) if x % 400 == 0 else (255, 90, 90), width=1)
    for y in range(0, 2700, 80): d.line([(0, y * sc), (im.width, y * sc)], fill=(255, 0, 0) if y % 400 == 0 else (255, 90, 90), width=1)
    for x in range(0, 1441, 160):
        for y in range(0, 2700, 400): d.text((x * sc + 2, y * sc + 2), f"{x},{y}", font=f, fill=(255, 255, 0))
    im.save(sys.argv[1] + "/" + p.split("/")[-1].replace("-hd.png", "-g.jpg"), quality=85)
