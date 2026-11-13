"""Face patches for S1-38 / S1-40 (FACE method: locked head, features only).
Three FIXED feathered masks in the face crop (770,100,640 of the 1672 base): UPPER (brows + eyes), LOWER (cheeks, folds,
mouth, chin; the nose stays the base drawing), EYES (lids only, for the blink). Each registered cell (reg/<state>.png,
whole-cell similarity fit by register.py) is nudged per mask by a whole-patch shift so the skin ring round the mask
matches the base, colour-offset on that ring, and cut with the mask. Nothing is warped.
Writes patches/<state>-<zone>.png (RGBA, mask bbox, 2x base px) + patches/manifest.json + chk/state-<state>.png."""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
X0, Y0, S = 770, 100, 640; N = S*2
base_full = Image.open('FF-base-x2.png').convert('RGB').resize((3344, 1882), Image.LANCZOS)
base = np.asarray(base_full.crop((X0*2, Y0*2, X0*2+N, Y0*2+N)), np.float32)
def lum(a): return a[..., 0]*.3 + a[..., 1]*.59 + a[..., 2]*.11
def hp(a): l = lum(a); return l - ndi.gaussian_filter(l, 6)
def poly(pts, feather=7):
    im = Image.new('L', (N, N), 0); ImageDraw.Draw(im).polygon([(x*2, y*2) for x, y in pts], fill=255)
    m = ndi.gaussian_filter(np.asarray(im, np.float32)/255, feather*2)
    return np.clip((m-0.25)/0.5, 0, 1) if False else m
def ell(cx, cy, rx, ry, feather=6):
    yy, xx = np.mgrid[0:N, 0:N]; d = ((xx-cx*2)/(rx*2))**2 + ((yy-cy*2)/(ry*2))**2
    return ndi.gaussian_filter((d < 1).astype(np.float32), feather*2)
MASKS = {
 'UPPER': poly([(114,166),(150,140),(258,130),(274,152),(300,152),(314,130),(440,130),(492,160),(500,250),(494,334),(300,334),(114,334),(110,250)]),
 'LOWER': poly([(108,338),(250,338),(258,398),(392,398),(402,338),(498,338),(494,440),(458,528),(392,574),(300,580),(214,552),(150,482),(112,402)]),
 'EYES': poly([(114,236),(170,208),(250,182),(300,192),(345,176),(430,178),(492,198),(500,260),(494,334),(114,334),(110,270)], 5),
}
# which masks each state provides
STATES = {'blinkhalf': ['EYES'], 'blinkshut': ['EYES'], 'stiff_ib': ['UPPER', 'LOWER'], 'stiff': ['UPPER', 'LOWER'],
          'sink_ib': ['LOWER'], 'level': ['LOWER'], 'drop_ib': ['UPPER', 'LOWER'], 'dropped': ['UPPER', 'LOWER'],
          'low_ib': ['UPPER'], 'low': ['UPPER'], 'pressed': ['LOWER'], 'press_ib': ['LOWER'], 'press_end': ['LOWER'], 'pressed_shut': ['EYES']}
os.makedirs('patches', exist_ok=True); os.makedirs('chk', exist_ok=True)
WT = 1 - np.clip(np.maximum.reduce([ell(180,250,100,62,3), ell(412,234,96,60,3), ell(300,180,215,36,3), ell(330,458,125,42,3)])*1.5, 0, 1)
Bh = hp(base); man = {'crop': [X0*2, Y0*2, N], 'patches': {}}
for st, zones in STATES.items():
    cell = np.asarray(Image.open('reg/%s.png' % st).convert('RGB'), np.float32); Ch = hp(cell)
    comp = base.copy()
    for z in zones:
        m = MASKS[z]
        ring = (m < 0.03) & (ndi.maximum_filter(m, 61) > 0.5)
        best = None
        R=int(os.environ.get('NUDGE','0'))
        for dx in range(-R, R+1):
            for dy in range(-R, R+1):
                e = np.abs(np.roll(np.roll(Ch, dy, 0), dx, 1)[ring] - Bh[ring]).mean()
                if best is None or e < best[0]: best = (e, dx, dy)
        e, dx, dy = best
        c = np.roll(np.roll(cell, dy, 0), dx, 1)
        # tone: low-frequency match to the base, measured away from the parts that are redrawn (eyes, brows, mouth)
        off = (base[ring] - c[ring]).mean(0)
        D = np.clip(base - c, -18, 18)          # tone drift is small; anything bigger is a drawn change, not tone
        lf = ndi.gaussian_filter(D*WT[..., None], (40, 40, 0)) / np.maximum(ndi.gaussian_filter(WT, 40)[..., None], 0.25)
        c = np.clip(c + lf, 0, 255)
        ys, xs = np.where(m > 0.004); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
        rgba = np.dstack([c[y0:y1, x0:x1], m[y0:y1, x0:x1]*255]).astype(np.uint8)
        Image.fromarray(rgba, 'RGBA').save('patches/%s-%s.png' % (st, z))
        man['patches']['%s-%s' % (st, z)] = {'x': int(X0*2+x0), 'y': int(Y0*2+y0), 'w': int(x1-x0), 'h': int(y1-y0), 'shift': [dx, dy], 'ring_err': round(float(e), 2), 'col': [round(float(v), 1) for v in off]}
        comp = c*m[..., None] + comp*(1-m[..., None])
        print('%-13s %-5s shift %3d,%3d ring-err %.2f colour %s' % (st, z, dx, dy, e, np.round(off, 1)))
    Image.fromarray(comp.astype(np.uint8)).save('chk/state-%s.png' % st)
Image.fromarray(base.astype(np.uint8)).save('chk/state-base.png')
json.dump(man, open('patches/manifest.json', 'w'), indent=1)
v = base.copy()
for k, col in (('UPPER', (0, 255, 0)), ('LOWER', (0, 120, 255)), ('EYES', (255, 0, 255))):
    m = MASKS[k][..., None]*0.35; v = v*(1-m) + np.array(col, np.float32)*m
Image.fromarray(v.astype(np.uint8)).resize((960, 960)).save('chk/masks.png')

for st in list(STATES)+['base']:
    Image.open('chk/state-%s.png'%st).crop((120,230,1080,1230)).save('chk/full-%s.png'%st)
