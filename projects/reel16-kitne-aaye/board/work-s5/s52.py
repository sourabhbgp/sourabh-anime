"""s52.py: S5-2 "what he sees": her (approved S5-sister-play, ready; small swing = in-place arm edits) on plates/s52-plate.png, with her shadow. Layers + stills.
Frame = plate[72:1744, 40:981]. Her: 40 % high, feet at 80 %, centre 52 % (plan R3 table)."""
import numpy as np, cv2, os, sys
PL = cv2.imread('plates/s52-plate.png').astype(np.float32); H, W = PL.shape[:2]; OX, OY = 40, 72
K = .40*1672/823; FEET, CX = OY+.80*1672, OX+.52*941
S = 2
def cut(path):
    a = cv2.resize(cv2.imread(path), (S*941, S*941), interpolation=cv2.INTER_CUBIC).astype(np.float32); bg = np.median(a[:40*S].reshape(-1, 3), 0); d = np.abs(a-bg).max(2)
    sh = ((a.max(2)-a.min(2) < 26) & (a.mean(2) > 115)) | (a.min(2) > 234); solid = ((d > 30) & ~sh).astype(np.uint8)
    f = np.pad(1-solid, 1, constant_values=1).astype(np.uint8); n, lab = cv2.connectedComponents(f, connectivity=4); outer = lab == lab[0, 0]
    for i in range(1, n):                                             # real holes (between the arms, the legs) stay open, white dots do not
        if i != lab[0, 0] and (lab == i).sum() > 220*S*S: outer |= lab == i
    m = (~outer[1:-1, 1:-1]).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8); m = (lab == 1+st[1:, 4].argmax()).astype(np.float32)
    lum = a.min(2); halo = (lum > 175) & (a.max(2)-lum < 40) & (np.mgrid[0:a.shape[0], 0:a.shape[1]][0] < 300*S); m[cv2.dilate(halo.astype(np.uint8), np.ones((3, 3))) > 0] = 0      # sheet grey caught between loose hairs
    core = cv2.erode(m, np.ones((3, 3))) > 0; _, lb = cv2.distanceTransformWithLabels((~core).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.where(core); idx = np.zeros(lb.max()+1, int); idx[lb[ys, xs]] = np.arange(len(ys)); a = np.where(core[..., None], a, a[ys[idx[lb]], xs[idx[lb]]])   # no grey on the edge
    return a, np.clip((cv2.GaussianBlur(m, (0, 0), 2.6)-.5)*2.2+.42, 0, 1)
def place(a, m, x0, foot):
    k = K/S; M = np.float32([[k, 0, CX-k*x0], [0, k, FEET-k*foot]]); g = lambda q: cv2.warpAffine(cv2.GaussianBlur(q, (0, 0), .8), M, (W, H), flags=cv2.INTER_LINEAR)
    return g(a), g(m)
def light(c, m):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); t = np.clip((xx-(CX-230))/460, 0, 1)[..., None]            # warm from picture left, a little darker to the right and at the feet
    v = np.clip((yy-(FEET-669))/669, 0, 1)[..., None]
    return c*(np.float32([.80, .90, 1.0])*(1-t)+np.float32([.72, .76, .82])*t)*(1-.10*v)
def shadow(m):
    s, k = .42, .50; M = np.float32([[1, -k, k*FEET], [0, -s, FEET+s*FEET]])                                          # falls towards us and to the right, as the light patch does
    q = cv2.warpAffine(m, M, (W, H)); q = cv2.GaussianBlur(q, (0, 0), 5); y = np.arange(H)[:, None]; fall = np.clip(1-(y-FEET)/300, 0, 1); q = q*fall*(y > FEET-26)
    c = cv2.ellipse(np.zeros((H, W), np.float32), (int(CX), int(FEET-8)), (150, 15), 0, 0, 360, 1, -1); return np.clip(q*.62+cv2.GaussianBlur(c, (0, 0), 8)*.42, 0, .7)
def build(path, name, ref=None):
    a, m = cut(path); ys, xs = np.where((ref if ref is not None else m) > .5); x0, foot = (xs.min()+xs.max())/2, ys.max()
    c, mm = place(a, m, x0, foot); c = light(c, mm); s = shadow(mm)[..., None]
    im = PL*(1-s*(1-np.float32([.62, .46, .42])))                    # shade goes to the blue of the room
    im = im*(1-mm[..., None])+c*mm[..., None]
    cv2.imwrite(f'layers/s52-{name}.png', np.dstack([c, mm*255]).clip(0, 255).astype(np.uint8)); cv2.imwrite(f'layers/s52-{name}-shadow.png', (s[..., 0]*255).astype(np.uint8))
    cv2.imwrite(f'out/s52-{name}-plate.png', im.clip(0, 255).astype(np.uint8)); cv2.imwrite(f'out/s52-{name}.png', im[OY:OY+1672, OX:OX+941].clip(0, 255).astype(np.uint8))
    yy, xx = np.where(mm[OY:OY+1672, OX:OX+941] > .5); print(name, '%% across %.0f-%.0f  down %.0f-%.0f' % (xx.min()/9.41, xx.max()/9.41, yy.min()/16.72, yy.max()/16.72)); return m
if __name__ == '__main__':
    r = build('ready-src.png', 'ready')
    for n in sys.argv[1:]: build(n+'.png', n.split('-')[0], r)
