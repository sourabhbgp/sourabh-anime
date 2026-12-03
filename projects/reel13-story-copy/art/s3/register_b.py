"""Registers each b frame on its a frame: only the changed region (feathered box) comes from the b edit; the rest is the
a frame's own pixels, so a -> b changes nothing outside the box. Usage: register_b.py <a.png> <b_edit.png> <out.png> x0 y0 x1 y1"""
import sys
from PIL import Image, ImageDraw, ImageFilter
a, b, out = sys.argv[1:4]; x0, y0, x1, y1 = map(int, sys.argv[4:8])
A = Image.open(a).convert("RGB"); B = Image.open(b).convert("RGB")
m = Image.new("L", A.size, 0); ImageDraw.Draw(m).rectangle((x0, y0, x1, y1), fill=255)
m = m.filter(ImageFilter.GaussianBlur(14))
Image.composite(B, A, m).save(out)
print("ok", out)
