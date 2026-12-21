"""Addendum (blind read): in S2-H-down3-r1 (scene 12.95 to 13.20) the rug's border is drawn across his forearm
(2x x 628 to 712, y 1858 to 1916). Video-only fix: right of his forearm's left edge that part is refilled with his own
skin (each row from the clean skin just right of the band) and the edge is drawn on in the outline's own ink. Writes clean-r2/H-down3.png."""
import os, numpy as np, cv2
OUT = 'video/s2v5/work/clean-r2'; p = f'{OUT}/H-down3.png'; assert not os.path.exists(p), 'never overwrite: ' + p
A = cv2.imread('board/frames/S2-H-down3-r1.png'); R = A.astype(np.float32).copy()
# his forearm's left edge runs (628,1860) to (697,1913) through the band; left of it the rug and his knee are right
# (they are behind / in front of the arm as drawn), right of it up to the band's end (x 712) must be skin
edge = [(628, 1858), (697, 1914)]
reg = np.zeros(A.shape[:2], np.uint8); cv2.fillPoly(reg, [np.array([(624, 1846), (713, 1846), (713, 1916), edge[1], edge[0]], np.int32)], 1)   # from 1846: the band's soft halo above it too
# inpaint from his skin round it; the rug left of the edge is first painted skin in the source copy so it cannot bleed in
T = A.copy(); left = np.zeros_like(reg); cv2.fillPoly(left, [np.array([(560, 1858), edge[0], edge[1], (560, 1914)], np.int32)], 1)
T[left > 0] = A[1850, 680]
sh = cv2.cvtColor(T, cv2.COLOR_BGR2HSV)[..., 2] < 150                 # shawl edge, crease ink next to the patch: no sources
nb = np.zeros_like(reg); nb[1836:1930, 600:735] = 1
T[(sh & (nb > 0)) & (cv2.dilate(reg, np.ones((15, 15), np.uint8)) > 0) & (reg == 0)] = A[1850, 680]
I = cv2.inpaint(T, cv2.dilate(reg, np.ones((3, 3), np.uint8)), 9, cv2.INPAINT_TELEA).astype(np.float32)
R[reg > 0] = I[reg > 0]
line = np.zeros(A.shape[:2], np.uint8); cv2.line(line, edge[0], edge[1], 1, 2, cv2.LINE_AA)
ink = np.percentile(A[1900:1930, 640:720].reshape(-1, 3), 1, axis=0).astype(np.float32)   # the darkest outline ink nearby
lm = cv2.GaussianBlur(line.astype(np.float32), (3, 3), 0.7)[..., None]
R = R * (1 - lm) + ink * lm
m = cv2.GaussianBlur(np.maximum(reg, line).astype(np.float32), (5, 5), 1.0)[..., None]
R = A * (1 - m) + R * m
ch = np.abs(R - A).max(2) > 0.5
print('changed px', int(ch.sum()), 'outside the forearm box', int((ch & (cv2.dilate(np.maximum(reg, line), np.ones((5, 5), np.uint8)) == 0)).sum()))
cv2.imwrite(p, np.clip(R, 0, 255).round().astype(np.uint8))
S = '/private/tmp/claude-501/s/288128951678/scratchpad/'
cv2.imwrite(S + 'd3fix.jpg', cv2.resize(np.hstack([A[1820:1960, 570:780], np.clip(R, 0, 255).astype(np.uint8)[1820:1960, 570:780]]), None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC))
