#!/usr/bin/env python3
"""cut_wide.py <name> <mx> <my> : like align_mouths cut but wide scale/shift search (grid framing may differ),
mouth0 = the art face itself. mx,my = mouth centre in face.png px."""
import sys, json, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / 'scripts'))
from align_mouths import grid_cells, gray
from PIL import Image
C = pathlib.Path(__file__).resolve().parent.parent
name, mx, my = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
d = C/'new/mouths'/name
face = Image.open(d/'face.png').convert('RGB'); W = face.size[0]
Wk = 4*W  # working size
cells = grid_cells(d/'grid.png'); assert len(cells) == 4
def put(img, S, s, dx, dy):
    w = round(S*s); c = Image.new('RGB', (S, S))
    c.paste(img.resize((w, w), Image.LANCZOS), (round((S-w)/2+dx), round((S-w)/2+dy))); return np.asarray(c, np.float32)
yy, xx = np.mgrid[0:W, 0:W]
rx, ry = .2*W, .135*W
dm = ((xx-mx)/rx)**2 + ((yy-my)/ry)**2
S = 128; q = S/W
F = gray(np.asarray(face.resize((S, S), Image.LANCZOS), np.float32))
mask = np.ones((S, S), bool)
m2 = (((np.mgrid[0:S, 0:S][1]-mx*q)/(rx*q*1.6))**2 + ((np.mgrid[0:S, 0:S][0]-my*q)/(ry*q*2.2))**2) < 1
mask &= ~m2
res = []
for i, cell in enumerate(cells):
    cs = cell.resize((S, S), Image.LANCZOS)
    best = None
    for s in np.arange(0.9, 1.7, 0.02):
        for dx in range(-60, 61, 3):
            for dy in range(-60, 61, 3):
                e = np.abs(gray(put(cs, S, s, dx, dy))-F)[mask].mean()
                if best is None or e < best[0]: best = (e, s, dx, dy)
    e, s0, dx0, dy0 = best
    best = None
    for s in np.arange(s0-.02, s0+.021, .005):
        for dx in np.arange(dx0-3, dx0+3.1, .5):
            for dy in np.arange(dy0-3, dy0+3.1, .5):
                e = np.abs(gray(put(cs, S, s, dx, dy))-F)[mask].mean()
                if best is None or e < best[0]: best = (e, s, dx, dy)
    e, s, dx, dy = best; k = W/S
    cellW = cell.resize((W, W), Image.LANCZOS)
    A = put(cellW, W, s, dx*k, dy*k)
    ring = (dm > 1.0) & (dm < 1.8)
    Fa = np.asarray(face, np.float32)
    A = A + (Fa[ring].mean(0)-A[ring].mean(0))
    if i == 0: A = Fa
    alpha = np.clip((1.0-dm)/0.35, 0, 1)
    Image.fromarray(np.dstack([np.clip(A, 0, 255), alpha*255]).astype(np.uint8), 'RGBA').save(d/f'mouth{i}.png')
    res.append({"mouth": i, "scale": round(float(s), 3), "shift": [round(float(dx*k), 1), round(float(dy*k), 1)], "err": round(float(e), 2)})
    print(res[-1])
meta = json.loads((d/'box.json').read_text()); meta.update({"mouth": [mx, my], "fits": res}); (d/'box.json').write_text(json.dumps(meta, indent=1))
sheet = Image.new('RGB', (W*5, W)); sheet.paste(face, (0, 0))
for i in range(4):
    c = face.convert('RGBA'); c.alpha_composite(Image.open(d/f'mouth{i}.png')); sheet.paste(c.convert('RGB'), (W*(i+1), 0))
sheet.save(d/'check.png')
