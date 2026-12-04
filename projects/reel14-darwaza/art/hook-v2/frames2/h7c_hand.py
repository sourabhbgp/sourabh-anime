"""H7c: the hand (on the dark door) by a lightness key inside a box, all pieces kept, holes filled, outline grown."""
import cv2, numpy as np
w = cv2.imread('art/hook-v2/frames2/raw/H7c-warp.png'); P = cv2.imread('board/frames/S1-H7-plate.png')
L = cv2.cvtColor(w, cv2.COLOR_BGR2LAB)[..., 0].astype(int)
m = np.zeros(L.shape, np.uint8); x0, y0, x1, y1 = 0, 1330, 338, 1530
m[y0:y1, x0:x1] = (L[y0:y1, x0:x1] > 165)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [i for i in range(1, n) if st[i, 4] > 150]).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
ff = np.pad(m, 1); cv2.floodFill(ff, None, (ff.shape[1] - 1, 0), 1); m = m | (1 - ff[1:-1, 1:-1])
m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
m[:, x1:] = 0
ys, xs = np.where(m); print('hand box', xs.min(), xs.max(), ys.min(), ys.max(), 'area', int(m.sum()))
cv2.imwrite('art/hook-v2/frames2/H7c-hand-mask.png', m * 255)
a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0); a[m == 0] = 0
cv2.imwrite('art/hook-v2/frames2/H7c-hand.png', (w * a[..., None] + P * (1 - a[..., None])).round().astype(np.uint8))
