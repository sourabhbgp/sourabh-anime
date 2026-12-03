"""Fix 1: a bigger open mouth from a shot's own open mouth drawing (head locked: only the mouth zone changes).
big(src_open, base_closed, centre, box, sx, sy, out): the mouth crop of src_open scaled about centre, pasted onto
base_closed with a feathered ellipse that covers the base's own mouth (no ghost line)."""
import numpy as np
from PIL import Image, ImageFilter


def big(src, base, c, half, sx, sy, out, feather=4):
    S = Image.open(src).convert("RGB")
    B = Image.open(base).convert("RGB")
    cx, cy = c
    hw, hh = half
    crop = S.crop((cx - hw, cy - hh, cx + hw, cy + hh))
    nw, nh = int(2 * hw * sx), int(2 * hh * sy)
    sc = crop.resize((nw, nh), Image.LANCZOS)
    m = Image.new("L", (nw, nh), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(m).ellipse((feather * 2, feather * 2, nw - feather * 2, nh - feather * 2), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(feather))
    o = B.copy()
    o.paste(sc, (cx - nw // 2, cy - nh // 2), m)
    o.save(out)
    return out
