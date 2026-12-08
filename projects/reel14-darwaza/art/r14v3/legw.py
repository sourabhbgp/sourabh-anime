"""Width of the jeans (dark-blue pixels) per row: run lengths of the near leg (leftmost run). usage: legw.py img"""
import sys, numpy as np, cv2, scipy.ndimage as nd
I = cv2.imread(sys.argv[1]).astype(int); b, g, r = I[..., 0], I[..., 1], I[..., 2]
m = (b > r + 8) & (b < 160) & (r < 90)
m = nd.binary_opening(nd.binary_closing(m, iterations=4), iterations=2)
for y in [100, 300, 500, 700, 800, 860, 900]:
    row = m[y]; lab, n = nd.label(row)
    runs = [(int(np.nonzero(lab == i)[0].min()), int(np.nonzero(lab == i)[0].max())) for i in range(1, n + 1)]
    runs = [(a, c, c - a + 1) for a, c in runs if c - a > 20]
    print(y, runs)
