"""door_open.py: place-passage-1 with the leaf folded back out of sight (as in the room view): right jamb = the left jamb mirrored,
the opening filled on from its own free strip (wall, skirting, floor, lamp glow fading), one tile line carried on -> place-passage-2.png"""
import numpy as np
from PIL import Image, ImageDraw
a = np.array(Image.open('place-passage-1.png').convert('RGB')).astype(float); src = a.copy(); rng = np.random.default_rng(5)
X0, X1, Y0, Y1, S = 463, 797, 316, 1178, 1113                 # opening, floor line
e = np.median(src[:, 572:586], axis=1)                         # colour at the edge of the free strip, per row
dark = np.array([30., 32, 49]); x = np.arange(586, X1); k = np.exp(-(x-586)/75.)[None, :, None]
yy = np.arange(Y0, S); d = np.repeat(dark[None], len(yy), 0)
sk = yy >= 1085; d[sk] = e[yy[sk]]*np.array([.62, .64, .72]) # skirting keeps its own lines, only darker
top = np.minimum(e[yy], 999); d[~sk & (yy < 760)] = top[~sk & (yy < 760)]
m = ~sk & (yy >= 760); t = np.clip((yy[m]-760)/200., 0, 1)[:, None]; d[m] = e[760]*(1-t)+(dark*1.25)*t
a[Y0:S, 586:X1] = d[:, None]*(1-k)+e[yy][:, None]*k
row = np.array([np.median(src[1181:1184, max(i-6, 0):i+7], axis=(0, 1)) for i in x])   # the tiles just in front
for y in range(S, Y1):
    t = (y-S)/(Y1-S); a[y, 586:X1] = (e[y]*(k[0]*.35+.65))*(1-t)+(row*(e[y].sum()/max(e[1170].sum(), 1)))*t
a[Y0:Y1, 586:X1] += rng.normal(0, .8, (Y1-Y0, X1-586, 1))
a[S-1:S+1, 586:X1] = np.minimum(a[S-1:S+1, 586:X1], e[S-1:S+1][:, None]*.85)
im = Image.new('L', (941*4, 80*4), 0); ImageDraw.Draw(im).line([((715)*4, 4*4), ((764)*4, (1178-1109)*4)], fill=150, width=5)
l = np.array(im.resize((941, 80), 1)).astype(float)[..., None]/255; l[:, :600] = 0
a[1109:1189] = np.where(np.arange(1109, 1189)[:, None, None] < Y1, a[1109:1189]*(1-l*.32), a[1109:1189])
a[303:317, 600:796] = np.median(src[303:317, 560:640], axis=1)[:, None]                 # under side of the lintel
A = 1258                                                   # mirror axis: left jamb -> right jamb
def jamb(y0, y1, x0, x1): a[y0:y1, A-x1+1:A-x0+1] = src[y0:y1, x0:x1][:, ::-1]
jamb(303, 1181, 431, X0)
k = np.linspace(0, 1, 50)[:, None, None]; h = slice(800, 829); a[285:335, h] = src[285:335, h]*(1-k)+a[285:335, h]*k   # outer face eased in, no jog
t = np.linspace(0, 1, 6)[:, None, None]; a[1178:1184, 772:795] = a[1177:1178, 772:795]*(1-t)+src[1185:1186, 772:795]*t
Image.fromarray(a.clip(0, 255).round().astype('uint8')).save('place-passage-2.png')
