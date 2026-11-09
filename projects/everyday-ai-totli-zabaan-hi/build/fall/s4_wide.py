"""N4-12 WIDE from S3-07b (copy, the original is untouched): wet patch and phone out, glass inside dry, one empty pocket, hall dark with the lamp wedge, mouth to a small closed line, night grade.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/s4_wide.py"""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n
a = cv2.imread(os.path.join(n.UP, 'S3-07b.png'))
# phone off the side table
k = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(k, [np.int32([(400, 1160), (540, 1178), (540, 1225), (400, 1212)])], 255); a = cv2.inpaint(a, k, 7, cv2.INPAINT_TELEA)
# wet patch: low-frequency colour back to the blanket, folds kept
box = (985, 1650, 1300, 1810); x0, y0, x1, y1 = box; f = a[y0:y1, x0:x1].astype(np.float32)
hsv = cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_BGR2HSV).astype(np.float32); ref = np.percentile(f.reshape(-1, 3), 80, axis=0)
st = (f.sum(2) < ref.sum() * .78).astype(np.float32); st = cv2.morphologyEx(st, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); st = cv2.GaussianBlur(cv2.dilate(st, np.ones((15, 15), np.uint8)), (0, 0), 9)
low = cv2.GaussianBlur(f, (0, 0), 16); gain = ref / np.maximum(low, 1); r = np.clip(f * gain, 0, 255)
a[y0:y1, x0:x1] = (f * (1 - st[..., None]) + r * st[..., None]).astype(np.uint8)
# glass inside, dry steel
in_ = np.zeros(a.shape[:2], np.float32); cv2.ellipse(in_, (838, 1680), (50, 16), 0, 0, 360, 1, -1, cv2.LINE_AA); in_ = cv2.GaussianBlur(in_, (0, 0), 1.2)[..., None]
y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32); w = 74 + 58 * np.sin(np.pi * np.clip((x - 790) / 96, 0, 1)) ** 2
a = (a * (1 - in_) + np.dstack([w * 1.02, w * .98, w * .96]) * in_).astype(np.uint8)
# empty pocket
a = n.pocket(a, *(int(v) for v in os.environ.get('POCKET', '876,1928,13,9').split(',')), -20)
# mouth: downturned line out, small closed line in
m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(238, 1314), (238, 1294), (292, 1262), (297, 1290), (272, 1316)])], 255); b = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)
cv2.line(b, (262, 1292), (283, 1283), (45, 55, 120), 2, cv2.LINE_AA); b = cv2.GaussianBlur(b, (0, 0), .7); mm = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32) / 255, (0, 0), 1.5)[..., None]; a = (a * (1 - mm) + b * mm).astype(np.uint8)
# night
g = n.grade(a, [(345, 1010, 400, 450, 1.0)], extra=[(170, 1290, 260, 260, .55)])
hall = n.poly(a.shape, [(975, 470), (1307, 470), (1307, 1420), (975, 1420)], 3)[..., None] * (1 - np.clip((np.arange(a.shape[0], dtype=np.float32) - 1260) / 110, 0, 1))[:, None, None]
dark = a.astype(np.float32) * np.float32((.2, .13, .14)) + np.float32((30, 19, 19)); g = g * (1 - hall) + dark * hall
fl = n.poly(a.shape, [(1040, 1360), (1404, 1380), (1404, 1570), (980, 1500)], 40)[..., None] * .55; g = g * (1 - fl) + g * np.float32((.86, .72, .72)) * fl
wd = n.poly(a.shape, [(1000, 1330), (1270, 1335), (1300, 1190), (1160, 1165)], 16)[..., None]; fade = np.clip((np.arange(a.shape[0], dtype=np.float32) - 1150) / 175, 0, 1)[:, None, None] ** 1.3 * .8
g = g * (1 - wd * fade) + (a.astype(np.float32) * np.float32((.42, .62, .86)) + np.float32((8, 14, 24))) * wd * fade
print(n.stats(g)); n.save('N4-12-wide', g)
