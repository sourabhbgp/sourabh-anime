"""swing.py: the small swing on ONE locked body. From each edit only the arm zone is taken (registered on the body), everything else stays ready-src to the pixel. -> swing1-F.png, swing2-F.png (941 px)"""
import numpy as np, cv2
r = cv2.imread('ready-src.png').astype(np.float32); bg = np.median(r[:40].reshape(-1, 3), 0)
zone = np.zeros((941, 941), np.float32)                              # arms only: left of the plait and the back line, above the hip
cv2.fillPoly(zone, [np.int32([(140, 200), (478, 200), (505, 290), (520, 345), (548, 420), (552, 520), (540, 620), (140, 620)])], 1); np.save('zone.npy', zone)
for n in ('swing1', 'swing2'):
    q = cv2.resize(cv2.imread(n+'-1.png'), (941, 941), interpolation=cv2.INTER_AREA).astype(np.float32); q += bg-np.median(q[:40].reshape(-1, 3), 0)
    g = lambda x: cv2.cvtColor(x.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY); M = np.eye(2, 3, dtype=np.float32); keep = ((1-zone)*255).astype(np.uint8)
    cc, M = cv2.findTransformECC(g(r), g(q), M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), keep, 5)
    q = cv2.warpAffine(q, M, (941, 941), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    d = cv2.GaussianBlur(np.abs(q-r).max(2), (0, 0), 1.5); m = ((d > 14)*zone).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((13, 13))); k, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    m = np.isin(lab, [i for i in range(1, k) if st[i, 4] > 900]).astype(np.float32); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7))), (0, 0), 1.2)*zone
    o = r*(1-m[..., None])+q*m[..., None]; cv2.imwrite(n+'-F.png', o.clip(0, 255).astype(np.uint8)); print(n, 'ecc %.4f' % cc, 'changed outside zone', float(np.abs(o-r)[zone == 0].max()), 'scale %.3f' % M[0, 0])
