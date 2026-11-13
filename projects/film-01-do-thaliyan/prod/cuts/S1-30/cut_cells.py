"""cut_cells.py <sheet.png> <name1> <name2> <name3> <name4>: split a 2x2 sheet on its white gutters into cells/<name>.png."""
import sys, os
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im, np.float32).mean(2); H, W = a.shape
def spans(v, n):
    w = v > 240; runs = []; i = 0
    while i < n:
        if not w[i]:
            j = i
            while j < n and not w[j]: j += 1
            if j - i > n * 0.3: runs.append((i, j))
            i = j
        else: i += 1
    return runs
cols = spans(np.median(a, 0), W); rows = spans(np.median(a, 1), H)
assert len(cols) == 2 and len(rows) == 2, (cols, rows)
os.makedirs('cells', exist_ok=True); k = 0
for r in rows:
    for c in cols:
        im.crop((c[0] + 2, r[0] + 2, c[1] - 2, r[1] - 2)).save('cells/%s.png' % sys.argv[2 + k]); print(sys.argv[2 + k], c, r); k += 1
