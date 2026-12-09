# sheet.py out.jpg width cols frame... (frames: ints or a:b ranges, step via a:b:s)
import sys
from PIL import Image, ImageDraw
out, w, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
crop = None
args = sys.argv[4:]
if args and args[0].startswith('crop='):
    crop = tuple(int(x) for x in args[0][5:].split(',')); args = args[1:]
fr = []
for a in args:
    p = a.split(':')
    if len(p) == 1: fr.append(int(p[0]))
    else:
        s = int(p[2]) if len(p) > 2 else 1
        fr += list(range(int(p[0]), int(p[1]), s))
W = 'projects/reel14-darwaza/reviews/r14n/qa-visual-work/f'
ims = []
for n in fr:
    im = Image.open(f'{W}/{n:05d}.jpg')
    if crop: im = im.crop(crop)
    h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    ImageDraw.Draw(im).rectangle((0, 0, 70, 16), fill='black')
    ImageDraw.Draw(im).text((3, 2), f'{n} {n/30:.2f}', fill='yellow')
    ims.append(im)
h = ims[0].height
rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (cols * w, rows * h), 'grey')
for i, im in enumerate(ims):
    S.paste(im, ((i % cols) * w, (i // cols) * h))
S.save(out, quality=88)
print(out, len(ims), S.size)
