"""Round 2 (FIXES-S2V5-V1 B7): the thumb coming down at scene 4.85 in evening 1, built from no new art: the arm zone of
the evening 2 arm ladder (armmid2, armmid1, armlow, approved stills, same camera, pixel-registered with E1) is graded to
evening 1 and composited on E1-master. Writes video/s2v5/work/clean-r2/E1-down{1,2,3}.png (+ thumbdrop-dbg.jpg).
Patch = his arm in the ladder still, plus where the master's own resting hand lies (so it is not seen twice), grown
15 px, feathered; the grade is a 3x3 + offset colour map fitted on the unchanged pixels round the arm zone."""
import os, numpy as np, cv2
F = 'board/frames/'; OUT = 'video/s2v5/work/clean-r2'
L = lambda n: cv2.imread(F + n + '.png').astype(np.float32)
M = L('S2-E1-master'); T = L('S2-E1-turn-r1'); E2b = L('S2-E2-base'); E2t = L('S2-E2-thumb-r1')
box = np.zeros(M.shape[:2], np.uint8); box[1250:2062, 330:960] = 1
def dif(a, b, th=15):
    d = (np.abs(a - b).max(2) > th).astype(np.uint8); return cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) & box
handM = dif(M, T)                                   # the master's resting hand + the turn still's raised arm
# colour map E2 -> E1 on pixels round the arm zone that hold the same content in both evenings
ring = (cv2.dilate(box, np.ones((121, 121), np.uint8)) > 0) & (box == 0)
same = ring & (dif(E2b, E2t, 15) == 0)
X = np.c_[E2b[same], np.ones(same.sum())]; Y = M[same]
W, *_ = np.linalg.lstsq(X, Y, rcond=None)
res = np.abs(X @ W - Y); print('grade fit: median abs error per channel', np.median(res, 0).round(2), 'px', int(same.sum()))
grade = lambda im: np.clip(np.c_[im.reshape(-1, 3), np.ones(im.shape[0] * im.shape[1])] @ W, 0, 255).reshape(im.shape)
# the master's own forearm and hand (skin + its ink, the component that lies on the table), replaced by E1-turn there
hsvM = cv2.cvtColor(M.astype(np.uint8), cv2.COLOR_BGR2HSV)
skin = ((hsvM[..., 0] >= 4) & (hsvM[..., 0] <= 24) & (hsvM[..., 1] > 50) & (hsvM[..., 2] > 140)).astype(np.uint8) & handM
skin[:1680] = 0
n_, lab, st_, _ = cv2.connectedComponentsWithStats(skin, 8)
armM = np.isin(lab, [l for l in range(1, n_) if st_[l, 4] > 3000]).astype(np.uint8)
armM = cv2.morphologyEx(armM, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); armM = cv2.dilate(armM, np.ones((13, 13), np.uint8)) & box
# where E1-turn has its own raised arm, the master's forearm is covered from the ladder still instead (graded)
hsvT = cv2.cvtColor(T.astype(np.uint8), cv2.COLOR_BGR2HSV)
skT = ((hsvT[..., 0] >= 4) & (hsvT[..., 0] <= 24) & (hsvT[..., 1] > 50) & (hsvT[..., 2] > 140)).astype(np.uint8) & handM
n_, lab, st_, _ = cv2.connectedComponentsWithStats(skT, 8)
armT = np.isin(lab, [l for l in range(1, n_) if st_[l, 4] > 3000 and st_[l, 1] < 1700]).astype(np.uint8)
armT = cv2.dilate(cv2.morphologyEx(armT, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), np.ones((13, 13), np.uint8)) & box
mT = cv2.GaussianBlur((armM & (1 - armT)).astype(np.float32), (9, 9), 2)[..., None]
mX0 = cv2.GaussianBlur((armM & armT).astype(np.float32), (9, 9), 2)[..., None]
print('master forearm under the turn arm px', int((armM & armT).sum()))
# Papa's bare feet (skin in the thumb still, left of x 640, rows 1690 to 1840): never part of the boy's arm
hsv2 = cv2.cvtColor(E2t.astype(np.uint8), cv2.COLOR_BGR2HSV)
feet = ((hsv2[..., 0] >= 10) & (hsv2[..., 0] <= 20) & (hsv2[..., 1] > 50) & (hsv2[..., 2] > 205)).astype(np.uint8)
fz = np.zeros_like(feet); fz[1690:1840, 300:640] = 1; feet = cv2.dilate(feet & fz, np.ones((5, 5), np.uint8))
dbg = []
for k, n in enumerate(['S2-E2-armmid2-r1', 'S2-E2-armmid1-r1', 'S2-E2-armlow-r1'], 1):
    p = f'{OUT}/E1-down{k}.png'; assert not os.path.exists(p), 'never overwrite: ' + p
    Xi = L(n)
    hsvX = cv2.cvtColor(Xi.astype(np.uint8), cv2.COLOR_BGR2HSV)
    skX = ((hsvX[..., 0] >= 10) & (hsvX[..., 0] <= 20) & (hsvX[..., 1] > 50) & (hsvX[..., 2] > 205)).astype(np.uint8) & box   # skin: hue 11-16, value 215+ (floor 150-171, wall 200)
    skX[1868:] = 0; skX &= (1 - feet)                           # the rug starts at 1870
    n_, lab, st_, _ = cv2.connectedComponentsWithStats(skX, 8)
    uniq = dif(Xi, E2b) & dif(Xi, E2t, 15)                      # where only this still has something (its own arm)
    cnt = np.bincount(lab[uniq > 0], minlength=n_)
    armX = np.isin(lab, [l for l in range(1, n_) if cnt[l] > 800]).astype(np.uint8)
    cs, _ = cv2.findContours(armX, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); armX = np.zeros_like(armX); cv2.drawContours(armX, cs, -1, 1, -1)  # no holes (shaded skin)
    armX = cv2.dilate(armX, np.ones((7, 7), np.uint8)) | (dif(Xi, E2b) & dif(Xi, E2t, 15))   # + its ink and the moved sleeve
    trimM = ((hsvM[..., 0] >= 18) & (hsvM[..., 0] <= 34) & (hsvM[..., 1] > 150)).astype(np.uint8) & box
    trimM[:1600] = 0; trimM[1905:] = 0
    armX |= cv2.dilate(trimM & (1 - cv2.dilate(armX, np.ones((25, 25), np.uint8)) * 0) & dif(M, grade(Xi), 40), np.ones((9, 9), np.uint8))  # the master's own sleeve trim where it moved
    armX[1905:] = 0                                              # never the plate, spoon or knee of evening 2
    reg = cv2.dilate(cv2.morphologyEx(armX, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), np.ones((11, 11), np.uint8)) & box
    m = cv2.GaussianBlur(reg.astype(np.float32), (9, 9), 2)[..., None]
    gX = grade(Xi)
    base = M * (1 - mT - mX0) + T * mT + gX * mX0
    out = base * (1 - m) + gX * m
    cv2.imwrite(p, np.clip(out, 0, 255).round().astype(np.uint8))
    print(k, n, 'arm patch px', int((m > 0.5).sum()), 'master-hand px', int(armM.sum()))
    dbg.append(cv2.resize(np.clip(out, 0, 255)[1150:2250, 250:1150].astype(np.uint8), None, fx=0.45, fy=0.45))
cv2.imwrite(f'{OUT}/thumbdrop-dbg.jpg', np.hstack([cv2.resize(T[1150:2250, 250:1150].astype(np.uint8), None, fx=0.45, fy=0.45)] + dbg + [cv2.resize(M[1150:2250, 250:1150].astype(np.uint8), None, fx=0.45, fy=0.45)]))
