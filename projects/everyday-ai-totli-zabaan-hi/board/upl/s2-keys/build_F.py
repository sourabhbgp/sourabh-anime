"""Face sheets, 2x2 (1024x1024, cells 488x488), the same square head crop per sheet, from the existing plates (x3 px).
F1: S2-04a, S2-02a, S2-02a, S2-04b(old). F2: S2-05a, S2-05b, S2-05b, S2-05b."""
import json, os
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..')); UP = os.path.join(PRJ, 'build/up')
SH = {'F1': ((780, 1140, 1500, 1860), ['S2-04a', 'S2-02a', 'S2-02a', 'S2-04b']), 'F2': ((0, 930, 660, 1590), ['S2-05a', 'S2-05b', 'S2-05b', 'S2-05b'])}
o = json.load(open(os.path.join(HERE, 'sheets.json')))
for n, (R, ps) in SH.items():
    s = np.full((1024, 1024, 3), 255, np.uint8)
    for i, p in enumerate(ps):
        c = cv2.imread(os.path.join(UP, p + '.png'))[R[1]:R[3], R[0]:R[2]]
        s[16 + (i // 2) * 504:504 + (i // 2) * 504, 16 + (i % 2) * 504:504 + (i % 2) * 504] = cv2.resize(c, (488, 488), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(HERE, f'sheet-{n}.png'), s); o[n] = dict(region=R, plates=ps)
json.dump(o, open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1)
