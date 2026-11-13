"""register every sheet cell on its base (S1-27 rooster 3x2, S1-28 pump 2x2): cell -> back into the key crop -> L.pose."""
import sys, numpy as np; sys.path.insert(0, 'prod/lib'); import s1lib as L
from PIL import Image
W = '/tmp/s1lib/b3/'
def cells(sheet, cols, rows, cell, gap):
    S = Image.open(sheet).convert('RGB'); sx = S.size[0] / (cols * cell + (cols - 1) * gap); sy = S.size[1] / (rows * cell + (rows - 1) * gap)
    return [S.crop((round(c * (cell + gap) * sx), round(r * (cell + gap) * sy), round((c * (cell + gap) + cell) * sx), round((r * (cell + gap) + cell) * sy))) for r in range(rows) for c in range(cols)]
JOB = {
 'S1-27': dict(key='rooster-key-raw.png', sheet='neck-sheet-raw.png', grid=(3, 2, 508, 6), rbox=(385, 120, 1165, 900), crop=[735, 190, 1185, 490],
               names=['crow', 'crowT', 'rest', 'up1', 'up2', 'down1'], ex=[[1690, 440, 2160, 860]], inb=[1690, 440, 2160, 920]),
 'S1-28': dict(key='woman-key-raw.png', sheet='stroke-sheet-raw.png', grid=(2, 2, 625, 4), rbox=(420, 60, 1120, 760), crop=[970, 300, 1630, 740],
               names=['up', 'mid1', 'down', 'mid2'], ex=[[2260, 620, 2900, 1300]], inb=[2240, 620, 2900, 1450]),
}
if __name__ != "__main__": JOB = {}
only = sys.argv[1:] or list(JOB)
for cut in only:
    j = JOB[cut]; d = 'prod/cuts/%s/' % cut; P = L.load(d + 'assets/plate.png'); B = L.load(W + cut + '-base-full.png')
    K = Image.open(d + j['key']).convert('RGB'); x0, y0, x1, y1 = j['rbox']
    for n, c in zip(j['names'], cells(d + j['sheet'], *j['grid'])):
        X = K.copy(); X.paste(c.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0)); p = W + '%s-cell-%s.png' % (cut, n); X.save(p)
        full, m, info = L.pose(p, base=B, plate=P, exclude=j['ex'], inbox=j['inb'], crop=j['crop'])
        np.save(W + '%s-%s-m.npy' % (cut, n), m); L.save(info['fg'], W + '%s-%s-fg.png' % (cut, n)); L.save(full, W + '%s-%s-full.png' % (cut, n))
