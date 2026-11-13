"""S1-37 patches, FACE method (S1-38/40 pilot, S1-30): locked head, features only, hard swaps.
Face crop (425, 200, 420 of the 1672 base; 2x = 840 here). Two FIXED feathered masks, cut by the figure matte:
UPPER (forehead lines, brows, eyes: the eyes-up state, ONE drawing from f19) and LOWER (moustache, mouth, chin crease:
closed, slight, aa, o). All five patches come from ONE in-place sheet (sheet2.png), so they sit on each other.
Writes assets/p-<state>-<zone>.png (RGBA, mask bbox, plate px), patches.json, chk/<state>.png."""
from f7 import *
import json
from PIL import ImageDraw
X0, Y0, S = 425, 200, 420; N = S * 2
base = np.asarray(Image.open(D + 'VF-base-reg.png').convert('RGB').crop((X0*2, Y0*2, X0*2+N, Y0*2+N)), np.float32)
fig = np.load(T + 'm.npy')[Y0*2:Y0*2+N, X0*2:X0*2+N]
def poly(pts, sig):
    im = Image.new('L', (N, N), 0); ImageDraw.Draw(im).polygon(pts, fill=255)
    return ndi.gaussian_filter(np.asarray(im, np.float32)/255, sig) * fig
def ell(cx, cy, rx, ry):
    yy, xx = np.mgrid[0:N, 0:N]; return ndi.gaussian_filter(((((xx-cx)/rx)**2 + ((yy-cy)/ry)**2) < 1).astype(np.float32), 6)
MASKS = {
 'UPPER': poly([(238,125),(330,58),(520,46),(700,70),(820,170),(820,425),(640,428),(560,412),(470,448),(300,438),(238,330)], 7),
 'LOWER': poly([(322,612),(400,578),(500,566),(580,566),(690,585),(700,660),(670,745),(610,782),(440,782),(356,745),(318,675)], 6),
}
STATES = {'up': {'UPPER': 'up'}, 'closed': {'LOWER': 'up'}, 'slight': {'LOWER': 'slight'}, 'aa': {'LOWER': 'aa'}, 'o': {'LOWER': 'o'}}
WT = 1 - np.clip(np.maximum.reduce([ell(400,320,110,70), ell(650,330,80,60), ell(500,220,260,50), ell(500,680,150,80)])*1.5, 0, 1)
man = {}
for z, m in MASKS.items():
    ys, xs = np.where(m > 0.004); man[z] = [int(xs.min()), int(ys.min()), int(xs.max()+1), int(ys.max()+1)]
def prep(name):
    c = np.asarray(Image.open(D + 'reg/%s.png' % name).convert('RGB'), np.float32)
    dd = np.clip(base - c, -18, 18)
    lf = ndi.gaussian_filter(dd*WT[..., None], (40, 40, 0)) / np.maximum(ndi.gaussian_filter(WT, 40)[..., None], 0.25)
    return np.clip(c + lf, 0, 255)
for st, zones in STATES.items():
    comp = base.copy()
    for z, src in zones.items():
        c = prep(src); m = MASKS[z]; x0, y0, x1, y1 = man[z]
        Image.fromarray(np.dstack([c[y0:y1, x0:x1], m[y0:y1, x0:x1]*255]).astype(np.uint8), 'RGBA').save(A + 'p-%s-%s.png' % (st, z))
        comp = c*m[..., None] + comp*(1-m[..., None])
    Image.fromarray(comp.astype(np.uint8)).save(D + 'chk/%s.png' % st)
    band = np.zeros((N, N), bool)
    for z in zones: band |= (MASKS[z] > 0.1) & (MASKS[z] < 0.9)
    print('%-7s %-6s edge diff vs base %.2f' % (st, '+'.join(zones), np.abs(comp - base).mean(2)[band].mean()))
json.dump({'crop2x': [X0*2, Y0*2, N], 'zones': {z: [X0*2 + b[0], Y0*2 + b[1]] for z, b in man.items()}}, open(D + 'patches.json', 'w'), indent=1)
v = base.copy()
for k, col in (('UPPER', (0, 255, 0)), ('LOWER', (0, 120, 255))):
    mm = MASKS[k][..., None]*0.4; v = v*(1-mm) + np.array(col, np.float32)*mm
Image.fromarray(v.astype(np.uint8)).resize((560, 560)).save(D + 'chk/masks.png')
# all states of the talking face on one head: up + each mouth, for the eye check
up = np.asarray(Image.open(D + 'chk/up.png'), np.float32); mu = MASKS['UPPER'][..., None]; row = [base]
for st in ('closed', 'slight', 'aa', 'o'):
    f = np.asarray(Image.open(D + 'chk/%s.png' % st), np.float32); f = up*mu + f*(1-mu); row.append(f)
Image.fromarray(np.hstack([r[::2, ::2] for r in row]).astype(np.uint8)).save(D + 'chk/states-row.jpg', quality=92)
Image.fromarray(np.hstack([r[40:460, 220:830] for r in row[:2]]).astype(np.uint8)).save(T + 'upper-1to1.png')
Image.fromarray(np.hstack([r[540:800, 300:720] for r in row]).astype(np.uint8)).save(T + 'lower-1to1.png')
print(json.load(open(D + 'patches.json')))
