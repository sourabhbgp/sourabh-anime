"""N4-02 dusk insert, all local, Scene 3 files only read. Adapter-in = bottom window of S3-05-plate-tall (x4 up); S3-05b, S3-05c single outlet, charger body over it with its cable hanging as in Plate-night, plug light dark. Dusk grade between day and night. Also N4-15 HER DOOR crop of O-night. Run with lab/draw-test/.venv/bin/python."""
import os, sys, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
def dusk(a): return n.grade(a, [(1404, 0, 1100, 1300, .25)], gain=(.86, .70, .70), lift=(14, 6, 6), warm=(.93, .96, 1.0))
FP = (232, 205, 188)
def plate_erase(a, pts):
    m = np.zeros(a.shape[:2], np.uint8)
    for p in pts: cv2.ellipse(m, p[:2], p[2:4], 0, 0, 360, 255, -1)
    return cv2.inpaint(a, m, 7, cv2.INPAINT_TELEA)
# adapter in
t = cv2.imread(os.path.join(n.PRJ, 'board/ekonte/S3-05-plate-tall.png')); x0, y0, W, H = 170, 398, 640, 1138; c = t[y0:y0 + H, x0:x0 + W]; s = os.path.join(f.T, 'adapter.png'); u = s[:-4] + '-x4.png'; cv2.imwrite(s, c)
subprocess.run(['./realesrgan-ncnn-vulkan', '-i', s, '-o', u, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
A = cv2.resize(cv2.imread(u), (1404, 2496), interpolation=cv2.INTER_AREA); n.save('N4-02-adapter', dusk(A))
# S3-05b: one outlet, two holes centred, adapter light dark
b = cv2.imread(os.path.join(n.UP, 'S3-05b.png'))
b = plate_erase(b, [(1024, 901, 24, 24), (1099, 901, 24, 24), (1060, 977, 18, 34), (1016, 1050, 34, 26), (1098, 1050, 34, 26)])
for x in (1020, 1095): cv2.ellipse(b, (x, 965), (15, 18), 0, 0, 360, (30, 26, 34), -1, cv2.LINE_AA)
LB = eval(os.environ.get('LB', '(928, 1487, 14)')); LC = eval(os.environ.get('LC', '(945, 1764, 15)'))
def dot(a, x, y, r):
    cv2.circle(a, (x, y), r, (96, 100, 108), -1, cv2.LINE_AA); cv2.circle(a, (x, y), r, (48, 46, 52), 2, cv2.LINE_AA); return a
n.save('N4-02-out', dusk(dot(b, *LB)))
# S3-05c: holes out, charger turned over and centred on the plate, cable hanging
c = cv2.imread(os.path.join(n.UP, 'S3-05c.png'))
body = c[835:980, 985:1145].copy(); stub = c[780:840, 1040:1100].copy()
m = np.zeros(c.shape[:2], np.uint8); m[0:845, 1034:1110] = 255; m[825:985, 975:1155] = 255; cv2.rectangle(m, (1020, 990), (1100, 1100), 255, -1); cv2.rectangle(m, (975, 1055), (1125, 1105), 255, -1)
big = cv2.inpaint(cv2.resize(c, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.resize(m, None, fx=.25, fy=.25, interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA); big = cv2.resize(big, (c.shape[1], c.shape[0]), interpolation=cv2.INTER_CUBIC)
mm = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 3)[..., None]; c = (c * (1 - mm) + big * mm).astype(np.uint8)
# plate inner line and edge back across the patches
cv2.line(c, (927, 808), (1174, 808), (150, 120, 110), 2, cv2.LINE_AA); cv2.line(c, (900, 745), (1215, 745), (40, 34, 40), 5, cv2.LINE_AA); cv2.line(c, (927, 1138), (1174, 1138), (150, 120, 110), 2, cv2.LINE_AA)
X, Y = 985, 900; sh = c.astype(np.float32); sm = np.zeros(c.shape[:2], np.float32); cv2.rectangle(sm, (X + 6, Y + 14), (X + 166, Y + 160), 1, -1); sm = cv2.GaussianBlur(sm, (0, 0), 12)[..., None] * .35; c = (sh * (1 - sm) + sh * .72 * sm).astype(np.uint8)
bm = np.zeros((145, 160), np.uint8); cv2.rectangle(bm, (28, 22), (130, 118), 255, 56, cv2.LINE_8); bm[22:118, 28:130] = 255; bm = cv2.GaussianBlur(bm, (0, 0), 1)[..., None] / 255.; roi = c[Y:Y + 145, X:X + 160].astype(np.float32); c[Y:Y + 145, X:X + 160] = (roi * (1 - bm) + body[::-1] * bm).astype(np.uint8)
sm2 = np.zeros((60, 60), np.uint8); sm2[:, 8:52] = 255; sm2 = sm2[..., None] / 255.; roi = c[Y + 145:Y + 205, X + 50:X + 110].astype(np.float32); c[Y + 145:Y + 205, X + 50:X + 110] = (roi * (1 - sm2) + stub[::-1] * sm2).astype(np.uint8)
p = np.float32([(1065, Y + 205), (1068, Y + 300), (1085, Y + 400), (1120, Y + 500), (1110, Y + 590), (1082, Y + 660)]); tt = np.linspace(0, 5, 80); xs = np.interp(tt, range(6), p[:, 0]); ys = np.interp(tt, range(6), p[:, 1]); q = np.int32(np.stack([xs, ys], 1))
cv2.polylines(c, [q], False, (40, 36, 42), 22, cv2.LINE_AA); cv2.polylines(c, [q], False, (190, 212, 232), 15, cv2.LINE_AA)
cv2.rectangle(c, (1058, Y + 660), (1106, Y + 720), (40, 36, 42), -1, cv2.LINE_AA); cv2.rectangle(c, (1063, Y + 664), (1101, Y + 716), (190, 212, 232), -1, cv2.LINE_AA)
n.save('N4-02-charger', dusk(dot(c, *LC)))
# HER DOOR: O-night crop. Halo strip off the wall, frame top and left redrawn solid, the blue on the room floor warmed; hall stays dark with its wedge
o = cv2.resize(cv2.imread(os.path.join(n.UP, 'N4-04-O-night.png'))[0:1546, 534:1404], (1404, 2496), interpolation=cv2.INTER_CUBIC)
m = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(590, 40), (1190, 0), (1190, 100), (650, 120), (650, 1700), (616, 1700), (616, 1180), (590, 1180)])], 255); w = cv2.inpaint(cv2.resize(o, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.resize(m, None, fx=.25, fy=.25, interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA); w = cv2.resize(w, (1404, 2496), interpolation=cv2.INTER_CUBIC)
mm = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 4)[..., None]; o = o * (1 - mm) + w * mm
fr = n.poly(o.shape, [(636, 108), (1190, 90), (1190, 168), (730, 180), (730, 1668), (636, 1672)], 1)[..., None]; col = np.float32((45, 66, 112)); tex = o.mean(2, keepdims=True) / max(o[300:1500, 660:720].mean(), 1); o = o * (1 - fr) + col * np.clip(tex, .85, 1.2) * fr
cv2.line(o, (636, 108), (1190, 90), (28, 24, 30), 4, cv2.LINE_AA); cv2.line(o, (636, 108), (636, 1672), (28, 24, 30), 4, cv2.LINE_AA); cv2.line(o, (730, 180), (730, 1668), (28, 24, 30), 3, cv2.LINE_AA); cv2.line(o, (730, 180), (1190, 168), (28, 24, 30), 3, cv2.LINE_AA)
fl = n.poly(o.shape, [(628, 1680), (1188, 1668), (1188, 1990), (1404, 1890), (1404, 2262), (780, 2262), (640, 2010)], 10)[..., None]
lum = o.mean(2, keepdims=True); ref = np.median(o[2000:2200, 300:560].reshape(-1, 3), axis=0); lb = cv2.GaussianBlur(lum, (0, 0), 60)[..., None]; warm = ref * np.clip(lum / np.maximum(lb, 1), .75, 1.25); o = o * (1 - fl) + warm * fl
z = np.zeros(o.shape[:2], np.uint8); z[1175:2275, 560:800] = 1; z[:1672, 636:] = 0; bl = ((o[..., 0] > o[..., 2] - 6) & (z > 0)).astype(np.uint8); bl = cv2.dilate(bl, np.ones((9, 9), np.uint8)) * z
o = cv2.inpaint(np.clip(o, 0, 255).astype(np.uint8), bl, 9, cv2.INPAINT_TELEA).astype(np.float32)
print('door', n.stats(o)); n.save('N4-15-door', o)
