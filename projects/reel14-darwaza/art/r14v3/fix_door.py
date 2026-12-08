"""Door seen between his legs: inside a box, every pixel that is not denim, not the grey trolley and not their
outline comes from c1, the clean registered plate. usage: fix_door.py c1 frame out x0,y0,x1,y1"""
import sys, cv2, numpy as np, scipy.ndimage as nd
C1 = cv2.imread(sys.argv[1]).astype(float); F = cv2.imread(sys.argv[2]).astype(float)
x0, y0, x1, y1 = map(int, sys.argv[4].split(','))
x = F.astype(int); b, g, r = x[..., 0], x[..., 1], x[..., 2]
keep = b >= r - 12                                     # denim, its outlines and the grey trolley; wood is r >> b
keep = nd.binary_closing(keep, iterations=2); keep = nd.binary_dilation(keep, iterations=2)
reg = np.zeros(keep.shape, bool); reg[y0:y1, x0:x1] = True
m = cv2.GaussianBlur((reg & ~keep).astype(np.float32), (0, 0), 1.2) * cv2.GaussianBlur(reg.astype(np.float32), (0, 0), 5)
m = m[..., None]
out = F * (1 - m) + C1 * m
cv2.imwrite(sys.argv[3], out.round().clip(0, 255).astype(np.uint8)); print('replaced px', int((m > .5).sum()))
