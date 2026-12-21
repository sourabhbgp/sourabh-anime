"""24 frames with times, phone width 270: strip.py CACHE OUT"""
import sys, cv2, numpy as np
F = [4, 14, 40, 60, 66, 80, 86, 92, 103, 114, 121, 128, 139, 155, 182, 230, 240, 252, 280, 288, 300, 325, 345, 380, 400]; F.remove(80); T = []
for f in F:
    i = cv2.resize(cv2.imread(f'{sys.argv[1]}/{f:04d}.png'), (270, 480), interpolation=cv2.INTER_AREA)
    for c, w in (((0, 0, 0), 4), ((255, 255, 255), 1)): cv2.putText(i, f'{f / 30:.2f} s  f{f}', (8, 470), 0, .5, c, w, cv2.LINE_AA)
    T.append(cv2.copyMakeBorder(i, 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=(255, 255, 255)))
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[k:k + 8]) for k in range(0, 24, 8)]), [1, 92])
