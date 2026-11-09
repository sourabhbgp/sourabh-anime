"""Trimmed Scene 3 uploads. sheet-A: 2x2 of 9:16 cells (418x744, 16 px gutters): S1-11d x2 (blue window original), S1-05b clean (blue original), S3-06a.
sheet-B: the S3-02h1 crop 8 times (4x2). sheet-C: 5x2, cells 288x488: S3-10a head 5 times, S3-10b head 5 times; meta in sheets.json (mouth pipeline format)."""
import os, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..')); UP = os.path.join(PRJ, 'build/up'); OLD = os.path.join(PRJ, 'build/fall/pats/window-old')
A = [os.path.join(OLD, 'S1-11d-up.png')] * 2 + [os.path.join(OLD, 'S1-05b-clean-up.png'), os.path.join(UP, 'S3-06a.png')]
s = np.full((1536, 884, 3), 255, np.uint8)
for i, p in enumerate(A):
    y, x = 16 + (i // 2) * 760, 16 + (i % 2) * 434; s[y:y + 744, x:x + 418] = cv2.resize(cv2.imread(p), (418, 744), interpolation=cv2.INTER_AREA)
cv2.imwrite(os.path.join(HERE, 'sheet-A.png'), s)
R = (0, 620, 1404, 2482); c = cv2.resize(cv2.imread(os.path.join(UP, 'S3-02h1.png'))[R[1]:R[3], R[0]:R[2]], (368, 488), interpolation=cv2.INTER_AREA)
s = np.full((1024, 1536, 3), 255, np.uint8)
for i in range(8): s[16 + (i // 4) * 504:504 + (i // 4) * 504, 16 + (i % 4) * 384:384 + (i % 4) * 384] = c
cv2.imwrite(os.path.join(HERE, 'sheet-B.png'), s)
BOX = {'S3-10a': (45, 1050, 420), 'S3-10b': (45, 1050, 420)}; RG = (45, 850, 465, 1562); meta = []
s = np.full((1024, 1536, 3), 255, np.uint8)
for r, p in enumerate(BOX):
    c = cv2.resize(cv2.imread(os.path.join(UP, p + '.png'))[RG[1]:RG[3], RG[0]:RG[2]], (288, 488), interpolation=cv2.INTER_AREA)
    for k, m in enumerate(('closed', 'slight', 'open', 'round', 'ee')):
        x, y = 16 + k * 304, 16 + r * 504; s[y:y + 488, x:x + 288] = c
        meta.append(dict(cell=r * 5 + k + 1, panel=p, mouth=m, region=list(RG), box=list(BOX[p])))
cv2.imwrite(os.path.join(HERE, 'sheet-C.png'), s)
o = json.load(open(os.path.join(HERE, 'sheets.json'))); o['B'] = dict(start='S3-02h1', end='S3-02h1', region=list(R)); o['C'] = meta; json.dump(o, open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1)
