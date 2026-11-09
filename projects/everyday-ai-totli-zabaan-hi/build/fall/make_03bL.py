"""S1-03bL: the S1-03b plate with Beta's head and neck from S1-03a (tilted toward her). The two plates are NOT 2 px apart for him: his head and neck sit differently,
so the head is scaled to 03b's hair width and set on 03b's collar. Old head painted out with a fitted wall. Mouths: the S1-03a set through the same transform into
video-lip/mouths/S1-03bL/. Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_03bL.py"""
import os, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
P = cv2.imread(os.path.join(UP, 'S1-03b.png')); A = cv2.imread(os.path.join(UP, 'S1-03a.png')); PH, PW = P.shape[:2]
wall = np.float32(P[400:470, 640:700].reshape(-1, 3).mean(0))
def sil(im, y1=800):
    d = np.abs(im.astype(np.float32) - wall).max(2) > 30; b = np.zeros(d.shape, np.uint8); b[390:y1, 640:1000] = 1
    s = (d & (b > 0)).astype(np.uint8); s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(s, 8); s = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    c, _ = cv2.findContours(s, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(s, c, -1, 1, -1); return s
def shirt(im):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); t = ((h[..., 0] > 88) & (h[..., 0] < 118) & (h[..., 2] < 125) & (h[..., 2] > 38) & (h[..., 1] > 45)).astype(np.uint8); t[:700] = 0
    return cv2.morphologyEx(t, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
def box(s, y=650):
    q = s[:y]; xs = np.where(q.any(0))[0]; ys = np.where(q.any(1))[0]; return xs.min(), ys.min(), xs.max(), ys.max()
ba, bb = box(sil(A)), box(sil(P)); print('03a', ba, '03b', bb)
G = (bb[2] - bb[0]) / (ba[2] - ba[0]); print('grow', round(G, 3))
NA = json.load(open(os.path.join(HERE, 'neck03.json')))   # neck base points, plate px
sx, sy = NA['a']; tx, ty = NA['b']
T = np.float64([[G, 0, tx - G * sx], [0, G, ty - G * sy]])
wp = cv2.warpAffine(A, T, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
sh = cv2.morphologyEx(shirt(P), cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
sP = sil(P); old = cv2.dilate(sP, np.ones((9, 9), np.uint8)); old[735:] = 0; old[sh > 0] = 0
yy, xx = np.mgrid[320:860, 560:1100]
ok = (cv2.dilate(sP, np.ones((25, 25), np.uint8))[320:860, 560:1100] == 0) & (xx < 1030) & (yy > 360) & (yy < 730)
f = lambda x, y: np.stack([np.ones(x.size), x / 1e3, y / 1e3, x ** 2 / 1e6, y ** 2 / 1e6, x * y / 1e6], 1)
coef = np.linalg.lstsq(f(xx[ok].astype(float), yy[ok].astype(float)), P[320:860, 560:1100][ok].astype(float), rcond=None)[0]
fit = (f(xx.ravel().astype(float), yy.ravel().astype(float)) @ coef).reshape(xx.shape + (3,)).astype(np.float32)
base = P.astype(np.float32).copy(); ao = np.maximum(cv2.GaussianBlur(old.astype(np.float32), (0, 0), 2), np.clip(cv2.GaussianBlur(cv2.dilate(old, np.ones((13, 13), np.uint8)).astype(np.float32), (0, 0), 8), 0, 1) * np.clip((722 - np.arange(PH, dtype=np.float32)) / 12, 0, 1)[:, None])
lim = np.ones_like(ao); lim[700:, 960:] = 0; ao = ao * cv2.GaussianBlur(lim, (0, 0), 12) * cv2.GaussianBlur((1 - sh).astype(np.float32), (0, 0), 2)
ao = ao[320:860, 560:1100, None]; base[320:860, 560:1100] = base[320:860, 560:1100] * (1 - ao) + fit * ao
s = sil(wp, 830); hv = cv2.cvtColor(wp, cv2.COLOR_BGR2HSV)
skin = ((hv[..., 0] >= 6) & (hv[..., 0] <= 22) & (hv[..., 1] > 90) & (hv[..., 2] > 150)).astype(np.uint8)
low = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); low = cv2.dilate(low, np.ones((7, 7), np.uint8))
s[745:] &= low[745:]; s[sh > 0] = 0; c_, _ = cv2.findContours(s, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(s, c_, -1, 1, -1); s[sh > 0] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(s, 8); s = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
a = cv2.GaussianBlur(s.astype(np.float32), (0, 0), 1.2)[..., None]
out = np.clip(base * (1 - a) + wp.astype(np.float32) * a + .5, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(UP, 'S1-03bL.png'), out); cv2.imwrite(os.path.join(EK, 'S1-03bL.png'), cv2.resize(out, (466, 832), interpolation=cv2.INTER_AREA))
d = np.abs(out.astype(int) - P).max(2) > 0; y, x = np.where(d); print('bbox', x.min(), y.min(), x.max(), y.max())
src = os.path.join(PRJ, 'video-lip/mouths/S1-03a'); dst = os.path.join(PRJ, 'video-lip/mouths/S1-03bL'); os.makedirs(dst, exist_ok=True)
bx, by, bs = json.load(open(os.path.join(src, 'box.json')))['box']; S2 = int(round(bs * G)); p = T @ np.array([bx, by, 1.]); x2, y2 = int(round(p[0])), int(round(p[1]))
Mm = np.float64([[G, 0, p[0] - x2], [0, G, p[1] - y2]]); face = out[y2:y2 + S2, x2:x2 + S2]; cv2.imwrite(os.path.join(dst, 'face.png'), face); strip = [face]; names = ['closed', 'slight', 'open', 'round']
for n_ in names:
    q = cv2.imread(os.path.join(src, n_ + '.png'), cv2.IMREAD_UNCHANGED); w = cv2.warpAffine(q, Mm, (S2, S2), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    cv2.imwrite(os.path.join(dst, n_ + '.png'), w); al = w[..., 3:] / 255.; strip.append((face * (1 - al) + w[..., :3] * al).astype(np.uint8))
cv2.imwrite(os.path.join(dst, 'check.png'), np.hstack(strip)); json.dump(dict(panel='S1-03bL.png', box=[x2, y2, S2], names=names, note='S1-03a set through the head transform'), open(os.path.join(dst, 'box.json'), 'w'), indent=1)
print([x2, y2, S2])
