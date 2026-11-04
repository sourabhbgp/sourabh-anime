"""Rescue a reframed row: put each returned mouth onto the plate's own face crop by mouth position and scale only
(when ChatGPT redrew the head so eye alignment cannot work). Writes cells/<panel>-<mouth>.png = face.png with the new
lower-face oval; align_mouths.py cut then aligns (trivially), skin-matches and feathers as usual.
Usage: rescue_mouth.py <sheet> <returned.png> <panel> <cell mouth x> <cell mouth y> <plate px per returned cell px>"""
import json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'scripts'))
from align_mouths import grid_cells
from faces import PROJ
meta = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sheets.json')))
name, path, panel = sys.argv[1:4]; cmx, cmy, k = map(float, sys.argv[4:7]); target = sys.argv[7] if len(sys.argv) > 7 else panel
d = os.path.join(PROJ, 'video-lip/mouths', target)
face = Image.open(os.path.join(d, 'face.png')).convert('RGB'); S = face.size[0]
mx, my = 0.5 * S, 0.6 * S
cells = grid_cells(path)
yy, xx = np.mgrid[0:S, 0:S]
dd = ((xx - mx) / (0.2 * S)) ** 2 + ((yy - my) / (0.135 * S)) ** 2   # = align_mouths.py cut ellipse
TOP = float(os.environ.get('RESCUE_TOP', '0.075'))             # keep the redraw's nose out: no paste above my - TOP*S
top = np.clip((yy - (my - TOP * S)) / (0.02 * S), 0, 1)
mask = Image.fromarray((np.clip((1.0 - dd) / 0.35, 0, 1) * top * 255).astype(np.uint8))
for c, m in zip(cells, meta[name]):
    if m['panel'] != panel: continue
    cw = c.resize((368, 488), Image.LANCZOS)                     # back to the sheet's cell size
    sc = cw.resize((round(368 * k), round(488 * k)), Image.LANCZOS)
    ox, oy = round(mx - cmx * k), round(my - cmy * k)
    layer = Image.new('RGB', (S, S)); layer.paste(sc, (ox, oy))
    L = np.asarray(layer, np.float32); F = np.asarray(face, np.float32)
    near = dd < 1.6                                               # skin only: bright warm pixels around the mouth
    def skin(A): return near & (A[..., 0] > 200) & (A[..., 1] > 135) & (A[..., 2] < 130) & (A[..., 0] - A[..., 2] > 90)
    L = np.clip(L + (np.median(F[skin(F)], 0) - np.median(L[skin(L)], 0)), 0, 255)  # match skin tone before the paste
    NOSE = os.environ.get('RESCUE_NOSE')                          # 'a,b': rows my-a*S .. my-b*S hold the redraw's nostrils
    if NOSE:
        a, b = map(float, NOSE.split(','))
        sk = np.median(F[skin(F)], 0); band = (yy > my - a * S) & (yy < my - b * S)
        dark = band & (L.sum(2) < sk.sum() - 40)
        from PIL import ImageFilter
        dm = np.asarray(Image.fromarray((dark * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2)), np.float32)[..., None] / 255
        L = L * (1 - dm) + sk * dm
    out = face.copy(); out.paste(Image.fromarray(L.astype(np.uint8)), (0, 0), mask)
    out.save(os.path.join(PROJ, 'board/chatgpt/mouths-s1/cells', f"{target}-{m['mouth']}.png"))
    print(panel, m['mouth'], 'placed at', ox, oy, 'scale', k)
