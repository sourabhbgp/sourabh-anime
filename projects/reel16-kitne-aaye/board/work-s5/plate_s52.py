"""plate_s52.py: S5-2 backdrop = S5-places-night desk view, 1.49 x closer, chair painted out in code (floor, tile lines, foot of the door leaf).
plates/s52-plate.png is 8.5 % bigger than the frame (for drift and rise); the frame of the plan starts at (40, 72)."""
import numpy as np, cv2
Z = 1.4913; X0, Y0, X1, Y1 = 256, 62, 941, 1280
src = cv2.imread('../refs/s5/place-roomC-1.png')[Y0:Y1, X0:X1]
W, H = round((X1-X0)*Z), round((Y1-Y0)*Z); im = cv2.resize(src, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
P = lambda x, y: ((x/2.5+230-X0)*Z, (y/2.5+960-Y0)*Z)                 # measured on a 2.5 x crop of the source
poly = lambda pts, f=1.: cv2.GaussianBlur(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32([P(*p) for p in pts])], 255), (0, 0), f).astype(np.float32)/255
chair = poly([(-60, 118), (395, 131), (560, 158), (722, 172), (764, 196), (768, 300), (748, 520), (706, 540), (694, 840), (-60, 840)], .8)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u, v = xx/W, yy/H
L = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32); flat = np.abs(L-cv2.medianBlur(L.astype(np.uint8), 15)) < 2.5
# floor in the shade: quadratic colour fit on clean shade pixels round the chair
near = poly([(-60, 465), (585, 525), (560, 800), (-60, 800)], .1)+poly([(700, 545), (900, 545), (980, 800), (690, 800)], .1)+poly([(775, 330), (900, 380), (900, 520), (760, 520)], .1)+poly([(480, 120), (560, 135), (575, 160), (420, 145)], .1)
s = (near > .9) & flat & ~((chair > 0) & (near < .9)); B = np.stack([np.ones_like(u), u, v, u*v, u*u, v*v], -1); C = np.linalg.lstsq(B[s], im[s], rcond=None)[0]; fl = B@C
print('floor fit px', s.sum(), 'mean error', np.abs(fl[s]-im[s]).mean().round(2))
# the edge of the passage light, soft and widening away from the frame's foot
mid = 1390+.474*(xx-248); wd = np.maximum(4, .17*(xx-248)); t = np.clip((mid-yy)/wd+.5, 0, 1); t = (t*t*(3-2*t))*(xx > 244)
lit = np.median(im[1425:1450, 430:470].reshape(-1, 3), 0); fl = fl*(1-t[..., None])+lit*t[..., None]
def line(img, a, b, k, w=1.7):
    m = np.zeros((H*4, W*4), np.uint8); cv2.line(m, tuple(int(c*4) for c in P(*a)), tuple(int(c*4) for c in P(*b)), 255, max(1, round(w*4)), cv2.LINE_AA); m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None]/255
    return img*(1-m*(1-k))
for y in (87, 212, 358, 533, 753): fl = line(fl, (-80, y), (900, y), .76)
fl = line(fl, (625, 0), (411, 840), .74); fl = line(fl, (376, 0), (-78, 840), .74); fl = line(fl, (872, 0), (884, 840), .76)
fl += np.random.default_rng(3).normal(0, .7, (H, W, 1))
wide = cv2.GaussianBlur(cv2.dilate(chair, np.ones((41, 41))), (0, 0), 12); wide *= ((xx > 395) & (yy > 1405)); wide *= np.clip((xx-395)/12, 0, 1)
fm = np.maximum(chair, wide)[..., None]; im = im*(1-fm)+fl*fm
# foot of the door leaf: edges run to the leaf's own vanishing point
leaf = [(408, 100), (408, 137), (-60, 668), (-60, 100)]; lm = poly(leaf, .6)*chair
rail = np.median(im[int(P(330, 118)[1])-6:int(P(330, 118)[1])+6, int(P(330, 118)[0])-12:int(P(330, 118)[0])+12].reshape(-1, 3), 0); g = np.clip(1-.16*(yy-P(0, 137)[1])/(P(0, 600)[1]-P(0, 137)[1]), .8, 1)[..., None]
shade = cv2.GaussianBlur(poly([(408, 137), (-60, 668), (-60, 740), (440, 160)], 1), (0, 0), 9)[..., None]; im = im*(1-shade*.30*(1-lm[..., None])*chair[..., None])
tone = im[int(P(0, 122)[1])-3:int(P(0, 122)[1])+1].mean(0); tone = cv2.GaussianBlur(np.where((np.abs(tone-rail).max(1) < 22)[:, None], tone, rail)[None].astype(np.float32), (0, 0), 14)[0]   # rail colour, column by column
im = im*(1-lm[..., None])+tone[None]*g*lm[..., None]
K = dict(w=1.7); im = line(im, (163, 142), (60, 262), .55, 1.6); im = line(im, (153, 128), (60, 236), .62, 1.4); im = line(im, (80, 120), (80, 512), .55, 1.5); im = line(im, (410, 136), (-60, 668), .08, 3.2)
# the wall behind her fists a little darker (frame 41 to 43 across, 47 to 57 down), only on the wall seen through the door
wall = np.zeros((H, W), np.float32); wall[106:1228, 251:784] = 1; wall = cv2.GaussianBlur(wall, (0, 0), 1.2)
dk = np.clip((yy-430)/420, 0, 1); dk = dk*dk*(3-2*dk)*(1.12-.24*np.clip((xx-251)/533, 0, 1))      # lit from above: falls off downward, a touch more on the glow side
im *= 1-(dk*wall)[..., None]*np.float32([.22, .24, .20])
cv2.imwrite('plates/s52-plate.png', im.clip(0, 255).astype(np.uint8)); cv2.imwrite('plates/s52-frame.png', im[72:72+1672, 40:981].clip(0, 255).astype(np.uint8)); print(im.shape)
