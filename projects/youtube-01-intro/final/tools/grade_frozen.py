"""Grade a local film frame into the frozen look using ChatGPT's grey edit only as a MAP: the coloured pixels in
ChatGPT's version mark the hero. Our own pixels: hero kept in colour, everything else greyscale, cooler, darker,
plus a soft cool rim glow along the hero's outline. Usage: grade_frozen.py <our.png> <chatgpt_grey.png> <out.png>"""
import sys
import numpy as np
from PIL import Image, ImageFilter

ours_p, map_p, out_p = sys.argv[1:4]
BOX = [int(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 else None  # x0,y0,x1,y1: force-keep this area in colour (the hero alone stands there)
ours = Image.open(ours_p).convert("RGB")
W, H = ours.size
gm = Image.open(map_p).convert("RGB").resize((W, H), Image.LANCZOS)

# hero mask: saturated pixels in ChatGPT's grey version
hsv = np.asarray(gm.convert("HSV")).astype(float)
m = ((hsv[..., 1] > 55) & (hsv[..., 2] > 25)).astype(np.uint8) * 255
mask = Image.fromarray(m).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
# keep only big blobs (the hero), drop stray coloured specks
arr = np.asarray(mask) > 127
from collections import deque
lab = np.zeros(arr.shape, np.int32); sizes = {}; k = 0
for y in range(0, H, 2):
    for x in range(0, W, 2):
        if arr[y, x] and not lab[y, x]:
            k += 1; q = deque([(y, x)]); lab[y, x] = k; n = 0
            while q:
                cy, cx = q.popleft(); n += 1
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < H and 0 <= nx < W and arr[ny, nx] and not lab[ny, nx]:
                        lab[ny, nx] = k; q.append((ny, nx))
            sizes[k] = n
keep = {max(sizes, key=sizes.get)}  # the hero only: the single biggest coloured shape
hero = np.isin(lab, list(keep))
small = Image.fromarray((hero * 255).astype(np.uint8)).resize((W // 4, H // 4))
small = small.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.MinFilter(13))  # close gaps inside his outline (dark shorts)
hero = np.asarray(small.resize((W, H), Image.BILINEAR)) > 127
if BOX:
    hsv_o = np.asarray(ours.convert("HSV")).astype(float)
    inbox = np.zeros_like(hero); inbox[BOX[1]:BOX[3], BOX[0]:BOX[2]] = True
    body = inbox & (((hsv_o[..., 1] > 60) & (hsv_o[..., 2] > 40)) | (hsv_o[..., 2] < 45) | (hsv_o[..., 2] > 225))  # skin, cloth, black shorts, white flip-flops
    body = np.asarray(Image.fromarray((body * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))) > 127
    hero = hero | body
mask = Image.fromarray((hero * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5))
mk = np.asarray(mask).astype(float)[..., None] / 255

o = np.asarray(ours).astype(float)
g = (o[..., 0] * 0.3 + o[..., 1] * 0.59 + o[..., 2] * 0.11)[..., None]
grey = np.clip(g * [0.86, 0.9, 1.0] * 0.7 + [0, 2, 10], 0, 255)
res = o * mk + grey * (1 - mk)
# cool rim glow just outside the hero outline
edge = np.asarray(mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6))).astype(float) / 255
rim = np.clip(edge - mk[..., 0], 0, 1)[..., None]
# no added glow: the local frame already has its own drawn rim light (an added one drew lines through the shorts)
Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)).save(out_p)
Image.fromarray((hero * 255).astype(np.uint8)).resize((W // 4, H // 4)).save(out_p.replace(".png", "-mask.png"))
print(out_p, "hero blobs", len(keep))
