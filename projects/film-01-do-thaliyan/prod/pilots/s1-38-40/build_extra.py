"""Throat (swallow) and loose-hair patches. Same rule as the face: whole registered cell, one fixed feathered mask each.
Throat: opaque skin patches over the base (rest = base, no patch). Hair: the free strands at picture right hang over
the background, so each state carries its own alpha (difference from the plate) and the base layer is cut by the same
mask: rest = hair1. Writes patches/throatN.png, patches/hairN.png, CHAR-base-cut.png, updates patches/manifest.json."""
import json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
man = json.load(open('patches/manifest.json'))
base_full = np.asarray(Image.open('FF-base-x2.png').convert('RGB').resize((3344, 1882), Image.LANCZOS), np.float32)
plate = np.asarray(Image.open('BG-FF.png').convert('RGB'), np.float32)
def poly(n, pts, feather):
    im = Image.new('L', (n, n), 0); ImageDraw.Draw(im).polygon([(x*2, y*2) for x, y in pts], fill=255)
    return ndi.gaussian_filter(np.asarray(im, np.float32)/255, feather*2)
def tone(c, b):
    D = np.clip(b - c, -18, 18); return np.clip(c + ndi.gaussian_filter(D, (40, 40, 0)), 0, 255)
def save(name, rgb, a, X, Y):
    ys, xs = np.where(a > 0.004); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
    Image.fromarray(np.dstack([rgb[y0:y1, x0:x1], a[y0:y1, x0:x1]*255]).astype(np.uint8), 'RGBA').save('patches/%s.png' % name)
    man['patches'][name] = {'x': int(X*2+x0), 'y': int(Y*2+y0), 'w': int(x1-x0), 'h': int(y1-y0)}
# ---- throat: crop 850,601,340
X, Y, S = 855, 601, 340; N = S*2
b = base_full[Y*2:Y*2+N, X*2:X*2+N]
TX, TY = 181, 161
yy, xx = np.mgrid[0:N, 0:N]
M = ndi.gaussian_filter(((((xx-TX*2)/(31*2))**2 + ((yy-TY*2)/(31*2))**2) < 1).astype(np.float32), 6)
strip = [b[TY*2-190:TY*2+190, TX*2-170:TX*2+170]]
for i in (1, 2, 3, 4):
    c = tone(np.asarray(Image.open('reg/throat%d.png' % i).convert('RGB'), np.float32), b)
    save('throat%d' % i, c, M, X, Y)
    strip.append((c*M[..., None] + b*(1-M[..., None]))[TY*2-190:TY*2+190, TX*2-170:TX*2+170])
Image.fromarray(np.hstack(strip).astype(np.uint8)).save('chk/throat-strip.png')
# ---- hair: crop 1180,330,380
X, Y, S = 1180, 330, 380; N = S*2
b = base_full[Y*2:Y*2+N, X*2:X*2+N]; p = plate[Y*2:Y*2+N, X*2:X*2+N]
M = poly(N, [(172,58),(292,58),(292,376),(176,376),(168,300),(172,215),(168,120)], 5)
strip = []
for i in (1, 2, 3, 4):
    c = np.asarray(Image.open('reg/hair%d.png' % i).convert('RGB'), np.float32)
    bgsel = (M > 0.5) & (np.abs(c - p).max(2) < 14)           # match the cell's own background to the plate
    c = np.clip(c + (p[bgsel].mean(0) - c[bgsel].mean(0)), 0, 255)
    d = ndi.gaussian_filter(np.abs(c - p).max(2), 1.0)
    a = np.clip((d - 12) / 20, 0, 1)
    save('hair%d' % i, c, a*M, X, Y)
    strip.append(c*(a*M)[..., None] + p*(1-(a*M)[..., None]))
# base character with the free-strand region cut out
ch = np.asarray(Image.open('CHAR-base.png'), np.float32).copy()
ch[Y*2:Y*2+N, X*2:X*2+N, 3] *= (1 - M)
Image.fromarray(ch.astype(np.uint8), 'RGBA').save('CHAR-base-cut.png')
cut = ch[Y*2:Y*2+N, X*2:X*2+N]
outs = []
for s in strip:
    under = s                                                 # hair state over the plate
    al = cut[..., 3:4]/255
    outs.append((cut[..., :3]*al + under*(1-al))[:, 200:700])
Image.fromarray(np.hstack(outs).astype(np.uint8)).resize((1000, 380)).save('chk/hair-strip.png')
Image.fromarray(np.hstack(outs[:2]).astype(np.uint8)).save('chk/hair-full12.png')
json.dump(man, open('patches/manifest.json', 'w'), indent=1)
