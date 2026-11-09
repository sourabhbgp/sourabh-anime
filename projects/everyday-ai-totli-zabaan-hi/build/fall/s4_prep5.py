"""Scene 4 v5 upload files (section 9) in board/chatgpt/s4/up/. Run with lab/draw-test/.venv/bin/python."""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n
O = os.path.join(n.PRJ, 'board/chatgpt/s4/up'); R = lambda f: cv2.imread(os.path.join(n.UP, f + '.png')); GREY = np.float32((128, 128, 128))
HEAD = [(0, 930), (120, 925), (230, 960), (300, 1050), (345, 1180), (350, 1330), (335, 1450), (300, 1530), (0, 1530)]
NECK = HEAD[:-2] + [(345, 1560), (410, 1640), (0, 1640)]
cb, ca = R('N4-11-C-B-raw').astype(np.float32), R('N4-11-C-A-raw').astype(np.float32)
HANDP = [(770, 1270), (800, 1225), (1010, 1215), (1135, 1285), (1404, 1540), (1404, 1700), (1240, 1570), (1010, 1500), (880, 1400), (790, 1335)]
m = (n.poly(cb.shape, HANDP) > 0)[..., None]
cv2.imwrite(os.path.join(O, 'hand-cb.png'), np.where(m, cb, GREY).astype(np.uint8))
g = R('N4-02-M-glass'); g[n.poly(g.shape, HEAD) > 0] = 128; cv2.imwrite(os.path.join(O, 'head-mask-glass.png'), g)
s = R('N4-08-M-strain'); r = s.copy(); r[n.poly(s.shape, NECK) > 0] = 128; cv2.imwrite(os.path.join(O, 'head-mask-rail.png'), r); cv2.imwrite(os.path.join(O, 'head-mask-door.png'), r)
t = R('N4-03-T-dry'); cv2.imwrite(os.path.join(O, 'strip.png'), t[1300:2050, 500:1404])
cv2.imwrite(os.path.join(O, 'tray-blanket.png'), s[1600:2496, 0:1404])
# H-start: M-glass head over M-strain, fist kept
z = n.poly(s.shape, NECK, 5)[..., None]; n.save('N4-H-start', s * (1 - z) + R('N4-02-M-glass') * z)
