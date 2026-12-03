"""grid check: per drawing, the zone crop at `scale` (top) and the same zone seen on a phone (frame 360 px wide), shown x`k` nearest (bottom)"""
import sys; sys.path.insert(0, '.')
from lib import *
from PIL import ImageDraw
def grid(arrs, names, box_, scale, out, cols=4, phone=360):
    ph = phone / W
    tiles = []
    for A, n in zip(arrs, names):
        im = Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8))
        c = im.crop(box_); c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
        p = im.resize((round(W * ph), round(H * ph)), Image.LANCZOS).crop([round(v * ph) for v in box_])
        p = p.resize((c.width, int(p.height * c.width / p.width)), Image.NEAREST)
        t = Image.new("RGB", (c.width, c.height + p.height + 16), "white")
        t.paste(c, (0, 16)); t.paste(p, (0, 16 + c.height)); ImageDraw.Draw(t).text((3, 2), n, fill="black")
        tiles.append(t)
    tw, th = tiles[0].size
    rows = (len(tiles) + cols - 1) // cols
    cv = Image.new("RGB", (cols * (tw + 6), rows * (th + 6)), "grey")
    for i, t in enumerate(tiles):
        cv.paste(t, ((i % cols) * (tw + 6), (i // cols) * (th + 6)))
    cv.save(out)
