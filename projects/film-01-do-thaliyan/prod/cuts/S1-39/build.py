"""S1-39 (POV, morning: he goes on). His back walking away down the lane, small and far, shrinking.
Method = S1-34 round 4 A (approved): whole-figure in-place cycle drawings, held 3 f, position on ONES every frame.
10 drawings: cycle-raw cells 3,1,4,5,6,7 (left leg swing) + right-raw cells 1..4 (right leg swing), all redrawn from
the one back key, registered on the upper body (head, torso, gamchha, can) so the body and head hold.
Path: feet (745, 647) 200 px tall -> (690, 578) 134 px tall (card), even walking speed in the world (1/height linear),
scaled about the ground point. Mist veil over HIS layer only 0 -> 50%. Soft contact shadow rides with him. Two far
birds cross high. Camera: centred push 1.00 -> 1.05, linear, flat plate.
Use: prod/lib/py prod/cuts/S1-39/build.py [--render]"""
import sys, os, json, math, shutil, numpy as np, cv2
from PIL import Image, ImageDraw
import scipy.ndimage as ndi
sys.path.insert(0, 'prod/lib'); import s1lib as L
D = 'prod/cuts/S1-39/'; A = D + 'assets/'; T = '/tmp/s1lib/s39/'
FRAMES, HOLD = 72, 3
P0, P1, H0, H1 = (705.0, 647.0), (675.0, 578.0), 200.0, 134.0        # master px: card y and heights; x on the lane right of its middle (card 745 -> 705, 690 -> 675): off the haystack verge, padlock (x 633) clear of his head
CW, CH = 384, 512
ORDER = ['c3', 'c1', 'c4', 'c5', 'c6', 'c7', 'r1', 'r2', 'r3', 'r4']   # one full cycle, two steps (15 f per step)
LEGS_Y = 285                                                          # cell px: below this the drawings differ (dhoti, legs)

