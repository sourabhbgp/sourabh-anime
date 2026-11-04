"""Frame B S1-09W1..8: the S1-09M plate, only his head and neck replaced by the head turn S1-09h1..8 (h8 = S1-09d), scaled to S1-09M's head size,
joined under the collar (the plate's shirt always wins), plus 3 tiny tablets on the tiles right of his legs. Mouths: the S1-09d set (from look-c2/c3/c4)
through the same transform into video-lip/mouths/S1-09W8/.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_w.py"""
import os, json, shutil
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); TMP = os.path.join(HERE, 'pats')
UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
P = cv2.imread(os.path.join(UP, 'S1-09M.png')); D = cv2.imread(os.path.join(UP, 'S1-09d.png')); PH, PW = P.shape[:2]
X0, Y0, X1, Y1 = 560, 330, 1060, 860                    # the working box
sift = cv2.SIFT_create(8000)
# 09d -> 09M on shirt, strap and door only
m = np.zeros(P.shape[:2], np.uint8); m[745:1000, 620:1100] = 255; m[420:760, 990:1100] = 255
k1, d1 = sift.detectAndCompute(cv2.cvtColor(D, cv2.COLOR_BGR2GRAY), cv2.resize(m, (D.shape[1], D.shape[0]), interpolation=cv2.INTER_NEAREST))
k2, d2 = sift.detectAndCompute(cv2.cvtColor(P, cv2.COLOR_BGR2GRAY), m)
mt = cv2.BFMatcher().knnMatch(d1, d2, k=2); gg = [a for a, b in mt if a.distance < .75 * b.distance]
M0, inl = cv2.estimateAffinePartial2D(np.float32([k1[a.queryIdx].pt for a in gg]), np.float32([k2[a.trainIdx].pt for a in gg]), ransacReprojThreshold=2.5, maxIters=20000)
print('09d->09M', M0.round(3).tolist(), int(inl.sum()))
wall_px = np.float32(P[360:440, 580:640].reshape(-1, 3).mean(0))

def silhouette(im):
    d = np.abs(im.astype(np.float32) - wall_px).max(2) > 30
    r = np.zeros(d.shape, np.uint8); r[X0 - 0 + 0:0, :] = 0
    box = np.zeros(d.shape, np.uint8); box[345:800, 600:985] = 1; box[690:, 955:] = 0
    s = (d & (box > 0)).astype(np.uint8)
    s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(s, 8); k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); s = (lb == k).astype(np.uint8)
    c, _ = cv2.findContours(s, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(s, c, -1, 1, -1)   # skin is near the wall colour: no holes
    return s

def shirt(im):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    t = ((h[..., 0] > 88) & (h[..., 0] < 118) & (h[..., 2] < 125) & (h[..., 1] > 45)).astype(np.uint8); t[:700] = 0; t[:, :600] = 0
    t = cv2.morphologyEx(t, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(t, 8); k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); t = (lb == k).astype(np.uint8)
    # the collar's light edge and outline belong to the shirt too
    return cv2.morphologyEx(t, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))

def hairw(im):
    s = silhouette(im)[:640]; x = np.where(s.any(0))[0]; return int(x.max() - x.min())
wM, wD = hairw(P), hairw(cv2.warpAffine(D, M0, (PW, PH), flags=cv2.INTER_CUBIC))
G = wM / wD; print('hair width 09M', wM, '09d on 09M', wD, 'grow', round(G, 3))
PIV = (860, 745)                                         # neck base
Mg = np.float64([[G, 0, PIV[0] * (1 - G)], [0, G, PIV[1] * (1 - G)]])
T = (np.vstack([Mg, [0, 0, 1]]) @ np.vstack([M0, [0, 0, 1]]))[:2]

# head-free plate: the wall fitted over his old head, the neck skin below the jaw stays
sM = silhouette(P); sh = cv2.dilate(shirt(P), np.ones((3, 3), np.uint8))
old = cv2.dilate(sM, np.ones((9, 9), np.uint8)); old[745:] = 0; old[sh > 0] = 0; old[690:, 955:] = 0; old[690:, :785] = 0
yy, xx = np.mgrid[300:860, 540:1080]
ok = (old[300:860, 540:1080] == 0) & (cv2.dilate(silhouette(P), np.ones((25, 25), np.uint8))[300:860, 540:1080] == 0) & (xx < 985) & (yy > 345) & (yy < 760)
A = np.stack([np.ones(ok.sum()), xx[ok], yy[ok], xx[ok] ** 2, yy[ok] ** 2, xx[ok] * yy[ok]], 1).astype(np.float64); A[:, 1:3] /= 1000; A[:, 3:] /= 1e6
coef = np.linalg.lstsq(A, P[300:860, 540:1080][ok].astype(np.float64), rcond=None)[0]
Af = np.stack([np.ones(xx.size), xx.ravel() / 1e3, yy.ravel() / 1e3, xx.ravel() ** 2 / 1e6, yy.ravel() ** 2 / 1e6, (xx * yy).ravel() / 1e6], 1)
wallfit = (Af @ coef).reshape(xx.shape + (3,)).astype(np.float32)
base = P.astype(np.float32).copy()
ao = np.maximum(cv2.GaussianBlur(old.astype(np.float32), (0, 0), 2), np.clip(cv2.GaussianBlur(cv2.dilate(old, np.ones((13, 13), np.uint8)).astype(np.float32), (0, 0), 8), 0, 1))
lim = np.ones_like(ao); lim[700:, 950:] = 0; ao = ao * cv2.GaussianBlur(lim, (0, 0), 12); ao = (ao * cv2.GaussianBlur((1 - sh).astype(np.float32), (0, 0), 2))[300:860, 540:1080, None]
base[300:860, 540:1080] = base[300:860, 540:1080] * (1 - ao) + wallfit * ao

