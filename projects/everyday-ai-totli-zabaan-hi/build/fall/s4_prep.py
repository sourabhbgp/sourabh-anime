"""Scene 4 step 0 (DIRECTOR-S4.md section 9): local upload files in board/chatgpt/s4/up/. Reads Scene 1 to 3 frames, writes nothing but new files.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/s4_prep.py"""
import os
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); O = os.path.join(PRJ, 'board/chatgpt/s4/up')
os.makedirs(O, exist_ok=True)
rd = lambda p: cv2.imread(os.path.join(PRJ, p)); w = lambda n, a: cv2.imwrite(os.path.join(O, n), a)
GREY = (128, 128, 128)
def poly(shape, pts, feather=0):
    m = np.zeros(shape[:2], np.float32); cv2.fillPoly(m, [np.array(pts, np.int32)], 1.0)
    return cv2.GaussianBlur(m, (0, 0), feather) if feather else m
def mix(a, b, m):
    m = m[..., None]; return np.clip(a * (1 - m) + b * m + .5, 0, 255).astype(np.uint8)
def pocket(a, cx, cy, rx, ry, ang=0):
    """one empty blister pocket: foil floor, torn dark rim, crescent shadow"""
    L = a.copy()
    cv2.ellipse(L, (cx, cy), (rx, ry), ang, 0, 360, (165, 172, 180), -1, cv2.LINE_AA)
    cv2.ellipse(L, (cx, cy - ry // 3), (rx - 3, ry - 3), ang, 180, 360, (105, 112, 122), -1, cv2.LINE_AA)
    cv2.ellipse(L, (cx, cy), (rx, ry), ang, 0, 360, (45, 40, 55), 3, cv2.LINE_AA)
    return cv2.GaussianBlur(L, (0, 0), .7) * 0 + L
# heads
a = rd('board/ekonte/S2-02aL.png'); w('head-mummy.png', a[330:640, 190:450])
s = rd('board/refs/MUMMY-ILL-MASTER-faces.png')
w('cell3.png', s[10:655, 810:1200]); w('cell1.png', s[10:655, 10:400]); w('cell5.png', s[668:1315, 10:400])
# room-close: S3-10a ekonte x 75 to 300, y 300 to 520 (x3); her head masked grey
a = rd('build/up/S3-10a.png'); c = a[900:1560, 225:900].copy()
hm = poly(a.shape, [(225, 900), (360, 960), (345, 1300), (320, 1510), (225, 1560)], 0)[900:1560, 225:900]
c[hm > 0] = GREY; w('room-close.png', c)
# tray-strip
t = rd('build/up/S3-02t4.png')[1620:2235, 0:1125].copy(); t = pocket(t, 937, 239 - 0, 25, 21, -10); w('tray-strip.png', t)
# medium-base
a = rd('build/up/S3-10a.png'); b = rd('build/up/S3-01a.png')
hb = poly(a.shape, [(0, 1010), (305, 1010), (320, 1250), (300, 1460), (240, 1510), (0, 1510)], 6)
m = mix(a.astype(np.float32), b.astype(np.float32), hb)
arm = [(575, 1925), (600, 1770), (640, 1715), (800, 1690), (950, 1625), (1150, 1640), (1165, 1760), (1125, 1790), (1110, 1845), (940, 1875), (735, 1885)]
m[poly(a.shape, arm) > 0] = GREY
m[poly(a.shape, [(1143, 516), (1404, 516), (1404, 1470), (1143, 1450)]) > 0] = GREY
m = pocket(m, 1000, 2326, 26, 20, -8); w('medium-base.png', m)
# shoulder-base
a = rd('build/up/S3-20a.png'); d = rd('build/up/S3-22a.png').astype(np.float32)
d = np.clip(d * 1.5 + 12, 0, 255)
door = poly(a.shape, [(932, 375), (1275, 300), (1275, 1540), (1400, 1560), (1404, 1775), (1000, 1770), (932, 1500)], 3)
sh = mix(a.astype(np.float32), d, door)
sh[poly(a.shape, [(690, 2250), (770, 2200), (900, 2165), (1000, 2058), (1300, 2000), (1358, 2066), (1320, 2185), (1130, 2300), (1000, 2370), (935, 2496), (785, 2496), (800, 2370)]) > 0] = GREY
sh = np.roll(sh, -300, 0); sh[-300:] = GREY; w('shoulder-base.png', sh)
# plate-base (1024x1536)
p = rd('board/ekonte/S3-05-plate-tall.png')
k = np.zeros(p.shape[:2], np.uint8)
cv2.fillPoly(k, [np.array([(40, 225), (120, 228), (240, 285), (240, 335), (150, 340), (40, 305)], np.int32)], 255)
cv2.fillPoly(k, [np.array([(405, 1030), (530, 1030), (530, 1085), (405, 1085)], np.int32)], 255)
q = cv2.inpaint(p, k, 9, cv2.INPAINT_TELEA)
q[935:1070, 530:640] = p[942, 590]; cv2.rectangle(q, (541, 950), (625, 1057), (120, 130, 150), 2, cv2.LINE_AA)
wall = np.zeros(p.shape[:2], np.uint8); wall[1078:1110, 520:650] = 255; q = cv2.inpaint(q, wall, 7, cv2.INPAINT_TELEA)
w('plate-base.png', q)
# plug-tile, blanket
w('plug-tile.png', rd('board/ekonte/S3-09a.png')[540:620, 285:375])
w('blanket.png', rd('build/up/S1-03a.png')[630 * 3:725 * 3, 0:930])
# feet-layout: geometry only
L = np.full((1600, 900, 3), 255, np.uint8); ink = (30, 30, 30); pk = (170, 150, 240); T = lambda s, x, y, sc=.8: cv2.putText(L, s, (x, y), 0, sc, ink, 2, cv2.LINE_AA)
T('TOP VIEW', 30, 40); cv2.rectangle(L, (120, 80), (780, 420), pk, -1); cv2.rectangle(L, (120, 80), (780, 420), ink, 3)
cv2.rectangle(L, (260, 60), (400, 440), (120, 170, 210), -1); cv2.rectangle(L, (260, 60), (400, 440), ink, 3); T('tray', 280, 250, .7)
cv2.line(L, (330, 200), (640, 190), ink, 16); cv2.line(L, (330, 280), (640, 310), ink, 16); T('good foot', 650, 170, .7); T('dead foot', 650, 345, .7)
cv2.arrowedLine(L, (860, 500), (700, 300), (0, 0, 200), 3, tipLength=.06); T('camera', 730, 530, .7)
T('SIDE VIEW', 30, 610); cv2.line(L, (120, 900), (780, 900), ink, 4); cv2.rectangle(L, (120, 860), (780, 900), pk, -1)
cv2.polylines(L, [np.array([(320, 860), (470, 790), (640, 860), (680, 800), (700, 860)], np.int32)], False, ink, 5); T('knee', 440, 770, .7); T('heel, toes', 640, 780, .7)
cv2.rectangle(L, (260, 720), (400, 740), (120, 170, 210), -1); cv2.line(L, (330, 740), (330, 900), ink, 5); T('tray', 280, 700, .7)
cv2.line(L, (860, 620), (550, 840), (0, 0, 200), 3); T('camera 35 deg down', 560, 650, .7)
T('FRAME', 30, 1010); cv2.rectangle(L, (280, 1020), (620, 1590), pk, -1); cv2.rectangle(L, (280, 1020), (620, 1590), ink, 3); cv2.rectangle(L, (280, 1020), (620, 1062), (120, 170, 210), -1)
cv2.line(L, (360, 1480), (420, 1290), ink, 5); cv2.ellipse(L, (435, 1310), (34, 48), 25, 0, 360, ink, 4); cv2.line(L, (520, 1520), (540, 1290), ink, 5); cv2.ellipse(L, (548, 1290), (28, 46), 0, 0, 360, ink, 4)
w('feet-layout.png', L)