def cells():
    C = Image.open(D + 'cycle-raw.png').convert('RGBA'); R = Image.open(D + 'right-raw.png').convert('RGBA'); out = {}
    for i in range(8): out['c%d' % (i + 1)] = C.crop(((i % 4) * CW, (i // 4) * CH, (i % 4) * CW + CW, (i // 4) * CH + CH))
    for j in range(4): x, y = (j % 2) * 768 + 192, (j // 2) * 512; out['r%d' % (j + 1)] = R.crop((x, y, x + CW, y + CH))
    return {k: np.asarray(v, np.float32) for k, v in out.items()}

def on_grey(a): return a[..., :3] * (a[..., 3:] / 255) + 200 * (1 - a[..., 3:] / 255)

def register_all(C):
    """every drawing onto c3 by its upper body (scale + shift, never a warp). Returns {name: RGBA float}."""
    base = on_grey(C['c3']); out = {'c3': C['c3']}
    for n in ORDER[1:]:
        _, info = L.register(on_grey(C[n]), base, exclude=[[0, LEGS_Y, CW, CH]], scales=np.arange(0.97, 1.0301, 0.0025))
        out[n] = cv2.warpAffine(C[n], info['M'], (CW, CH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        print('reg %s: scale %.4f shift %.2f,%.2f err %.2f' % (n, info['scale'], info['dx'], info['dy'], info['err']))
    return out

def head_box(a):
    """hair blob (dark, top of the figure): bbox width, height."""
    rgb, al = a[..., :3], a[..., 3] > 128; dark = (L.lum(rgb) < 70) & al; dark[110:] = False
    ys, xs = np.where(dark); return xs.max() - xs.min(), ys.max() - ys.min(), ys.min()

def ground(a):
    """the ground point of the drawing: x = body centre at hip height, y = lowest sole / tyre pixel."""
    al = a[..., 3] > 128; ys = np.where(al.any(1))[0]; top, bot = ys.min(), ys.max()
    row = np.where(al[230])[0]; body = row[row < row.min() + 110]   # the kurta at hip height, picture-left part (the body)
    return float(body.mean()), float(bot), float(bot - top)

def tone(a, mist):
    """into the morning: soft, cool, a little of the air between us and him (backlit, no rim)."""
    rgb = a[..., :3].copy(); g = L.lum(rgb)[..., None]
    rgb = g + (rgb - g) * 0.80                         # a little less colour at distance
    rgb = rgb * np.float32([0.90, 0.92, 0.97])          # backlit, his back in soft shade
    rgb = rgb * 0.84 + mist * 0.16                      # the air
    return np.dstack([np.clip(rgb, 0, 255), a[..., 3]])

def height(f):
    u = f / (FRAMES - 1); return 1.0 / (1 / H0 + (1 / H1 - 1 / H0) * u)
def anchor(f):
    k = (H0 - height(f)) / (H0 - H1); return P0[0] + (P1[0] - P0[0]) * k, P0[1] + (P1[1] - P0[1]) * k

def bird(w):
    im = Image.new('RGBA', (40, 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (78, 80, 92, 235)
    if w == 0: d.line([(3, 6), (12, 13), (20, 15), (28, 13), (37, 6)], fill=c, width=3)   # wings up
    else: d.line([(3, 16), (12, 14), (20, 15), (28, 14), (37, 16)], fill=c, width=3)      # wings level, down stroke
    d.ellipse([18, 13, 23, 18], fill=c); return im

def build():
    os.makedirs(A, exist_ok=True); os.makedirs(T, exist_ok=True)
    if not os.path.exists(T + 'plate.png'): L.up2('prod/masters/POV-M.png', T + 'plate.png')
    shutil.copy(T + 'plate.png', A + 'plate.png')
    M = L.load('prod/masters/POV-M.png'); mist = M[430:470, 380:460].reshape(-1, 3).mean(0)     # haze over the far field (166 grey)
    sky = M[300:330, 380:520].reshape(-1, 3).mean(0)
    print('mist colour', mist.round(), 'sky', sky.round())
    C = register_all(cells())
    for n in ORDER: print('head %s: w %d h %d top %d' % ((n,) + head_box(C[n])))
    gx, gy, fh = ground(C['c3']); print('c3 ground (%.1f, %.1f), figure height %.1f cell px' % (gx, gy, fh))
    k0 = 2 * H0 / fh                                    # cell px -> plate px at f0 (200 master px = 400 plate px)
    W0, Hh = round(CW * k0), round(CH * k0)
    ox, oy = 2 * P0[0], 2 * P0[1]                       # origin = the ground point at f0, plate px
    bx, by = ox - gx * k0, oy - gy * k0                 # layer box top-left so the drawing's ground point sits on P0
    veil_rgb = (mist * 0.6 + sky * 0.4)
    for n in ORDER:
        a = tone(C[n], mist); im = Image.fromarray(a.astype(np.uint8), 'RGBA').resize((W0, Hh), Image.LANCZOS); im.save(A + 'm-%s.png' % n)
        al = np.asarray(im)[..., 3]; v = np.dstack([np.broadcast_to(veil_rgb, al.shape + (3,)), al]).astype(np.uint8)
        Image.fromarray(v, 'RGBA').save(A + 'v-%s.png' % n)
    # contact shadow under feet and tyre (diffuse morning light: faint), rides with him
    sw, shh = W0, 60; s = Image.new('L', (sw, shh), 0)
    ImageDraw.Draw(s).ellipse([gx * k0 - 70, 22, gx * k0 + 150, 42], fill=255)
    s = ndi.gaussian_filter(np.asarray(s, np.float32) / 255, 7) * 0.30
    Image.fromarray(np.repeat(((1 - s) * 255)[..., None], 3, 2).astype(np.uint8)).save(A + 'shadow.png')
    bird(0).save(A + 'bird-0.png'); bird(1).save(A + 'bird-1.png')
    # ---- spec
    sched = [[HOLD * i, ORDER[i % len(ORDER)]] for i in range(FRAMES // HOLD)]
    slide = [[f, 2 * anchor(f)[0] - ox, 2 * anchor(f)[1] - oy] for f in range(FRAMES)]
    scale = [[f, height(f) / H0] for f in range(FRAMES)]
    tf = dict(origin=[ox, oy], slide=slide, scale=scale)
    fig = dict(id='milkman', figure=True, free=True, box=[bx, by, W0, Hh], states={n: 'm-%s.png' % n for n in ORDER}, sched=sched, **tf)
    veil = dict(id='veil', box=[bx, by, W0, Hh], states={n: 'v-%s.png' % n for n in ORDER}, sched=sched, op=[[0, 0.0], [FRAMES - 1, 0.5]], **tf)
    shadow = dict(id='shadow', src='shadow.png', blend='multiply', box=[bx, oy - 32, sw, shh], **tf)
    birds = []
    for i, (x0, y0, x1, y1, ph) in enumerate([(2330, -40, 1840, 120, 0), (2410, -10, 1930, 150, 1)]):
        birds.append(dict(id='bird%d' % i, box=[x0, y0, 40, 24], states={'w0': 'bird-0.png', 'w1': 'bird-1.png'},
                          sched=[[f, 'w%d' % (((f // 3) + ph) % 2)] for f in range(0, FRAMES, 3)],
                          slide=[[0, 0, 0], [FRAMES - 1, x1 - x0, y1 - y0]]))
    Sp = {'cut': 'S1-39', 'frames': FRAMES, 'iw': 3344, 'ih': 1882,
          'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': FRAMES, 'z': 1.05, 'cx': 0.5, 'cy': 0.5, 'ease': 'lin'}],
          'layers': [{'id': 'plate', 'src': 'plate.png'}, shadow, fig, veil] + birds}
    json.dump(Sp, open(D + 'spec.json', 'w'), indent=1)
    # planted-foot report: the ground point travel per hold (master px)
    print('travel per hold (master px):', ['%.1f' % math.dist(anchor(f), anchor(f + HOLD - 1)) for f in range(0, FRAMES - HOLD, HOLD * 4)])
    return D + 'spec.json'

if __name__ == '__main__':
    sp = build()
    if '--render' in sys.argv:
        L.comp(json.load(open(sp)), 'video/s1-prod/s1-39/', A); L.render('video/s1-prod/s1-39/', 'render/cuts/S1-39.mp4')
