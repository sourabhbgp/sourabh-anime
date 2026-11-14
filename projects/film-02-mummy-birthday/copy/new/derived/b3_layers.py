#!/usr/bin/env python3
"""b3 (s4, s6): cut-out front layers from the NEW art: the phone screen region becomes transparent (the lock screen
sits behind it); box layers are empty (no separate box in the new ots/look art). Run from copy/.
Prints the hole bbox in frame px (cover of the 1672x941 art on 1920x1080)."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
K = 1920 / 1672
def hole(src, seeds, thresh, grow=2):
    im = Image.open(src).convert("RGB")
    probe = im.copy()
    for s in seeds:
        ImageDraw.floodfill(probe, s, (255, 0, 255), thresh=thresh)
    m = Image.eval(ImageChops.difference(probe, im).convert("L"), lambda v: 255 if v else 0)
    # ImageChops difference is nonzero only where flood changed the pixel
    if grow:
        m = m.filter(ImageFilter.MaxFilter(2 * grow + 1))
    return im, m
def front(name, seeds, thresh, grow=2):
    im, m = hole(f"new/w/{name}.png", seeds, thresh, grow)
    rgba = im.convert("RGBA")
    a = ImageChops.invert(m)
    rgba.putalpha(a)
    rgba.save(f"new/derived/{name.replace('s4i-ots','s4i-ots-front').replace('s6a-thumb','s6a-thumb-front')}.png")
    bb = m.getbbox()
    print(name, "hole art bbox", bb, "frame", [round(bb[0]*K), round(bb[1]*K), round(bb[2]*K), round(bb[3]*K)], "area px", sum(1 for v in m.getdata() if v) )
if __name__ == "__main__":
    front("s4i-ots", [(606, 667)], 28)
    front("s6a-thumb", [(520, 300), (520, 520)], 40)
    for n in ("s4i-ots-box", "s4i-look-box"):
        Image.new("RGBA", (1672, 941), (0, 0, 0, 0)).save(f"new/derived/{n}.png")
