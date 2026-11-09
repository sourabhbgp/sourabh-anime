"""H-door after F1: bindi black; local mouth set for "Be.." (closed = plate, slight, open) at video-lip/mouths/N4-H-door. H-rail local blink at video-lip/blinks/N4-H-rail. Run with lab/draw-test/.venv/bin/python."""
import os, sys, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n
P = os.path.join(n.UP, 'N4-H-door.png'); a = n.bindi(cv2.imread(P), 336, 1147, 16); n.save('N4-H-door', a.astype(np.float32))
X, Y, W = 330, 1290, 120; D = os.path.join(n.PRJ, 'video-lip/mouths/N4-H-door'); os.makedirs(D, exist_ok=True); c = a[Y:Y + W, X:X + W].astype(np.float32); H = W
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); gx = xx + X; gy = yy + Y
line = np.interp(gx[0], [368, 395, 417], [1361, 1350, 1344])[None, :]
strip = [c.copy()]
for name, Dm in (('slight', 5.), ('open', 11.)):
    d = Dm * np.clip((gx - 368) / 49, 0, 1); w = np.clip(1 - (gy - line) / 52, 0, 1) * (gy >= line); my = (yy - d * w).astype(np.float32); o = np.clip(cv2.remap(c, xx, my, cv2.INTER_LINEAR), 0, 255)
    gap = ((gy >= line - 1) & (gy < line + d) & (gx < 419)).astype(np.float32); gap = cv2.GaussianBlur(gap, (0, 0), .7)[..., None]; o = o * (1 - gap) + np.float32((30, 24, 66)) * gap
    al = n.poly((H, W), [(x - X, y - Y) for x, y in [(362, 1340), (424, 1336), (428, 1400), (362, 1400)]], 3); cv2.imwrite(os.path.join(D, name + '.png'), np.dstack([o, al * 255]).astype(np.uint8)); strip.append(c * (1 - al[..., None]) + o * al[..., None])
cv2.imwrite(os.path.join(D, 'closed.png'), np.dstack([c, np.zeros((H, W), np.float32)]).astype(np.uint8))
json.dump({'panel': 'N4-H-door.png', 'box': [X, Y, W], 'states': ['closed', 'slight', 'open']}, open(os.path.join(D, 'box.json'), 'w'), indent=1); cv2.imwrite(os.path.join(D, 'check.png'), cv2.resize(np.hstack(strip).astype(np.uint8), None, fx=2, fy=2))
# H-rail blink: lids over both eyes in skin, one lash line
r = cv2.imread(os.path.join(n.UP, 'N4-H-rail.png')); B = os.path.join(n.PRJ, 'video-lip/blinks/N4-H-rail'); os.makedirs(B, exist_ok=True); X2, Y2, W2 = 240, 1290, 200; c2 = r[Y2:Y2 + W2, X2:X2 + W2].copy(); al = np.zeros((W2, W2), np.float32)
for (x, y, ax, ay, an, sx, sy) in eval(os.environ.get('EY', '((292, 1357, 40, 20, 14, 292, 1392), (386, 1376, 30, 17, 14, 386, 1408))')):
    col = r[sy, sx].tolist(); cv2.ellipse(c2, (x - X2, y - Y2), (ax, ay), an, 0, 360, col, -1, cv2.LINE_AA); cv2.ellipse(al, (x - X2, y - Y2), (ax + 2, ay + 2), an, 0, 360, 1, -1, cv2.LINE_AA)
    cv2.ellipse(c2, (x - X2, y - Y2 - 6), (ax, ay), an, 18, 162, (28, 24, 30), 4, cv2.LINE_AA)
al = cv2.GaussianBlur(al, (0, 0), 2); cv2.imwrite(os.path.join(B, 'closed.png'), np.dstack([c2, al * 255]).astype(np.uint8)); json.dump({'panel': 'N4-H-rail.png', 'box': [X2, Y2, W2]}, open(os.path.join(B, 'box.json'), 'w'))
chk = r.copy(); chk[Y2:Y2 + W2, X2:X2 + W2] = (r[Y2:Y2 + W2, X2:X2 + W2] * (1 - al[..., None]) + c2 * al[..., None]).astype(np.uint8); cv2.imwrite(os.path.join(B, 'check.png'), chk[1180:1560, 120:520])
