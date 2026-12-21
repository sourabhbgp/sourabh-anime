"""new rendered frames against the r3b render: identical or not. args NEW OLD a b"""
import cv2, sys, numpy as np
N, O, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); same, dif = [], []
for f in range(a, b):
    x, y = cv2.imread(f'{N}/{f:04d}.png'), cv2.imread(f'{O}/{f:04d}.png'); (same if np.array_equal(x, y) else dif).append(f)
print('identical', same); print('differ', dif)
