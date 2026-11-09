"""Split a returned 4x2 sheet back into face-box squares: chatgpt/mouths-s1/cells/<panel>-<mouth>.png (plate px)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'scripts'))
from PIL import Image
from align_mouths import grid_cells
from faces import PROJ
meta = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sheets.json')))
name, path = sys.argv[1], sys.argv[2]
cells = grid_cells(path)
assert len(cells) == len(meta[name]), f'{len(cells)} cells'
out = os.path.join(PROJ, 'board/chatgpt/mouths-s1/cells'); os.makedirs(out, exist_ok=True)
for c, m in zip(cells, meta[name]):
    rx0, ry0, rx1, ry1 = m['region']; X, Y, S = m['box']
    r = c.resize((rx1 - rx0, ry1 - ry0), Image.LANCZOS)
    r.crop((X - rx0, Y - ry0, X - rx0 + S, Y - ry0 + S)).save(os.path.join(out, f"{m['panel']}-{m['mouth']}.png"))
    print(m['cell'], m['panel'], m['mouth'], c.size)
