"""Scene 3 uploads. sheet-H: the S3-02a crop 8 times (4x2, cells 368x488). ref-glass.png: her hand on the glass, from S3-01a. ref-table.png: table, lamp, curtain, window from S1-03a, no people."""
import os, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..')); UP = os.path.join(PRJ, 'build/up')
R = (0, 620, 1404, 2482)
a = cv2.imread(os.path.join(UP, 'S3-02a.png'))[R[1]:R[3], R[0]:R[2]]; c = cv2.resize(a, (368, 488), interpolation=cv2.INTER_AREA)
s = np.full((1024, 1536, 3), 255, np.uint8)
for i in range(8): s[16 + (i // 4) * 504:504 + (i // 4) * 504, 16 + (i % 4) * 384:384 + (i % 4) * 384] = c
cv2.imwrite(os.path.join(HERE, 'sheet-H.png'), s)
cv2.imwrite(os.path.join(HERE, 'ref-glass.png'), cv2.imread(os.path.join(UP, 'S3-01a.png'))[1750:2300, 500:1404])
cv2.imwrite(os.path.join(HERE, 'ref-table.png'), cv2.imread(os.path.join(UP, 'S1-03a.png'))[250:1290, 0:400])
json.dump({'H': dict(start='S3-02a', end='S3-02a', region=list(R))}, open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1)
