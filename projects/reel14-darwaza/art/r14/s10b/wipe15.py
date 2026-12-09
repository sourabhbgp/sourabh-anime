"""S10-15 rebuilt on the v3 arm layout: zone paste of her arms/pallu/cloth from a v3 edit onto a plate, his face locked
except where the cloth (pink) and her wiping hand cover it. usage: wipe15.py plate.png edit.png out.png"""
import sys, cv2, numpy as np
from PIL import Image, ImageDraw
plate, edit, out = sys.argv[1:4]
B = cv2.imread(plate).astype(np.float32); E = cv2.imread(edit).astype(np.float32)
H, W = B.shape[:2]
def poly(pts):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return np.array(m) > 127
Z = poly([(0,660),(300,660),(380,690),(520,690),(570,600),(760,600),(880,740),(880,920),(600,960),(450,1100),(330,1250),(300,1330),(0,1330)])
face = poly([(570,600),(800,560),(800,840),(660,840),(625,750),(600,690)])        # his face interior + jaw
eyes = np.zeros((H, W), bool); eyes[540:636, 604:800] = True
el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))
bg = (~cv2.dilate(Z.astype(np.uint8), el(30)).astype(bool)).astype(np.uint8)
M = np.eye(2, 3, dtype=np.float32)
_, M = cv2.findTransformECC(cv2.cvtColor(B, cv2.COLOR_BGR2GRAY), cv2.cvtColor(E, cv2.COLOR_BGR2GRAY), M, cv2.MOTION_AFFINE,
                            (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), bg, 5)
E = cv2.warpAffine(E, M, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
b, g, r = E[..., 0], E[..., 1], E[..., 2]
pink = (r - g > 35) & (b - g > -12) & (r > 120)                                     # the pallu cloth
pink = cv2.morphologyEx(pink.astype(np.uint8), cv2.MORPH_OPEN, el(2))
n, lab, st, _ = cv2.connectedComponentsWithStats(pink)
cloth = np.zeros((H, W), np.uint8)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 300: cloth[lab == i] = 1
hand = cv2.dilate(cloth, el(38)).astype(bool)                                     # the fingers around the cloth
d = cv2.GaussianBlur(np.abs(E - B).mean(2), (0, 0), 1.5)
m = ((d > 12) & Z).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, el(8))
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(m, cs, -1, 1, -1)
m = m.astype(bool) & Z & ~eyes
m = cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8), el(3)).astype(np.float32), (0, 0), 2.0) * (Z & ~eyes)
o = B * (1 - m[..., None]) + E * m[..., None]
cv2.imwrite(out, np.clip(o + .5, 0, 255).astype(np.uint8)); cv2.imwrite(out.replace('.png', '-mask.png'), (m * 255).astype(np.uint8))
print(out, 'shift', np.round(M[:, 2], 2).tolist(), 'mask px', int((m > .5).sum()))
