"""S1-08a: the call button is in his hand the shot before and in her hand after, so the rail holder must be empty: red button and cord
painted out locally, the holder gets a shallow empty cradle. Reads the kept originals build/fall/pats/S1-08a-*-old.png, writes build/up and
board/ekonte (only this region changes; face and everything else byte-equal)."""
import os, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 'pats')
a = cv2.imread(os.path.join(T, 'S1-08a-up-old.png')); e = cv2.imread(os.path.join(T, 'S1-08a-ekonte-old.png'))
m = np.zeros(a.shape[:2], np.uint8)
cv2.polylines(m, [np.int32([(551, 1345), (552, 1375), (556, 1405), (566, 1430), (578, 1447), (592, 1468)])], False, 255, 26)
m[:1344] = 0
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
m[(yy - 1408) > (xx - 520) * .8 - 8] = 0                 # the sleeve and its outline stay
b = a.copy()
rows = [y for y in range(1344, 1480) if m[y].any()]
L = {}; Rr = {}
last = None
for y in rows:                                           # cord out: wood colour interpolated between its two sides, smoothed down the plank
    xs = np.where(m[y])[0]; l = a[y, xs.min() - 6:xs.min() - 2].mean(0); r_ = a[y, xs.max() + 3:xs.max() + 7].mean(0)
    if l.max() > 175 or last is None and l.max() > 175:  # the sleeve or pale things to the left: reuse the last wood
        l = last if last is not None else r_
    last = l; L[y] = l; Rr[y] = r_
Ls = cv2.GaussianBlur(np.float32([L[y] for y in rows])[:, None, :], (1, 0), 0, sigmaY=9)[:, 0]; Rs = cv2.GaussianBlur(np.float32([Rr[y] for y in rows])[:, None, :], (1, 0), 0, sigmaY=9)[:, 0]
for i, y in enumerate(rows):
    xs = np.where(m[y])[0]; t = np.linspace(0, 1, len(xs), dtype=np.float32)[:, None]
    b[y, xs] = np.clip(Ls[i] * (1 - t) + Rs[i] * t, 0, 255).astype(np.uint8)
al = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 2)[..., None]
b = (a * (1 - al) + b * al).astype(np.float32)
# red button out: plain holder cream, then a shallow empty cradle
cream = a[1312:1336, 536:566].reshape(-1, 3).mean(0)
r = np.zeros(a.shape[:2], np.float32); r[1262:1336, 534:572] = 1; r = cv2.GaussianBlur(r, (0, 0), 2)[..., None]
b = b * (1 - r) + cream * r
s = np.zeros(a.shape[:2], np.float32); cv2.rectangle(s, (536, 1270), (564, 1324), 1, -1); s = cv2.GaussianBlur(s, (0, 0), 2)[..., None]
b = b * (1 - .16 * s)
t = np.zeros(a.shape[:2], np.float32); cv2.line(t, (536, 1270), (564, 1270), 1, 3); cv2.line(t, (536, 1270), (536, 1324), 1, 2); t = cv2.GaussianBlur(t, (0, 0), 1)[..., None]
b = np.clip(b * (1 - .35 * t) + .5, 0, 255).astype(np.uint8)
out = a.copy(); out[1250:1480, 470:640] = b[1250:1480, 470:640]
cv2.imwrite(os.path.join(PRJ, 'build/up/S1-08a.png'), out)
k = a.shape[1] / e.shape[1]; x0, y0, x1, y1 = [int(v / k) for v in (468, 1248, 642, 1482)]
small = cv2.resize(out, (e.shape[1], e.shape[0]), interpolation=cv2.INTER_AREA)
e2 = e.copy(); e2[y0:y1, x0:x1] = small[y0:y1, x0:x1]
cv2.imwrite(os.path.join(PRJ, 'board/ekonte/S1-08a.png'), e2)
print((np.abs(out.astype(int) - a).max(2) > 0).sum(), k)
