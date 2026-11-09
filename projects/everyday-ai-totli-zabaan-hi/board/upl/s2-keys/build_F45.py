"""F4: S2-02aF head 4 times. F5: S2-05aF, S2-05aF, S2-04bF, S2-04bF (one face per row). 2x2, 1024x1024, cells 488x488, same crops as F1, F2. Plates = the approved F frames."""
import os
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..')); UP = os.path.join(PRJ, 'build/up')
A = (780, 1140, 1500, 1860); B = (0, 930, 660, 1590)
for n, L in {'F4': [('S2-02aF', A)] * 4, 'F5': [('S2-05aF', B), ('S2-05aF', B), ('S2-04bF', A), ('S2-04bF', A)]}.items():
    s = np.full((1024, 1024, 3), 255, np.uint8)
    for i, (p, R) in enumerate(L):
        c = cv2.imread(os.path.join(UP, p + '.png'))[R[1]:R[3], R[0]:R[2]]
        s[16 + (i // 2) * 504:504 + (i // 2) * 504, 16 + (i % 2) * 504:504 + (i % 2) * 504] = cv2.resize(c, (488, 488), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(HERE, f'sheet-{n}.png'), s)
