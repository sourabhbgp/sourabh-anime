"""H-door phone test: N4-10-M-call with the irises moved up and right to the door, inside each eye opening only. Writes N4-H-door. Run with lab/draw-test/.venv/bin/python."""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n
a = cv2.imread(os.path.join(n.UP, 'N4-10-M-call.png'))
E = [([(60, 1259), (92, 1226), (108, 1212), (128, 1212), (146, 1224), (124, 1240), (92, 1252)], (9, -5)), ([(198, 1196), (214, 1176), (232, 1164), (250, 1164), (262, 1174), (244, 1188), (216, 1198)], (9, -4))]
o = a.astype(np.float32)
for pts, (dx, dy) in E:
    m = n.poly(a.shape, pts); g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32); iris = ((g < 150) & (m > 0)).astype(np.float32)
    iris = cv2.morphologyEx(iris, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); sc = np.median(o[(m > 0) & (g > 170)], axis=0)
    M = np.float32([[1, 0, dx], [0, 1, dy]]); sh = cv2.warpAffine(o, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC); im = cv2.GaussianBlur(cv2.warpAffine(iris, M, (a.shape[1], a.shape[0])), (0, 0), .8) * m
    base = o * (1 - m[..., None]) + sc * m[..., None]; o = np.where(m[..., None] > 0, base * (1 - im[..., None]) + sh * im[..., None], o)
print(n.stats(o)); n.save('N4-H-door', o)
