"""S1-01f: the local model will not draw the pot's left handle (7 tries). Paste S1-01e's handle (same pot, same camera)
onto S1-01f's left rim. The handle is traced by hand (a colour cut also took the blurred background); flying almonds and
kheer drops of S1-01f stay in front. Usage: paste_handle.py <S1-01e.png> <S1-01f.png> <out.png> dx dy"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
e_p, f_p, out, dx, dy = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
e = Image.open(e_p).convert("RGB"); f = Image.open(f_p).convert("RGB")
W, H = e.size
# S1-01e full-frame coordinates: the loop (outer outline, stops short of the pot rim) and its open centre; the bracket
LOOP = [(1012, 546), (920, 546), (870, 555), (847, 575), (842, 597), (852, 620), (875, 635), (920, 645), (995, 657),
        (1027, 667), (1032, 685), (1045, 710), (1065, 718), (1077, 700), (1073, 660), (1060, 640), (1040, 636), (1018, 625), (1012, 590)]
HOLE = [(902, 602), (900, 590), (925, 582), (1012, 580), (1015, 621), (970, 617), (920, 612)]
mk = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(mk)
d.polygon(LOOP, fill=255)
d.polygon(HOLE, fill=0)
mk = mk.filter(ImageFilter.GaussianBlur(1.2))
sh = Image.new("L", (W, H), 0); sh.paste(mk, (dx, dy))
se = Image.new("RGB", (W, H)); se.paste(e, (dx, dy))
fh = np.asarray(f.convert("HSV")).astype(float) / 255
drops = ((fh[..., 0] > 0.04) & (fh[..., 0] < 0.13) & (fh[..., 1] > 0.45) & (fh[..., 2] > 0.55)) | ((fh[..., 1] > 0.12) & (fh[..., 1] < 0.35) & (fh[..., 2] > 0.85))
drops = ndimage.binary_dilation(drops, iterations=2)  # flying almonds and kheer drops stay in front of the handle
drops[:, 1040 + dx - 30:] = False  # not on the bracket: its warm metal highlights look like drops
sh = Image.fromarray((np.asarray(sh).astype(float) * ~drops).astype(np.uint8))
Image.composite(se, f, sh).save(out)
print(out)
