# mouth.py out.jpg x0,y0,x1,y1 tilew cols a:b
import sys, json
from PIL import Image, ImageDraw
out, box, tw, cols, rng = sys.argv[1], tuple(int(v) for v in sys.argv[2].split(',')), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
a, b = (int(v) for v in rng.split(':'))
db = json.load(open('projects/reel14-darwaza/reviews/r14n/qa-visual-work/voice_db.json'))
ims = []
for n in range(a, b):
    im = Image.open(f'projects/reel14-darwaza/reviews/r14n/qa-visual-work/f/{n:05d}.jpg').crop(box)
    im = im.resize((tw, round(im.height * tw / im.width)), Image.LANCZOS)
    d = ImageDraw.Draw(im); v = db[n]
    col = 'red' if v < -40 else ('orange' if v < -25 else 'lime')
    d.rectangle((0, 0, tw, 13), fill='black'); d.text((2, 1), f'{n} {v:.0f}', fill=col)
    ims.append(im)
h = ims[0].height; rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (cols * tw, rows * h), 'grey')
for i, im in enumerate(ims): S.paste(im, ((i % cols) * tw, (i // cols) * h))
S.save(out, quality=88); print(out, S.size)
