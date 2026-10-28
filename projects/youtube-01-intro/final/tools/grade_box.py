"""Frozen-look grade without a ChatGPT map: the hero is marked by one or more boxes (x0,y0,x1,y1) that hold only him.
Inside the boxes his pixels (skin, cloth, black shorts/hair, white flip-flops) stay in colour; everything else goes
grey, cooler and darker (same grade as grade_frozen.py). Usage: grade_box.py <our.png> <out.png> x0,y0,x1,y1 [...]"""
import sys
import numpy as np
from PIL import Image, ImageFilter

ours_p, out_p, *boxes = sys.argv[1:]
ours = Image.open(ours_p).convert("RGB")
W, H = ours.size
hsv = np.asarray(ours.convert("HSV")).astype(float)
inbox = np.zeros((H, W), bool)
for b in boxes:
    x0, y0, x1, y1 = map(int, b.split(","))
    inbox[y0:y1, x0:x1] = True
body = inbox & (((hsv[..., 1] > 60) & (hsv[..., 2] > 40)) | (hsv[..., 2] < 30) | (hsv[..., 2] > 225))  # hair is near black; the grey background is not
m = Image.fromarray((body * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))
small = m.resize((W // 4, H // 4)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))  # close holes in his outline
from scipy import ndimage
lab, n = ndimage.label(np.asarray(small) > 127)
if n:  # the hero = the biggest connected shape in the boxes, holes filled (no box-shaped background patches)
    big = np.argmax(ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))) + 1
    small = Image.fromarray((ndimage.binary_fill_holes(lab == big) * 255).astype(np.uint8))
hero = (np.asarray(small.resize((W, H), Image.BILINEAR)) > 127) & inbox
mask = Image.fromarray((hero * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5))
mk = np.asarray(mask).astype(float)[..., None] / 255
o = np.asarray(ours).astype(float)
g = (o[..., 0] * 0.3 + o[..., 1] * 0.59 + o[..., 2] * 0.11)[..., None]
grey = np.clip(g * [0.86, 0.9, 1.0] * 0.7 + [0, 2, 10], 0, 255)
Image.fromarray(np.clip(o * mk + grey * (1 - mk), 0, 255).astype(np.uint8)).save(out_p)
Image.fromarray((hero * 255).astype(np.uint8)).resize((W // 4, H // 4)).save(out_p.replace(".png", "-mask.png"))
print(out_p)
