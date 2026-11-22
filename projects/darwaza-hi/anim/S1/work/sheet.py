"""sheet.py OUT SCALE n1 n2 ... [--box x0,y0,x1,y1 (output px)]: render reel frames with build_step2, one row."""
import sys, time
sys.path.insert(0, '.')
import build_step2 as B
from PIL import Image
args = sys.argv[1:]
box = None
if '--box' in args:
    i = args.index('--box'); box = tuple(int(v) for v in args[i + 1].split(',')); del args[i:i + 2]
out, sc = args[0], float(args[1])
ims = []
t = time.time()
for n in [int(v) for v in args[2:]]:
    im = Image.fromarray(B.SS.frame(n))
    if box: im = im.crop(box)
    ims.append(im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS))
W = sum(i.width for i in ims) + 4 * len(ims); H = ims[0].height
c = Image.new('RGB', (W, H), 'white'); x = 0
for i in ims: c.paste(i, (x, 0)); x += i.width + 4
c.save(out)
print('per frame', round((time.time() - t) / len(ims), 2), 's')
