import sys
from PIL import Image, ImageDraw
name, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
box = tuple(map(int, sys.argv[4].split(','))) if len(sys.argv) > 4 else (700, 200, 1600, 860)
k = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 4
fs = list(range(a, b+1)); w, h = int((box[2]-box[0])*k), int((box[3]-box[1])*k)
W = Image.new('RGB', (cols*w, ((len(fs)+cols-1)//cols)*h))
for i, f in enumerate(fs):
    im = Image.open('fr/%04d.png' % (f+1)).crop(box).resize((w, h), Image.LANCZOS)   # file 0001 = frame 0
    ImageDraw.Draw(im).text((6, 4), 'f%d' % f, fill=(255, 255, 0))
    W.paste(im, ((i % cols)*w, (i//cols)*h))
W.save('chk/strip-%s.png' % name)
