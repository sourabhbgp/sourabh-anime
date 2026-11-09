"""pick-a again (cx_patch.py's mask missed the old pinching fingers: two hands on frames 813 to 817): the fixed mask now also takes every
skin pixel of the old hand and of the new hand in the hand region. Out: up4/cx-pick-a2.png (+ boxes.json)."""
import json, numpy as np
from PIL import Image, ImageFilter
import e6port as E, cx_patch as C
OUT = C.OUT; boxes = json.load(open(f'{OUT}/boxes.json'))
im = np.asarray(C.big('pick-a').resize((1882, 3344), Image.LANCZOS), np.float32); ref = E.plate_arr('I12-pick')
R = C.ellipse(3344, 1882, 800, 1150, 860, 1250); dx, dy, err = C.register(im, ref, 1 - R); im = np.roll(np.roll(im, dy, 0), dx, 1)
def skin(a): r, g, b = a[..., 0], a[..., 1], a[..., 2]; return ((r - b) > 70) & (r > 150) & (g > 90) & (r > g + 25)
m = ((np.abs(C.gray(im) - C.gray(ref)) > 22) | skin(im) | skin(ref)).astype(np.float32) * (R > .5)
mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(16))
m = np.asarray(mi, np.float32) / 255 * R; ring = (m > .05) & (m < .6)
g = np.array([ref[..., c][ring].mean() / max(im[..., c][ring].mean(), 1) for c in range(3)], np.float32); im = np.clip(im * g, 0, 255)
ys, xs = np.nonzero(m > 0.002); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
Image.fromarray(np.dstack([im[y0:y1, x0:x1], m[y0:y1, x0:x1] * 255]).clip(0, 255).astype(np.uint8)).save(f'{OUT}/cx-pick-a2.png'); boxes['cx-pick-a2'] = [int(x0), int(y0)]
json.dump(boxes, open(f'{OUT}/boxes.json', 'w'), indent=0); Image.fromarray((m * 255).astype(np.uint8)).save(f'{C.CX}/mask-pick2.png'); print(dx, dy, g)
