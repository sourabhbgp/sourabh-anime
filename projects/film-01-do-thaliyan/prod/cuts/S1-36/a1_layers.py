"""S1-36 layers: milkman (back, 3 in-betweens, profile) and Amma (s1 bowed, s2 head up), each through ONE fixed head mask."""
import sys, json; sys.path.insert(0, 'prod/lib')
import numpy as np, scipy.ndimage as ndi
from PIL import Image
import s1lib as L
D = 'prod/cuts/S1-36/'; A = D + 'assets/'
plate = L.load(A + 'plate.png')
CM = [300, 260, 680, 935]; CA = [1230, 180, 1560, 766]
def pinfill(m, pin=150):
    b = m > 0.5; g = ndi.binary_fill_holes(b) & ~b; lab, k = ndi.label(g)
    if k: g = np.isin(lab, 1 + np.where(ndi.sum(g, lab, range(1, k + 1)) < pin)[0])
    print('pinholes filled', int(g.sum())); return np.maximum(m, ndi.gaussian_filter(g.astype(np.float32), 0.8) * g + g)
def feather(shape, box, s):
    m = np.zeros(shape, np.float32); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = 1; return ndi.gaussian_filter(m, s)
# ---------- milkman, raw crop space 941x1672
back = L.load(D + 'M-back-raw.png')
HB = (150, 150, 941, 900)
prof, r = L.register(L.load(D + 'M-prof-raw.png', (941, 1672)), back, [HB]); print('prof reg', {k: v for k, v in r.items() if k != 'M'})
ib = Image.open(D + 'M-ib-raw.png').convert('RGB'); c = ib.size[0] // 2
SB = (60, 200, 900, 1040)
cells = []
for i in range(3):
    cell = np.asarray(ib.crop(((i % 2) * c, (i // 2) * c, (i % 2 + 1) * c, (i // 2 + 1) * c)).resize((840, 840), Image.LANCZOS), np.float32)
    bb = back[SB[1]:SB[3], SB[0]:SB[2]]
    reg, r = L.register(cell, bb, [(100, 0, 840, 640)], scales=np.arange(0.96, 1.0401, 0.005)); print('ib%d reg' % (i + 1), {k: v for k, v in r.items() if k != 'M'})
    X = back.copy(); X[SB[1]:SB[3], SB[0]:SB[2]] = reg; cells.append(X)
MH = feather((1672, 941), (190, 170, 900, 875), 14)[..., None]
states = {'back': back, 'ib1': cells[0], 'ib2': cells[1], 'ib3': cells[2], 'prof': prof}
for k, X in states.items():
    L.save(back * (1 - MH) + X * MH, D + 'src/M-%s-comp.png' % k)
k2 = 2.0
EX = [610, 740, 1290, 1870]; IN = [600, 700, 1360, 1870]
fullB, mB, iB = L.pose(D + 'src/M-back-comp.png', base=plate, plate=plate, exclude=[EX], inbox=IN, crop=CM); mB = np.clip(pinfill(mB), 0, 1)
# fixed head mask in plate px
MHp = np.zeros(plate.shape[:2], np.float32)
sz = (760, 1350); MHp[520:1870, 600:1360] = np.asarray(Image.fromarray((MH[..., 0] * 255).astype(np.uint8)).resize(sz, Image.BILINEAR), np.float32) / 255
HBp = [740, 640, 1360, 1300]
lay = {'back': (iB['fg'], mB)}
for k in ['ib1', 'ib2', 'ib3', 'prof']:
    full, m, info = L.pose(D + 'src/M-%s-comp.png' % k, base=fullB, plate=plate, exclude=[HBp], inbox=IN, crop=CM); m = np.clip(pinfill(m), 0, 1)
    lay[k] = (iB['fg'] * (1 - MHp[..., None]) + info['fg'] * MHp[..., None], mB * (1 - MHp) + m * MHp)
# soft: near and out of focus (premultiplied blur, same for every state)
def soft(fg, m, s=3.0):
    a = L.blur(fg * m[..., None], s); mm = ndi.gaussian_filter(m, s); return a / np.maximum(mm, 1e-4)[..., None], mm
def tobottom(fg, m, y=1866):   # his body runs past the master crop bottom (plate 1870): carry the last rows to the plate edge (never on screen, the frame ends at plate y 1536)
    fg = fg.copy(); m = m.copy(); fg[y:] = fg[y - 1:y]; m[y:] = m[y - 1:y]; return fg, m
CUT_Y1, CUT_X1 = 1176, 880
R = [836, 690, 960, 1205]   # the post band above his shoulders (plate px): rembg kept the drawn post behind his head
def nopost(fg, m):
    """per row of the post band: drop the matte from the band's left side up to the first ink line of his head or neck
    (lum under 60 after the post's own left outline); a row with no ink = post only."""
    x0, y0, x1, y1 = R; l = L.lum(L.blur(fg, 0.7)); cut = np.zeros_like(m)
    for y in range(y0, y1):
        r = l[y, x0 + 18:x1]; hit = np.where(r < 60)[0]
        cut[y, x0:(x0 + 18 + hit[0]) if len(hit) else x1] = 1
    cut = ndi.gaussian_filter(ndi.median_filter(cut, 9), 1.0)
    cut[CUT_Y1:, CUT_X1:] = 0   # round 1: never cut the collar (below the collar line, right of its left end); the post's far-left sliver still goes
    # round 1: the hair stays whole in front of the post: his dark ink and hair (not the post, which equals the plate there) are never cut
    P = plate.astype(np.float32); df = np.abs(fg - P).sum(2); dark = (L.lum(fg) < 90) & (df > 60)
    keep = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_dilation(ndi.binary_opening(dark, iterations=2), iterations=6), iterations=3))   # filled: a light tuft inside the hair is hair too
    keep = ndi.gaussian_filter(keep.astype(np.float32), 1.0)
    cut = cut * (1 - keep)
    m = m * (1 - cut); b = m > 0.08; lab, n = ndi.label(b)
    main = np.isin(lab, [1 + int(np.argmax(ndi.sum(b, lab, range(1, n + 1))))])   # drop specks left in the band
    return fg, np.clip(pinfill(m * ndi.binary_dilation(main, iterations=2), 400), 0, 1)   # round 1: close the small pockets the cut leaves inside the head
for k in lay: lay[k] = tobottom(*nopost(*lay[k]))
U = np.zeros(plate.shape[:2], np.float32)
for k in lay: lay[k] = soft(*lay[k]); U = np.maximum(U, lay[k][1])
bm = L.bbox(U); print('milk box', bm)
out = {}
for k, (fg, m) in lay.items():
    out['m-' + k] = L.save_rgba(fg, m, bm, A + 'milk-%s.png' % k)
ys, xs = np.where(mB > 0.5); print('milk matte master x %.0f..%.0f y %.0f..' % (xs.min() / 2, xs.max() / 2, ys.min() / 2))
# ---------- Amma
EXa = [2640, 500, 2980, 1395]; INa = [2560, 440, 3060, 1420]
fA, mA, iA = L.pose(D + 'A-s1-raw.png', base=plate, plate=plate, exclude=[EXa], inbox=INa, crop=CA); mA = np.clip(pinfill(mA), 0, 1)
full2, m2, i2 = L.pose(D + 'A-s2-raw.png', base=fA, plate=plate, exclude=[[2620, 500, 2990, 800]], inbox=INa, crop=CA); m2 = np.clip(pinfill(m2), 0, 1)
MHa = np.zeros(plate.shape[:2], np.float32)
MHa[360:1532, 2460:3120] = np.asarray(Image.fromarray((feather((1672, 941), (240, 190, 730, 600), 10) * 255).astype(np.uint8)).resize((660, 1172), Image.BILINEAR), np.float32) / 255
s2 = (iA['fg'] * (1 - MHa[..., None]) + i2['fg'] * MHa[..., None], mA * (1 - MHa) + m2 * MHa)
ba = L.bbox(np.maximum(mA, s2[1])); print('amma box', ba)
out['a-s1'] = L.save_rgba(iA['fg'], mA, ba, A + 'amma-s1.png'); out['a-s2'] = L.save_rgba(s2[0], s2[1], ba, A + 'amma-s2.png')
ys, xs = np.where(mA > 0.5); print('amma master: head top y %.1f feet y %.1f height %.1f x %.0f..%.0f' % (ys.min() / 2, ys.max() / 2, (ys.max() - ys.min()) / 2, xs.min() / 2, xs.max() / 2))
S = L.shadow(iA['fg'], plate, mA); sb = L.bbox((S < 0.995).astype(np.float32) * L.boxmask(S.shape, [[2400, 1250, 3200, 1500]]))
out['a-shadow'] = L.save_shadow(S, sb, A + 'amma-shadow.png')
print('reports', L.matte_report(mA, INa, iA['fg'], plate), L.matte_report(s2[1], INa, s2[0], plate))
json.dump(out, open(D + 'src/boxes.json', 'w')); print(out)
