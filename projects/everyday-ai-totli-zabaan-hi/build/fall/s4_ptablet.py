"""P-tablet hand layer: V1 aligned to PEAK-dry on the face and room (ECC), only hand and forearm kept. Writes video-lip/mouths/N4-PEAK/hand.png (full-frame RGBA) and N4-PEAK-tablet.png. Diff outside the hand box is zero by construction. Run with lab/draw-test/.venv/bin/python."""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
D = cv2.imread(os.path.join(n.UP, 'N4-PEAK-dry.png')); v = f.up('V1-P-tablet', 'N4-P-tablet-raw')
k = np.full(D.shape[:2], 255, np.uint8); cv2.fillPoly(k, [np.int32([(690, 1120), (1140, 1120), (1404, 1400), (1404, 1800), (690, 1600)])], 0)
w = np.eye(2, 3, dtype=np.float32); g0, g1 = [cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32) for a in (D, v)]
cv2.findTransformECC(g0, g1, w, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_COUNT + cv2.TERM_CRITERIA_EPS, 200, 1e-6), k, 5); print(w.round(3))
a = cv2.warpAffine(v, w, (D.shape[1], D.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
d = (np.abs(a.astype(np.int16) - D).sum(2) > 45).astype(np.uint8); d[:1150] = 0; d[:, :715] = 0; d[1760:] = 0
d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
c, l, st, _ = cv2.connectedComponentsWithStats(d, 8); i = 1 + int(st[1:, 4].argmax()); d = (l == i).astype(np.uint8); print(st[i])
inv = 1 - d; c, l, st, _ = cv2.connectedComponentsWithStats(inv, 4)
for j in range(1, c):
    if st[j, 4] < 5000: d[l == j] = 1
al = cv2.GaussianBlur(cv2.dilate(d, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.6)
cv2.imwrite(os.path.join(n.PRJ, 'video-lip/mouths/N4-PEAK/hand.png'), np.dstack([a, al * 255]).astype(np.uint8))
o = D * (1 - al[..., None]) + a * al[..., None]; n.save('N4-PEAK-tablet', o); ys, xs = np.nonzero(np.abs(o - D).sum(2) > 3); print('diff box', xs.min(), ys.min(), xs.max(), ys.max())
