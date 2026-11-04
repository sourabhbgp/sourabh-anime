# Side by side full-resolution crops of hand shots: python3 zoom.py <shots dir> <out.png> name:x0,y0,x1,y1 ...
import sys
from PIL import Image

d, out = sys.argv[1:3]
ims = []
for a in sys.argv[3:]:
    n, box = a.split(':')
    ims.append(Image.open(f'{d}/hand2-{n}.png').convert('RGB').crop(tuple(int(v) for v in box.split(','))))
s = Image.new('RGB', (sum(i.width + 6 for i in ims), max(i.height for i in ims)), (255, 255, 255))
x = 0
for i in ims:
    s.paste(i, (x, 0))
    x += i.width + 6
s.save(f'{d}/{out}')
