"""Rescue cells that ChatGPT reframed: multi-scale template match of the plate's upper face (brows, eyes, nose, ears;
everything above the mouth) inside the returned cell, then cut the face box at the found scale and place.
Usage: register.py <sheet name> <returned sheet.png> [panel ...]  -> overwrites chatgpt/mouths-s1/cells/<panel>-<mouth>.png"""
import json, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'scripts'))
from PIL import Image
from align_mouths import grid_cells
from faces import PROJ, plate
meta = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sheets.json')))
name, path, only = sys.argv[1], sys.argv[2], set(sys.argv[3:])
cells = grid_cells(path)
out = os.path.join(PROJ, 'board/chatgpt/mouths-s1/cells')
for c, m in zip(cells, meta[name]):
    if only and m['panel'] not in only: continue
    rx0, ry0, rx1, ry1 = m['region']; X, Y, S = m['box']
    big = Image.open(plate(m['panel'])).convert('RGB')
    face = np.asarray(big.crop((X, Y, X + S, Y + S)).convert('L'), np.float32)
    tpl = face[int(0.05 * S):int(0.5 * S), int(0.1 * S):int(0.9 * S)]       # above the mouth
    cell = np.asarray(c.resize((rx1 - rx0, ry1 - ry0), Image.LANCZOS).convert('L'), np.float32)
    best = None
    for s in np.arange(0.4, 1.41, 0.01):                                   # s = cell scale relative to the plate
        im = cv2.resize(cell, None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA)
        if im.shape[0] < tpl.shape[0] or im.shape[1] < tpl.shape[1]: continue
        r = cv2.matchTemplate(im, tpl, cv2.TM_CCOEFF_NORMED); _, v, _, loc = cv2.minMaxLoc(r)
        if best is None or v > best[0]: best = (v, s, loc)
    v, s, (lx, ly) = best
    im = c.resize((rx1 - rx0, ry1 - ry0), Image.LANCZOS)
    im = im.resize((round(im.size[0] / s), round(im.size[1] / s)), Image.LANCZOS)
    x0, y0 = lx - int(0.1 * S), ly - int(0.05 * S)
    pad = Image.new('RGB', (im.size[0] + 2 * S, im.size[1] + 2 * S), (128, 128, 128)); pad.paste(im, (S, S))
    pad.crop((x0 + S, y0 + S, x0 + 2 * S, y0 + 2 * S)).save(os.path.join(out, f"{m['panel']}-{m['mouth']}.png"))
    print(m['panel'], m['mouth'], f'scale {s:.2f} score {v:.3f} at', x0, y0)
