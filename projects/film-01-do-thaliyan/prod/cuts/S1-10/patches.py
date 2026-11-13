"""FACE-N feature patches for S1-10 / S1-13 (FACE method of the S1-38-40 pilot: locked head, features only).
Three FIXED feathered masks in the face crop (870,120,600 of the 1672 base): UPPER (brows + eyes), EYES (under the
brows: eye-only moves and blinks), LOWER (mouth, chin, the folds beside the mouth; the nose stays the base drawing).
Each registered cell (reg/<state>.png, whole-cell scale + shift) gets one more WHOLE-patch shift per mask, fitted on the
stable landmarks next to that mask (bindi and forehead lines, nose, cheek spots, jaw line), is tone matched
low-frequency to the base, and is cut with the mask. Nothing is warped.
Writes patches/<state>-<zone>.png (RGBA, 2x base px), patches/manifest.json, chk/state-<state>.png."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
X0, Y0, S = json.load(open('crop.json'))['crop']; N = S * 2
base = np.asarray(Image.open('FN-base-x2.png').convert('RGB').resize((3344, 1882), Image.LANCZOS).crop((X0*2, Y0*2, X0*2+N, Y0*2+N)), np.float32)
def hp(a): l = T.lum(a); return l - ndi.gaussian_filter(l, 6)
def poly(pts, feather=7):
    im = Image.new('L', (N, N), 0); ImageDraw.Draw(im).polygon([(x*2, y*2) for x, y in pts], fill=255)
    return ndi.gaussian_filter(np.asarray(im, np.float32)/255, feather*2)
def boxes(bs):
    m = np.zeros((N, N), bool)
    for a, b, c, d in bs: m[b*2:d*2, a*2:c*2] = True
    return m
MASKS = {
 'UPPER': poly([(60,144),(108,120),(152,112),(210,104),(300,100),(396,112),(404,180),(398,262),(330,276),(262,276),(240,262),(205,262),(182,286),(92,286),(66,262),(60,200)]),
 'EYES':  poly([(70,208),(110,196),(160,196),(205,214),(245,196),(300,188),(392,190),(398,262),(330,276),(262,276),(240,262),(205,262),(182,286),(92,286),(66,262)], 5),
 'LOWER': poly([(122,372),(165,384),(232,376),(296,380),(318,342),(372,350),(392,410),(372,478),(310,512),(232,516),(170,492),(128,440)]),
}
# the bindi is never part of a patch: it stays the base drawing (a patch that carried it doubled it)
_yy, _xx = np.mgrid[0:N, 0:N]; BINDI = ndi.gaussian_filter((((_xx - 183*2)**2 + (_yy - 134*2)**2) < (27*2)**2).astype(np.float32), 8)
for _k in MASKS: MASKS[_k] = MASKS[_k] * (1 - BINDI)
LAND = {'UPPER': boxes([(160,112,206,156), (180,292,275,362), (322,290,410,372)]),
        'EYES':  boxes([(160,112,206,156), (180,292,275,362), (322,290,410,372)]),
        'LOWER': boxes([(165,270,285,362), (330,300,420,372), (250,525,430,575), (400,380,470,470)])}
STATES = {'snap_ib': ['EYES'], 'snap_ib2': ['EYES'], 'snap': ['EYES'], 'hope_ib0': ['UPPER'], 'hope_ib': ['UPPER', 'LOWER'], 'hope': ['UPPER', 'LOWER'],
          'listen': ['UPPER', 'LOWER'], 'close_ib': ['LOWER'], 'closed': ['UPPER', 'LOWER'], 'lid_half': ['UPPER'], 'down': ['UPPER', 'LOWER'],
          'heavy_ib': ['UPPER', 'LOWER'], 'heavy_ib2': ['UPPER', 'LOWER'], 'heavy': ['UPPER', 'LOWER'], 'blink_half': ['EYES'], 'blink_shut': ['EYES'],
          'listen2': ['UPPER'], 'lidhalf2': ['UPPER']}      # fix round 1: drawn from the hope eyes (eyes2.py)
os.makedirs('patches', exist_ok=True)
# tone weights: away from the redrawn features
feat = np.maximum.reduce([poly([(80,205),(190,205),(190,280),(80,280)], 3), poly([(250,195),(395,195),(395,270),(250,270)], 3),
                          poly([(60,140),(400,120),(400,190),(60,200)], 3), poly([(165,385),(330,385),(330,470),(165,470)], 3)])
WT = 1 - np.clip(feat * 1.5, 0, 1)
Bh = hp(base); man = {'crop': [X0*2, Y0*2, N], 'patches': {}}
R = 8
for st, zones in STATES.items():
    cell = np.asarray(Image.open('reg/%s.png' % st).convert('RGB'), np.float32); Ch = hp(cell)
    comp = base.copy()
    for z in zones:
        m = MASKS[z]; L = LAND[z]; best = None
        Bs = Bh[::2, ::2]; Cs = Ch[::2, ::2]; Ls = L[::2, ::2]
        for dx in range(-R, R + 1):
            for dy in range(-R, R + 1):
                e = np.abs(np.roll(np.roll(Cs, dy, 0), dx, 1)[Ls] - Bs[Ls]).mean()
                if best is None or e < best[0]: best = (e, dx * 2, dy * 2)
        e, dx, dy = best
        c = np.roll(np.roll(cell, dy, 0), dx, 1)
        if z != 'LOWER':                         # the cell's OWN bindi never rides in a patch (it showed as a ghost beside the base bindi): paint it to skin
            import cv2
            bx = np.zeros((N, N), bool); bx[60*2:200*2, 110*2:260*2] = True
            bm = bx & (c[..., 0] > 40) & (c[..., 0] < 150) & (c[..., 1] < 0.45 * c[..., 0]) & (c[..., 2] < 0.45 * c[..., 0])
            bm = ndi.binary_opening(bm, iterations=2)
            if bm.sum() > 200:
                bm = ndi.binary_dilation(bm, iterations=9)
                c = cv2.inpaint(np.clip(c, 0, 255).astype(np.uint8), bm.astype(np.uint8), 7, cv2.INPAINT_TELEA).astype(np.float32)
        D = np.clip(base - c, -22, 22)
        lf = ndi.gaussian_filter(D * WT[..., None], (40, 40, 0)) / np.maximum(ndi.gaussian_filter(WT, 40)[..., None], 0.25)
        c = np.clip(c + lf, 0, 255)
        ys, xs = np.where(m > 0.004); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
        Image.fromarray(np.dstack([c[y0:y1, x0:x1], m[y0:y1, x0:x1]*255]).astype(np.uint8), 'RGBA').save('patches/%s-%s.png' % (st, z))
        man['patches']['%s-%s' % (st, z)] = {'x': int(X0*2+x0), 'y': int(Y0*2+y0), 'w': int(x1-x0), 'h': int(y1-y0), 'shift': [dx, dy]}
        comp = c*m[..., None] + comp*(1-m[..., None])
        print('%-11s %-5s shift %3d,%3d land-err %.2f' % (st, z, dx, dy, e))
    Image.fromarray(comp.astype(np.uint8)).save('chk/state-%s.png' % st)
Image.fromarray(base.astype(np.uint8)).save('chk/state-base.png')
json.dump(man, open('patches/manifest.json', 'w'), indent=1)
v = base.copy()
for k, col in (('UPPER', (0, 255, 0)), ('LOWER', (0, 120, 255)), ('EYES', (255, 0, 255))):
    m = MASKS[k][..., None]*0.35; v = v*(1-m) + np.array(col, np.float32)*m
for k, col in (('UPPER', (255, 255, 0)), ('LOWER', (255, 255, 255))):
    e = LAND[k] & ~ndi.binary_erosion(LAND[k], iterations=3); v[e] = col
Image.fromarray(v.astype(np.uint8)).resize((900, 900)).save('chk/masks.png')
names = ['base'] + list(STATES)
Wm = Image.new('RGB', (6*400, 3*400))
for i, n in enumerate(names):
    im = Image.open('chk/state-%s.png' % n).crop((60, 180, 900, 1020)).resize((400, 400), Image.LANCZOS); ImageDraw.Draw(im).text((6, 4), n, fill=(255, 255, 0)); Wm.paste(im, ((i % 6)*400, (i//6)*400))
Wm.save('chk/states-all.jpg', quality=90)
