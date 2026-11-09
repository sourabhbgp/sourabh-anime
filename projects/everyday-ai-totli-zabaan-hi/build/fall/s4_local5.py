"""v5 local work: G-view roll and grade; ROOM closed-eye plates (head-only patches from H on the corrected plates); wet squeeze patch. Run with lab/draw-test/.venv/bin/python."""
import os, sys, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
R = lambda x: cv2.imread(os.path.join(n.UP, x + '.png'))
# G-view: whole plate rolled 3 degrees; 1.09 keeps the corners filled
r = f.up('V4-G-view', 'N4-G-view-raw'); M = cv2.getRotationMatrix2D((702, 1248), -3, 1.09); r = cv2.warpAffine(r, M, (1404, 2496), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
g = n.grade(r, [(760, 1720, 700, 520, .9), (260, 860, 340, 380, 1.0)], gain=(.80, .62, .64), lift=(20, 12, 12), warm=(.93, .95, .98)); print('G-view', n.stats(g)); n.save('N4-G-view', g)
# ROOM eyes
for t in ('day', 'night'):
    a, h = R('N4-01-' + t).astype(np.float32), R('N4-01H-' + t).astype(np.float32); d = (np.abs(a - h).sum(2) > 12).astype(np.uint8); ys, xs = np.nonzero(d); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max(); print(t, 'eyes box', x0, y0, x1, y1)
    k = np.zeros(a.shape[:2], np.float32); k[max(y0 - 12, 0):y1 + 12, max(x0 - 12, 0):x1 + 12] = 1; k = cv2.GaussianBlur(k, (0, 0), 5)[..., None]; n.save('N4-01-closed-' + t, a * (1 - k) + h * k)
# wet squeeze on the last "bai": blink-wet, lash line thicker, small creases at the outer corners, brows and everything else PEAK
O = os.path.join(n.PRJ, 'video-lip/mouths/N4-PEAK'); X, Y, W = json.load(open(os.path.join(O, 'box.json')))['box']; b = cv2.imread(os.path.join(O, 'blink-wet.png'), cv2.IMREAD_UNCHANGED).astype(np.float32); P = R('N4-PEAK').astype(np.float32)[Y:Y + W, X:X + W]
c = P * (1 - b[..., 3:] / 255) + b[..., :3] * (b[..., 3:] / 255); dark = (c.mean(2) < 70).astype(np.uint8); e = np.zeros((W, W), np.uint8)
for (x, y, ax, ay, an) in ((110, 163, 50, 15, -14), (260, 133, 44, 11, -8)): cv2.ellipse(e, (x, y), (ax, ay), an, 0, 360, 1, -1)
lash = dark * e; L = c.copy(); L[lash > 0] = (24, 20, 28)
ink = (52, 62, 110)
for p in (((64, 167), (40, 158)), ((64, 173), (38, 178)), ((300, 127), (320, 116)), ((302, 133), (322, 135))): cv2.line(L, p[0], p[1], ink, 2, cv2.LINE_AA)
a = np.maximum(b[..., 3] / 255, (np.abs(L - c).sum(2) > 3).astype(np.float32)); a = cv2.GaussianBlur(a, (0, 0), .8); cv2.imwrite(os.path.join(O, 'squeeze-wet.png'), np.dstack([L, a * 255]).astype(np.uint8))
cv2.imwrite('/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/6b25c401-9bef-4966-b65c-4a2442da5b40/scratchpad/sq.jpg', np.hstack([P, c, P * (1 - a[..., None]) + L * a[..., None]]).astype(np.uint8))
