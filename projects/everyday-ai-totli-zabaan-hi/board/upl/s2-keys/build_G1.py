"""One 2x2 edit sheet (1024x1024, cells 488x488): cell 1 S2-04b head (brow fix), cell 2 S2-02b head and shoulders (struggle), cell 3 S2-04b head (the new S2-04c),
cell 4 S2-04a head and shoulders (struggle, for set 4). Same square crop on all four, x3 plate px."""
import json, os
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..'))
R = (540, 900, 1500, 1860)
s = np.full((1024, 1024, 3), 255, np.uint8)
for i, p in enumerate(['S2-04b', 'S2-02b', 'S2-04b', 'S2-04a']):
    c = cv2.imread(os.path.join(PRJ, 'build/fall/pats/S2-04b-up-old.png' if p == 'S2-04b' else f'build/up/{p}.png'))[R[1]:R[3], R[0]:R[2]]
    s[16 + (i // 2) * 504:504 + (i // 2) * 504, 16 + (i % 2) * 504:504 + (i % 2) * 504] = cv2.resize(c, (488, 488), interpolation=cv2.INTER_AREA)
cv2.imwrite(os.path.join(HERE, 'sheet-G1.png'), s)
o = json.load(open(os.path.join(HERE, 'sheets.json'))); o['G1'] = dict(region=R, cells=['S2-04b brow', 'S2-02b struggle', 'S2-04c', 'S2-04a struggle']); json.dump(o, open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1)
