"""Smile test: C-I's mouth on PEAK through the lips mask at 55%, chin and jaw stay PEAK. Writes video-lip/mouths/N4-PEAK/smile.png and smile-lids.png (C-I's lower lids, eye boxes, 50%) and N4-PEAK-smile. Run with lab/draw-test/.venv/bin/python."""
import os, sys, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n
O = os.path.join(n.PRJ, 'video-lip/mouths/N4-PEAK'); X, Y, W = json.load(open(os.path.join(O, 'box.json')))['box']
P = cv2.imread(os.path.join(n.UP, 'N4-PEAK.png')).astype(np.float32)[Y:Y + W, X:X + W]; C = cv2.imread(os.path.join(n.UP, 'N4-11-C-I.png')).astype(np.float32)[Y:Y + W, X:X + W]
lips = np.zeros((W, W), np.float32); cv2.ellipse(lips, (690 - X, 1222 - Y), (112, 58), -10, 0, 360, 1, -1, cv2.LINE_AA); lips = cv2.GaussianBlur(lips, (0, 0), 6); lips[1290 - Y:] = 0
a = float(os.environ.get('SM', .55)) * lips
cv2.imwrite(os.path.join(O, 'smile.png'), np.dstack([C, a * 255]).astype(np.uint8)); s = P * (1 - a[..., None]) + C * a[..., None]
lid = np.zeros((W, W), np.float32)
for c, ax, ang in (((600 - X, 1128 - Y), (84, 24), -8), ((770 - X, 1098 - Y), (70, 22), -6)): cv2.ellipse(lid, c, ax, ang, 0, 360, 1, -1, cv2.LINE_AA)
b = cv2.GaussianBlur(lid, (0, 0), 6) * .5; cv2.imwrite(os.path.join(O, 'smile-lids.png'), np.dstack([C, b * 255]).astype(np.uint8)); t = s * (1 - b[..., None]) + C * b[..., None]
F = cv2.imread(os.path.join(n.UP, 'N4-PEAK.png')).astype(np.float32); F[Y:Y + W, X:X + W] = t; n.save('N4-PEAK-smile', F)
cv2.imwrite('/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/6b25c401-9bef-4966-b65c-4a2442da5b40/scratchpad/sm.jpg', np.hstack([P, s, t, C]).astype(np.uint8))
