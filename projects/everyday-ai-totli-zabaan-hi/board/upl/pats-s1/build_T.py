"""S1-03t head turn sheet, 4x2, cells 368x488, same crop on the S1-03b plate: cells 1 to 4 the S1-03bL head, cells 5 to 8 the S1-03b head."""
import os, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..')); R = (640, 340, 1120, 976)
s = np.full((1024, 1536, 3), 255, np.uint8)
for i in range(8):
    a = cv2.imread(os.path.join(PRJ, 'build/up', ('S1-03bL' if i < 4 else 'S1-03b') + '.png'))[R[1]:R[3], R[0]:R[2]]
    s[16 + (i // 4) * 504:504 + (i // 4) * 504, 16 + (i % 4) * 384:384 + (i % 4) * 384] = cv2.resize(a, (368, 488), interpolation=cv2.INTER_AREA)
cv2.imwrite(os.path.join(HERE, 'sheet-T.png'), s)
m = json.load(open(os.path.join(HERE, 'sheets.json'))); m['T'] = dict(region=list(R), cols=4, cell=[368, 488]); json.dump(m, open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1)
