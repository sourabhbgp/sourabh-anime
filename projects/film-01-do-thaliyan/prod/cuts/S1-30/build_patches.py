"""FACE-LOW patches (S1-30, S1-33), FACE method of the S1-38/40 pilot: locked head, features only.
Three FIXED feathered masks in the face crop (800,200,540 of the 1672 base; 2x here): UPPER (brows + eyes), LOWER
(cheeks, folds, mouth, chin; the nose stays the base), EYES (under the brows, blinks only). Each registered cell
(reg/<state>.png, register2.py: uniform scale + shift) is tone matched low-frequency to the base and cut with the mask.
Writes assets/p-<state>-<zone>.png (RGBA, mask bbox, plate px) + patches.json + chk/<state>.png."""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
X0, Y0, S = 800, 200, 540; N = S * 2
base = np.asarray(Image.open('LOW-base-reg.png').convert('RGB').crop((X0*2, Y0*2, X0*2+N, Y0*2+N)), np.float32)
def poly(pts, feather=7):
    im = Image.new('L', (N, N), 0); ImageDraw.Draw(im).polygon([(x*2, y*2) for x, y in pts], fill=255)
    return ndi.gaussian_filter(np.asarray(im, np.float32)/255, feather*2)
def ell(cx, cy, rx, ry, feather=3):
    yy, xx = np.mgrid[0:N, 0:N]; d = ((xx-cx*2)/(rx*2))**2 + ((yy-cy*2)/(ry*2))**2
    return ndi.gaussian_filter((d < 1).astype(np.float32), feather*2)
MASKS = {
 'UPPER': poly([(58,150),(88,108),(150,96),(200,106),(222,98),(300,80),(400,90),(452,128),(462,200),(458,262),(300,262),(288,232),(182,232),(170,262),(58,262)]),
 'LOWER': poly([(58,266),(168,266),(172,328),(302,328),(306,266),(462,266),(452,372),(412,442),(330,492),(220,496),(128,442),(76,372)]),
 'EYES':  poly([(60,168),(120,146),(200,154),(258,136),(330,124),(420,134),(460,172),(458,262),(300,262),(288,232),(182,232),(170,262),(60,262)], 5),
}
# Round 1 (check-F4): every eye state goes through EYES (under the brows), so the base's crisp brows stay in all frames
# (the seen and cheeks cells had smoky brows, the smile cells moved a brow). UPPER is no longer used.
# A state is {zone: registered cell}. cheeks2 = in-place edit (lids part-way to the smile), smile2 / sblinkhalf2 =
# irises-only edit (eyes stay DOWN on the plate); smile and smile_ib3 LOWER have the moles painted out (r1_moles.py).
STATES = {'blinkhalf': {'EYES': 'blinkhalf'}, 'blinkshut': {'EYES': 'blinkshut'}, 'dropped': {'EYES': 'dropped'},
          'seen_ib': {'EYES': 'seen_ib', 'LOWER': 'seen_ib'}, 'seen': {'EYES': 'seen', 'LOWER': 'seen'},
          'cheeks_ib': {'EYES': 'cheeks_ib', 'LOWER': 'cheeks_ib'}, 'cheeks2': {'EYES': 'cheeks2', 'LOWER': 'cheeks2'},
          'smile_ib3': {'LOWER': 'smile_ib3'}, 'smile2': {'EYES': 'smile2', 'LOWER': 'smile'},
          'sblinkhalf2': {'EYES': 'sblinkhalf2'}, 'sblinkshut': {'EYES': 'sblinkshut'}}
os.makedirs('assets', exist_ok=True); os.makedirs('chk', exist_ok=True)
WT = 1 - np.clip(np.maximum.reduce([ell(135,195,85,55), ell(330,165,90,55), ell(235,115,185,32), ell(245,372,115,45)])*1.5, 0, 1)
man = {}
for z, m in MASKS.items():
    ys, xs = np.where(m > 0.004); man[z] = [int(xs.min()), int(ys.min()), int(xs.max()+1), int(ys.max()+1)]
def prep(name):
    c = np.asarray(Image.open('reg/%s.png' % name).convert('RGB'), np.float32)
    D = np.clip(base - c, -18, 18)     # tone drift is small; anything bigger is a drawn change
    lf = ndi.gaussian_filter(D*WT[..., None], (40, 40, 0)) / np.maximum(ndi.gaussian_filter(WT, 40)[..., None], 0.25)
    return np.clip(c + lf, 0, 255)
for st, zones in STATES.items():
    comp = base.copy()
    for z, src in zones.items():
        c = prep(src); m = MASKS[z]; x0, y0, x1, y1 = man[z]
        Image.fromarray(np.dstack([c[y0:y1, x0:x1], m[y0:y1, x0:x1]*255]).astype(np.uint8), 'RGBA').save('assets/p-%s-%s.png' % (st, z))
        comp = c*m[..., None] + comp*(1-m[..., None])
    Image.fromarray(comp.astype(np.uint8)).save('chk/%s.png' % st)
    band = np.zeros((N, N), bool)
    for z in zones: band |= (MASKS[z] > 0.1) & (MASKS[z] < 0.9)
    print('%-11s %-12s edge diff vs base %.2f' % (st, '+'.join(zones), np.abs(comp - base).mean(2)[band].mean()))
Image.fromarray(base.astype(np.uint8)).save('chk/base.png')
json.dump({'crop2x': [X0*2, Y0*2, N], 'zones': {z: [X0*2 + b[0], Y0*2 + b[1]] for z, b in man.items()}}, open('patches.json', 'w'), indent=1)
v = base.copy()
for k, col in (('UPPER', (0, 255, 0)), ('LOWER', (0, 120, 255)), ('EYES', (255, 0, 255))):
    mm = MASKS[k][..., None]*0.35; v = v*(1-mm) + np.array(col, np.float32)*mm
Image.fromarray(v.astype(np.uint8)).resize((540, 540)).save('chk/masks.png')
print(json.load(open('patches.json')))
