"""Registers Scene 5's edits on their base frames: only the changed region comes from the edit, every other pixel is the
base frame's. S5-01b uses a matte of her two arms (skin + bangles, closed and dilated) so the stove and clock stay the
base's pixels; the others use feathered boxes. Needs numpy + PIL (.venv-parler)."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fr = lambda n: os.path.join(D, "board/frames", n + ".png")
ed = lambda n: os.path.join(D, "art/s5/edits", n + ".png")

def comp(base, edit, mask, out, blur):
    A = Image.open(base).convert("RGB"); B = Image.open(edit).convert("RGB")
    m = mask.filter(ImageFilter.GaussianBlur(blur))
    Image.composite(B, A, m).save(out); m.save(out.replace(".png", "-mask.png").replace("board/frames", "art/s5/edits"))
    print("ok", out)

def boxes(size, rects):
    m = Image.new("L", size, 0); d = ImageDraw.Draw(m)
    for r in rects: d.rectangle(r, fill=255)
    return m

# S5-01b: arms matte = where the edit differs strongly from the base (thin redraw lines opened away, holes closed),
# plus the whole knob (she turned it, so the edit's knob is taken whole)
from PIL import ImageChops
A1 = Image.open(fr("S5-01a")).convert("RGB"); B1 = Image.open(ed("S5-01b-edit")).convert("RGB")
d = np.asarray(ImageChops.difference(A1, B1).convert("L"))
mm = ((d > 28) * 255).astype("uint8"); mm[:700] = 0; mm[1330:] = 0
m = Image.fromarray(mm).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(61)).filter(ImageFilter.MinFilter(31))
m = m.filter(ImageFilter.MaxFilter(35))
dm = ImageDraw.Draw(m); dm.ellipse((725, 945, 880, 1180), fill=255)
dm.rectangle((140, 910, 265, 1005), fill=255); dm.rectangle((110, 1185, 310, 1265), fill=255)  # two skin remnants
comp(fr("S5-01a"), ed("S5-01b-edit"), m, fr("S5-01b"), 5)

A = Image.open(fr("S5-03a")); W, H = A.size
src = fr("S5-03a").replace(".png", "-base.png")
comp(fr("S5-03a"), ed("S5-03b-edit"), boxes(A.size, [(0, 560, W, 1110), (330, 1110, W, 1185)]), fr("S5-03b"), 12)
comp(fr("S5-03a"), ed("S5-03c-edit"), boxes(A.size, [(300, 640, 880, 1175)]), fr("S5-03c"), 12)
# S5-02a: the clock taken off the shelf (base kept as edits/S5-02a-withclock.png)
keep = ed("S5-02a-withclock")
if not os.path.exists(keep): Image.open(fr("S5-02a")).save(keep)
comp(keep, ed("S5-02a-noclock"), boxes(A.size, [(690, 220, 870, 405)]), fr("S5-02a"), 8)