# tablets: tiny, on the tiles right of his legs by the bed edge, identical on every frame
TAB = [(1150, 1487, 11, 6), (1212, 1508, 10, 5), (1262, 1478, 9, 5)]
tab = np.zeros_like(base)
def tablets(im):
    o = im.copy()
    sh_ = np.zeros(o.shape[:2], np.float32)
    for x, y, a, b in TAB: cv2.ellipse(sh_, (x + 2, y + 4), (a + 2, b + 1), 0, 0, 360, 1, -1, cv2.LINE_AA)
    sh_ = cv2.GaussianBlur(sh_, (0, 0), 1.6)[..., None] * .38
    o = o * (1 - sh_)
    for x, y, a, b in TAB:
        cv2.ellipse(o, (x, y + 2), (a, b), 0, 0, 360, (150, 165, 190), -1, cv2.LINE_AA)        # side of the tablet
        cv2.ellipse(o, (x, y), (a, b), 0, 0, 360, (235, 243, 250), -1, cv2.LINE_AA)
        cv2.ellipse(o, (x, y), (a, b), 0, 0, 360, (60, 70, 90), 1, cv2.LINE_AA)
    return o
frames = []
for i in range(1, 9):
    H = cv2.imread(os.path.join(UP, f'S1-09h{i}.png'))
    wp = cv2.warpAffine(H, T, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    s = silhouette(wp).astype(np.uint8)
    hv = cv2.cvtColor(wp, cv2.COLOR_BGR2HSV); st_ = ((hv[..., 0] > 88) & (hv[..., 0] < 118) & (hv[..., 2] < 125) & (hv[..., 2] > 38) & (hv[..., 1] > 45)).astype(np.uint8); st_[:700] = 0
    s[cv2.morphologyEx(st_, cv2.MORPH_OPEN, np.ones((11, 11), np.uint8)) > 0] = 0                                 # his shirt stays the plate's; his chin may lie over the collar, as drawn
    s[800:] = 0
    n, lb, st, _ = cv2.connectedComponentsWithStats(s, 8); k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); s = (lb == k).astype(np.uint8)
    s[715:, :740] = 0
    a = cv2.GaussianBlur(s.astype(np.float32), (0, 0), 1.2)[..., None]
    f = base * (1 - a) + wp.astype(np.float32) * a
    f = tablets(f)
    frames.append(np.clip(f + .5, 0, 255).astype(np.uint8))
for i, f in enumerate(frames, 1):
    cv2.imwrite(os.path.join(UP, f'S1-09W{i}.png'), f); cv2.imwrite(os.path.join(EK, f'S1-09W{i}.png'), cv2.resize(f, (466, 832), interpolation=cv2.INTER_AREA))
# proof
out = {}
for i, f in enumerate(frames, 1):
    d = np.abs(f.astype(int) - P).max(2) > 0
    d2 = d.copy(); d2[340:800, 590:1010] = False
    for x, y, a, b in TAB: d2[y - 14:y + 16, x - 18:x + 20] = False
    yy2, xx2 = np.where(d)
    out[f'W{i}'] = dict(bbox=[int(xx2.min()), int(yy2.min()), int(xx2.max()), int(yy2.max())], changed_outside_head_and_tablets=int(d2.sum()))
print(json.dumps(out)); json.dump(dict(T=T.tolist(), grow=G, diff_vs_09M=out), open(os.path.join(TMP, 'S1-09W.json'), 'w'), indent=1)
cr = [cv2.resize(f[300:860, 540:1080], None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA) for f in frames]
cv2.imwrite(os.path.join(TMP, 'S1-09W-strip.jpg'), np.vstack([np.hstack(cr[:4]), np.hstack(cr[4:])]), [cv2.IMWRITE_JPEG_QUALITY, 92])
# mouths: the S1-09d set through T
src = os.path.join(PRJ, 'video-lip/mouths/S1-09d'); dst = os.path.join(PRJ, 'video-lip/mouths/S1-09W8'); os.makedirs(dst, exist_ok=True)
bj = json.load(open(os.path.join(src, 'box.json'))); bx, by, bs = bj['box']
sc = float(np.hypot(T[0, 0], T[1, 0])); p = T @ np.array([bx, by, 1.0]); S2 = int(round(bs * sc)); x2, y2 = int(round(p[0])), int(round(p[1]))
Mm = np.float64([[T[0, 0], T[0, 1], T[0, 0] * bx + T[0, 1] * by + T[0, 2] - x2], [T[1, 0], T[1, 1], T[1, 0] * bx + T[1, 1] * by + T[1, 2] - y2]])
names = [n for n in ('closed', 'slight', 'open', 'round') if os.path.exists(os.path.join(src, n + '.png'))]
face = frames[7][y2:y2 + S2, x2:x2 + S2]; cv2.imwrite(os.path.join(dst, 'face.png'), face); strip = [face]
for n in names:
    q = cv2.imread(os.path.join(src, n + '.png'), cv2.IMREAD_UNCHANGED); w = cv2.warpAffine(q, Mm, (S2, S2), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    cv2.imwrite(os.path.join(dst, n + '.png'), w); al = w[..., 3:] / 255.; strip.append((face * (1 - al) + w[..., :3] * al).astype(np.uint8))
cv2.imwrite(os.path.join(dst, 'check.png'), np.hstack(strip))
json.dump(dict(panel='S1-09W8.png', box=[x2, y2, S2], names=names, note='aa = open, oo = round; S1-09d set (look-c2/c3/c4) through the head transform'), open(os.path.join(dst, 'box.json'), 'w'), indent=1)
print(names, [x2, y2, S2])
