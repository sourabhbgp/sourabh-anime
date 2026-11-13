"""S1-29-B round 4, step 2: the in-between template (2 cells, 3:2): A = leaf L3 over her (crack), C = leaf L6 over her
(nearly open). Cells 620x932 = 0.896 plate. Run: prod/lib/py prod/cuts/S1-29-B/r4b.py"""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np
from PIL import Image
from r1a import DR, T, D
R4 = T + 'r4/'
F = np.load(R4 + 'base-full.npy')
for s in ('L3',):
    X = F.copy(); lf = np.asarray(Image.open(D + 'assets/leaf-%s.png' % s), np.float32); h, w = lf.shape[:2]; a = lf[..., 3:] / 255
    X[DR[1]:DR[1] + h, DR[0]:DR[0] + w] = X[DR[1]:DR[1] + h, DR[0]:DR[0] + w] * (1 - a) + lf[..., :3] * a; L.save(X[DR[1]:DR[3], DR[0]:DR[2]], R4 + 'pre-%s.png' % s)
S = Image.new('RGB', (1536, 1024), 'white')
for i, s in enumerate(('L3', 'L6')):
    c = Image.fromarray(np.clip(L.load(R4 + 'pre-%s.png' % s), 0, 255).astype(np.uint8)).resize((620, 932), Image.LANCZOS)
    S.paste(c, (140 + i * 636, 46))
S.save(D + 'sheetR4b-template.png')
