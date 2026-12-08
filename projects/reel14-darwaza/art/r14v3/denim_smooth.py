"""Remove the faint printed pattern from the jeans: edge-preserving smoothing (bilateral, twice) on denim pixels only,
seams, outlines and fold shading kept. usage: denim_smooth.py in out"""
import sys, cv2, numpy as np, scipy.ndimage as nd
F = cv2.imread(sys.argv[1]); x = F.astype(int); b, g, r = x[..., 0], x[..., 1], x[..., 2]
den = (b > r + 10) & (b > 30) & (b < 175)
den = nd.binary_erosion(nd.binary_opening(den, iterations=2), iterations=2)
S = F.copy()
for _ in range(2): S = cv2.bilateralFilter(S, 9, 14, 4)
m = cv2.GaussianBlur(den.astype(np.float32), (0, 0), 1)[..., None]
out = (F * (1 - m) + S * m).round().clip(0, 255).astype(np.uint8)
cv2.imwrite(sys.argv[2], out); print('smoothed px', int(den.sum()))
