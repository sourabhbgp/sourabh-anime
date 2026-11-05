# Cut each sheet into panels by finding white gutters, rows first, then columns inside each row.
# Pillow only (the system python here has no numpy).
from PIL import Image, ImageChops
import glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def runs(mask, minlen):
    out = []; s = None
    for i, v in enumerate(list(mask) + [False]):
        if v and s is None: s = i
        if not v and s is not None:
            if i - s >= minlen: out.append((s, i))
            s = None
    return out
def fractions(white, axis):
    # share of white pixels per row (axis=1) or per column (axis=0)
    w, h = white.size; px = white.load()
    if axis == 1:
        return [sum(px[x, y] > 0 for x in range(w)) / w for y in range(h)]
    return [sum(px[x, y] > 0 for y in range(h)) / h for x in range(w)]
for b in "ABC":
    n = 0
    for sheet in sorted(glob.glob(f"{b}-*.png")):
        im = Image.open(sheet).convert("RGB")
        r, g, bl = im.split()
        white = ImageChops.darker(ImageChops.darker(r, g), bl).point(lambda v: 255 if v > 235 else 0)
        rows = runs([f < 0.93 for f in fractions(white, 1)], 40)
        for (y0, y1) in rows:
            cols = runs([f < 0.93 for f in fractions(white.crop((0, y0, im.width, y1)), 0)], 40)
            for (x0, x1) in cols:
                n += 1
                c = im.crop((x0, y0, x1, y1)); c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS)
                c.save(f"cells/{b}-{n:02d}.png")
            print(sheet, (y0, y1), [x1 - x0 for x0, x1 in cols])
    print(b, "panels", n)
