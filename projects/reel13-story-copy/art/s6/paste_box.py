"""Pastes an in-place edit back onto its base only inside feathered boxes; every other pixel stays the base's.
Usage: paste_box.py base edit out "x0,y0,x1,y1" ["x0,y0,x1,y1" ...] [--feather N]"""
import sys
from PIL import Image, ImageDraw, ImageFilter
args = sys.argv[1:]; fe = 6
if "--feather" in args:
    i = args.index("--feather"); fe = int(args[i + 1]); del args[i:i + 2]
base, edit, out, boxes = args[0], args[1], args[2], args[3:]
A = Image.open(base).convert("RGB"); B = Image.open(edit).convert("RGB").resize(A.size, Image.LANCZOS)
m = Image.new("L", A.size, 0); d = ImageDraw.Draw(m)
for b in boxes:
    x0, y0, x1, y1 = map(int, b.split(",")); d.rectangle((x0 + fe, y0 + fe, x1 - fe, y1 - fe), fill=255)
Image.composite(B, A, m.filter(ImageFilter.GaussianBlur(fe))).save(out)
print("ok", out)
