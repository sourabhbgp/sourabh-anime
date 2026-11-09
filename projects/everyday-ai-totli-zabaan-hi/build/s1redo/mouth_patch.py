"""Paste only the mouth of each mouth edit into its base key (feathered), so nothing else moves.
Writes board/chatgpt/s1-polish/K-<base>__<mouth>.png and mouths/check.jpg"""
import os, glob, numpy as np
from PIL import Image, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../board/chatgpt/s1-polish')
# mouth boxes (x0,y0,x1,y1 on the 941x1672 key), found from the diff and checked by eye
BOX = {"09Wnb-friend": (490, 400, 640, 550), "03t1": (495, 435, 630, 565), "05b": (190, 735, 335, 865)}
def find_box(base, ed):
    d = np.abs(base.astype(float) - ed.astype(float)).mean(2)
    m = d > 28
    # densest 140x140 window
    ii = m.astype(float).cumsum(0).cumsum(1)
    best, bx = -1, None
    H, W = m.shape; s = 120
    for y in range(0, H - s, 8):
        for x in range(0, W - s, 8):
            v = ii[y+s, x+s] - ii[y, x+s] - ii[y+s, x] + ii[y, x]
            if v > best: best, bx = v, (x, y)
    x, y = bx; return (x - 10, y - 10, x + s + 10, y + s + 10)
tiles = []
for f in sorted(glob.glob(f'{D}/mouths/*.png')):
    name = os.path.basename(f)[:-4]; base, mouth = name.rsplit('-', 1)
    B = Image.open(f'{D}/K-{base}.png').convert('RGB'); E = Image.open(f).convert('RGB').resize(B.size)
    b, e = np.asarray(B), np.asarray(E)
    if base not in BOX: BOX[base] = find_box(b, e)
    x0, y0, x1, y1 = BOX[base]
    mask = Image.new('L', B.size, 0); mk = Image.new('L', (x1 - x0, y1 - y0), 255)
    mask.paste(mk, (x0, y0)); mask = mask.filter(ImageFilter.GaussianBlur(9))
    out = Image.composite(E, B, mask); out.save(f'{D}/K-{base}__{mouth}.png')
    tiles.append(out.crop((x0 - 60, y0 - 90, x1 + 60, y1 + 30)).resize((260, 240)))
    print(base, mouth, BOX[base])
W = Image.new('RGB', (260 * 4, 240 * ((len(tiles) + 3) // 4)))
for i, t in enumerate(tiles): W.paste(t, ((i % 4) * 260, (i // 4) * 240))
W.save(f'{D}/mouths/check.jpg')
