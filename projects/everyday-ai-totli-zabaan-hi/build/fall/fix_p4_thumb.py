"""S1-04p4: ChatGPT drew the thumb in shadow (dark brown), it popped against p3 and p5. Lift it to the skin of p3's thumb, add the nail.
Run after make_pats.py P1. Keeps outlines (dark pixels) as they are."""
import os, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
f = cv2.imread(os.path.join(PRJ, 'build/up/S1-04p4.png')); p3 = cv2.imread(os.path.join(PRJ, 'build/up/S1-04p3.png'))
x0, y0, x1, y1 = 425, 800, 535, 860
r = f[y0:y1, x0:x1].astype(np.float32)
hsv = cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2HSV)
m = ((hsv[..., 0] >= 6) & (hsv[..., 0] <= 22) & (hsv[..., 2] > 120) & (hsv[..., 2] < 225) & (hsv[..., 1] > 110)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); m = (lab == k).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
src = r[m > 0].mean(0)
tgt = p3[800:830, 460:500].reshape(-1, 3).astype(np.float32)
hs = cv2.cvtColor(p3[800:830, 460:500], cv2.COLOR_BGR2HSV).reshape(-1, 3)
tgt = tgt[(hs[:, 2] > 170)].mean(0)
print('thumb', src, '->', tgt, 'px', int(m.sum()))
a = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2) * np.clip((np.arange(x1 - x0, dtype=np.float32) - 8) / 45, 0, 1)[None, :])[..., None]
out = r * (1 - a) + (r * (tgt / src)) * a
# nail at the tip
yy, xx = np.where(m > 0); tx = int(xx.max()); ty = int(yy[xx >= tx - 8].mean())
nail = out.copy(); cv2.ellipse(nail, (tx - 13, ty), (12, 8), -4, 0, 360, (150, 190, 238), -1, cv2.LINE_AA); cv2.ellipse(nail, (tx - 13, ty), (12, 8), -4, 90, 270, (80, 120, 180), 2, cv2.LINE_AA)
out = cv2.GaussianBlur(nail, (0, 0), .8)
g = np.zeros(r.shape[:2], np.float32); cv2.ellipse(g, (tx - 13, ty), (15, 11), -4, 0, 360, 1, -1); g = cv2.GaussianBlur(g, (0, 0), 1.5)[..., None]
res = r * (1 - a) + (r * (tgt / src)) * a; res = res * (1 - g) + out * g
f[y0:y1, x0:x1] = np.clip(res + .5, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(PRJ, 'build/up/S1-04p4.png'), f)
cv2.imwrite(os.path.join(PRJ, 'board/ekonte/S1-04p4.png'), cv2.resize(f, (428, 760), interpolation=cv2.INTER_AREA))
