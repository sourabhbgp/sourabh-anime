import sys; sys.path.insert(0,'.')
from lib import *
from PIL import ImageDraw
def gridimg(path, out, y1=1000, s=0.75):
    im = Image.open(path).convert("RGB")
    if im.size != (W, H): im = im.resize((W, H))
    im = im.crop((0, 0, W, y1)).resize((int(W * s), int(y1 * s)))
    d = ImageDraw.Draw(im)
    for x in range(0, W, 50):
        d.line([(x * s, 0), (x * s, im.height)], fill=(0, 255, 255) if x % 100 == 0 else (0, 120, 255), width=1)
        if x % 100 == 0: d.text((x * s + 2, 2), str(x), fill=(255, 255, 0))
    for y in range(0, y1, 50):
        d.line([(0, y * s), (im.width, y * s)], fill=(0, 255, 255) if y % 100 == 0 else (0, 120, 255), width=1)
        if y % 100 == 0: d.text((2, y * s + 2), str(y), fill=(255, 255, 0))
    im.save(out)
gridimg(BOARD / "S4-02a.png", WB / "chk/g42a.png")
gridimg(WB / "out42/i1.png", WB / "chk/g42i1.png")
gridimg(WB / "out42/i2.png", WB / "chk/g42i2.png")
gridimg(BOARD / "S4-02b.png", WB / "chk/g42b.png")
