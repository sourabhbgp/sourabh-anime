"""The table edge and rug where his resting hand lay in M0, without the hand (M0 coordinates, ungraded).
Hand = a polygon traced on M0. Rug rows above the table edge from e-nohand (its rug rows match M0; its table edge
does not); the table's far edge rows copied from M0 just left of the hand; the table top below = a plane fitted to
M0's own table colour around it. Saved: cleanpatch.png, layers/mask-cleanpatch.png"""
import numpy as np, cv2
from comp import load, save
M = load('M0.png'); NH = load('e-nohand.al.png'); H, W = M.shape[:2]
poly = np.array([(222.5, 997.5), (227.5, 985), (238, 969), (254, 961), (284, 955), (303, 944), (318, 935), (336, 935),
                 (349, 944), (349, 954), (319, 977), (315, 994), (305, 1008), (300, 1020), (225, 1020), (218, 1005)], np.float32)
hand = np.zeros((H, W), np.uint8)
cv2.fillPoly(hand, [np.round(poly * 4).astype(np.int32)], 1, shift=2)
hand = cv2.dilate(hand, np.ones((5, 5), np.uint8))
hand_full = hand.copy()
ell = np.zeros((H * 4, W * 4), np.uint8); cv2.ellipse(ell, (282 * 4, 1072 * 4), (102 * 4, 62 * 4), 0, 0, 360, 1, -1)
hand = hand * (1 - cv2.resize(ell, (W, H), interpolation=cv2.INTER_NEAREST))
yy, xx = np.mgrid[0:H, 0:W]
P = M.copy()
EDGE0, EDGE1 = 979, 987
r = (hand > 0) & (yy < EDGE0); P[r] = NH[r]
for y in range(EDGE0, EDGE1):
    row = hand[y] > 0; P[y, row] = M[y, 203:214].mean(axis=0)
# table plane from M0's table pixels near the hand
TAB = np.array([158, 75, 34], np.float32)
sel = (np.sqrt(((M - TAB) ** 2).sum(-1)) < 45) & (yy >= EDGE1) & (yy < 1040) & (xx > 195) & (xx < 340) & (hand == 0)
A = np.stack([xx[sel], yy[sel], np.ones(sel.sum())], 1).astype(np.float64)
coef = [np.linalg.lstsq(A, M[..., c][sel], rcond=None)[0] for c in range(3)]
t = (hand > 0) & (yy >= EDGE1)
for c in range(3):
    P[..., c][t] = coef[c][0] * xx[t] + coef[c][1] * yy[t] + coef[c][2]
m = cv2.GaussianBlur(hand.astype(np.float32), (9, 9), 2.2) * (cv2.dilate(hand, np.ones((5, 5), np.uint8)) > 0)
# the bare table (no plate) with no fingertips either: used where the pushed plate leaves the table
TB = load('layers/plate-room-table-bare-e1.png')[..., :3]
t2 = (hand_full > 0) & (yy >= EDGE1)
r2 = (hand_full > 0) & (yy < EDGE1)
TB[r2] = P[r2]
TB = cv2.inpaint(np.clip(TB, 0, 255).astype(np.uint8), (t2 * 255).astype(np.uint8), 7, cv2.INPAINT_TELEA).astype(np.float32)
save(TB, 'tablebare-clean.png')
save(P, 'cleanpatch.png'); save(m * 255, 'layers/mask-cleanpatch.png')
print('table points', sel.sum())
