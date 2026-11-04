#!/usr/bin/env python3
"""Expression review helpers (reel-expression skill).

phone  OUT IMG...        one row of every image at phone size (1/8 of a 1672 px frame = 209 px tall), labelled
grid   OUT IMG X0,Y0,X1,Y1 [ZOOM] [STEP]
                         crop with a labelled pixel grid, to measure crown-to-chin, eye-to-chin, head and shoulder width
pair   OUT A B X0,Y0,X1,Y1 [ZOOM]
                         the same crop of two versions side by side (old vs patched head, neighbour cuts)
"""
import sys
from PIL import Image, ImageDraw

def phone(out, files, h=209):
    ims = []
    for f in files:
        im = Image.open(f).convert('RGB')
        ims.append((f, im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)))
    W = sum(i.width for _, i in ims) + 8 * len(ims)
    S = Image.new('RGB', (W, h + 16), 'white'); d = ImageDraw.Draw(S); x = 0
    for f, i in ims:
        S.paste(i, (x, 16)); d.text((x + 2, 2), f.split('/')[-1][:18], fill='black'); x += i.width + 8
    S.save(out)

def grid_img(path, box, k=2.0, st=10):
    im = Image.open(path).convert('RGB').crop(box)
    im = im.resize((int(im.width * k), int(im.height * k))); d = ImageDraw.Draw(im)
    for x in range(box[0] - box[0] % st, box[2], st):
        X = (x - box[0]) * k; major = x % (st * 5) == 0
        d.line([(X, 0), (X, im.height)], fill=(255, 0, 0) if major else (255, 190, 190))
        if major: d.text((X + 2, 2), str(x), fill=(255, 0, 0))
    for y in range(box[1] - box[1] % st, box[3], st):
        Y = (y - box[1]) * k; major = y % (st * 5) == 0
        d.line([(0, Y), (im.width, Y)], fill=(0, 0, 255) if major else (190, 190, 255))
        if major: d.text((2, Y + 2), str(y), fill=(0, 0, 255))
    return im

def box_of(s): return tuple(int(v) for v in s.split(','))

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'phone':
        phone(sys.argv[2], sys.argv[3:])
    elif cmd == 'grid':
        a = sys.argv
        grid_img(a[3], box_of(a[4]), float(a[5]) if len(a) > 5 else 2.0, int(a[6]) if len(a) > 6 else 10).save(a[2])
    elif cmd == 'pair':
        a = sys.argv; k = float(a[6]) if len(a) > 6 else 2.0
        A = grid_img(a[3], box_of(a[5]), k); B = grid_img(a[4], box_of(a[5]), k)
        S = Image.new('RGB', (A.width * 2 + 10, A.height), 'white'); S.paste(A, (0, 0)); S.paste(B, (A.width + 10, 0)); S.save(a[2])
    else:
        print(__doc__)
