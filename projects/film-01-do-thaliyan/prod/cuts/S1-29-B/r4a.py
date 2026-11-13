"""S1-29-B round 4 (door opening, Sourabh's staging), step 1: the 3-cell template.
Each cell = the doorway region DR (plate px) composited from the film's own layers: empty open room + contact shadow +
her approved base figure (amma-base, arms down) + the existing leaf state over her (L4 crack, L5 wider, L6 nearly open).
The model only has to draw her arm and hand on the leaf's free edge. Cells 557x838 = 0.805 plate = 1.61x master.
Run: prod/lib/py prod/cuts/S1-29-B/r4a.py"""
import sys, json, os; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np
from PIL import Image
from r1a import DR, T, D, A
R4 = T + 'r4/'; os.makedirs(R4, exist_ok=True)
sp = json.load(open(D + 'spec.json')); lay = {l['id']: l for l in sp['layers']}
E = L.load(T + 'empty-open.png')
def over(dst, rgba, x, y):
    h, w = rgba.shape[:2]; a = rgba[..., 3:] / 255.0; dst[y:y + h, x:x + w] = dst[y:y + h, x:x + w] * (1 - a) + rgba[..., :3] * a
def mult(dst, rgb, x, y):
    h, w = rgb.shape[:2]; dst[y:y + h, x:x + w] *= rgb[..., :3] / 255.0
F = E.copy()
sh = np.asarray(Image.open(A + 'shadow.png').convert('RGB'), np.float32); mult(F, sh, *lay['shadow']['box'][:2])
am = np.asarray(Image.open(A + 'amma-base.png'), np.float32); over(F, am, *lay['amma']['box'][:2])
np.save(R4 + 'base-full.npy', F)
CW, CH = 557, 838; cells = []
for s in ('L4', 'L5', 'L6'):
    X = F.copy(); lf = np.asarray(Image.open(A + 'leaf-%s.png' % s), np.float32); over(X, lf, DR[0], DR[1])
    c = X[DR[1]:DR[3], DR[0]:DR[2]]; L.save(c, R4 + 'pre-%s.png' % s)
    cells.append(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).resize((CW, CH), Image.LANCZOS))
S = Image.new('RGB', (1672, 941), 'white')
for i, c in enumerate(cells): S.paste(c, (i * 558 - (1 if i == 2 else 0), 51))
S.save(D + 'sheetR4-template.png')
Image.fromarray(np.clip(F[DR[1]:DR[3], DR[0]:DR[2]], 0, 255).astype(np.uint8)).save(D + 'refR4-open.png')
print('cells', CW, CH, 'scale', CW / (DR[2] - DR[0]))
