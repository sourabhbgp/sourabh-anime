"""strip of shot-61 drawings: face crop at 2x, plus the whole frame at 1080 wide and 360 wide (face cut out)"""
import sys; sys.path.insert(0, "tools")
from a61 import *
names = sys.argv[2:]; out = sys.argv[1]
tiles = []
for n in names:
    im = Image.open(S456 / "shots/61" / f"{n}.png").convert("RGB")
    z = im.crop((300, 700, 620, 960)).resize((640, 520), Image.LANCZOS)
    p1 = im.resize((1080, 1921), Image.LANCZOS).crop((345, 805, 712, 1103))        # phone 1080 wide, face area
    p3 = im.resize((360, 640), Image.LANCZOS).crop((115, 268, 237, 368)).resize((244, 200), Image.NEAREST)
    t = Image.new("RGB", (640, 520 + 300), "black"); t.paste(z, (0, 0)); t.paste(p1, (0, 520)); t.paste(p3, (380, 520))
    tiles.append(t)
c = Image.new("RGB", (sum(t.width + 6 for t in tiles), 820), "red"); x = 0
for t in tiles:
    c.paste(t, (x, 0)); x += t.width + 6
c.save(out); print(out)
