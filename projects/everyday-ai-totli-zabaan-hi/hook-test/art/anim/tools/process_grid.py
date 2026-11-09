"""Cut a grid, upscale cells (Real-ESRGAN animevideov3), register each cell to the plate on static features,
color-match, and write aligned full-frame cells + mattes into work/<name>/.

usage: process_grid.py <grid.png> <cols> <rows> <name> <plate.png> <crop x0,y0,x1,y1> <static_excl_mask.png> [roi_mask.png]
crop = where the grid's crop sits in the 1024x1536 frame.
static_excl_mask: white = may move (excluded from registration).
roi_mask: white = where the moving part may be (matte search area); default = static_excl_mask.
"""
import os
import subprocess
import sys
import json
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import *

grid, cols, rows, name, plate_p, crop, excl_p = sys.argv[1:8]
roi_p = sys.argv[8] if len(sys.argv) > 8 else excl_p
cols, rows = int(cols), int(rows)
x0, y0, x1, y1 = [int(v) for v in crop.split(',')]
out = os.path.join(ROOT, 'anim/work', name)
os.makedirs(out, exist_ok=True)
plate = load(plate_p)
pc = plate[y0:y1, x0:x1]
excl = load(excl_p, 'L')[y0:y1, x0:x1] > 127
roi_full = load(roi_p, 'L') > 127
static = ~excl
cells = cut_grid(grid, cols, rows)
bin_ = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan')
meta = []
for i, c in enumerate(cells, 1):
    raw = os.path.join(out, 'raw-%02d.png' % i)
    save(c, raw)
    up = os.path.join(out, 'up-%02d.png' % i)
    subprocess.run([bin_, '-i', raw, '-o', up, '-m', os.path.expanduser('~/tools/realesrgan/models'),
                    '-n', 'realesr-animevideov3', '-s', '4'], check=True, capture_output=True)
    u = load(up)
    # bring to roughly crop width first
    sc = (x1 - x0) / u.shape[1]
    u = resize(u, ((x1 - x0), max(1, round(u.shape[0] * sc))))
    # coarse vertical pre-shift from horizontal-edge row profiles (rail rows)
    t0y = 0
    if u.shape[0] != pc.shape[0]:
        pk = np.abs(ndi.sobel(ndi.gaussian_filter(gray(pc), 2), 0)).mean(1)
        pu = np.abs(ndi.sobel(ndi.gaussian_filter(gray(u), 2), 0)).mean(1)
        best = None
        for sh in range(-(u.shape[0] - pc.shape[0]) - 60, 61, 4):
            ys = np.arange(pc.shape[0]) - sh
            ok = (ys >= 0) & (ys < u.shape[0])
            cc = np.corrcoef(pk[ok], pu[ys[ok]])[0, 1]
            if best is None or cc > best[0]:
                best = (cc, sh)
        t0y = best[1]
    s, tx, ty, res = register(u, pc, static, s0=1.0, t0=(0, int(t0y)))
    Hf, Wf = plate.shape[:2]
    full = warp(u, s, tx + x0, ty + y0, (Hf, Wf))
    valid = warp(np.ones(u.shape[:2], np.float32), s, tx + x0, ty + y0, (Hf, Wf), order=0)
    yy, xx = np.mgrid[0:Hf, 0:Wf]
    inside = (yy - y0 - ty) / s, (xx - x0 - tx) / s
    valid = (inside[0] >= 2) & (inside[0] < u.shape[0] - 2) & (inside[1] >= 2) & (inside[1] < u.shape[1] - 2)
    sm = np.zeros((Hf, Wf), bool); sm[y0:y1, x0:x1] = static
    full = color_match(full, plate, sm & valid)
    full = np.where(valid[..., None], full, plate)
    save(full, os.path.join(out, 'al-%02d.png' % i))
    save(valid * 255, os.path.join(out, 'valid-%02d.png' % i))
    meta.append(dict(cell=i, scale=round(s * sc, 4), tx=round(tx, 1), ty=round(ty, 1), residual=round(res, 2),
                     cell_px=list(c.shape[:2])))
    print(meta[-1], flush=True)
json.dump(meta, open(os.path.join(out, 'align.json'), 'w'), indent=1)
