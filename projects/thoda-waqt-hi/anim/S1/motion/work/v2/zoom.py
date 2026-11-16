import sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
_a = sys.argv; sys.argv = [sys.argv[0]]
import build_slideshow_vA as vA
sys.argv = _a
for _n in ('S1-08b4q', 'S1-08c4q'): vA.PLATE_PATHS[_n] = vA.RECUT / f'{_n}.png'
import layers as L, shots_v2 as S2
L.WIND = -1; L.HOLD = 2; L.TEMPO = 1.3
n = sys.argv[1]; x0, y0, x1, y1 = map(int, sys.argv[2:6]); ts = [float(v) for v in sys.argv[6].split(",")]
im = np.asarray(vA.plate(n)[0]); c = S2.build_v2(n, im); pf = im.astype(np.float32)
tiles = []
for t in ts:
    out = pf.copy()
    for lv, fill in c["leaves"]: lv.apply(out, pf, fill, t)
    for fl in c["flutters"]: fl.apply(out, pf, c["fills"], t)
    tiles.append(Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).crop((x0, y0, x1, y1)))
s = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
tiles = [t.resize((int(t.width * s), int(t.height * s)), Image.LANCZOS) for t in tiles]
sh = Image.new("RGB", (sum(t.width for t in tiles) + 6 * len(tiles), tiles[0].height), (255, 0, 255)); x = 0
for t in tiles: sh.paste(t, (x, 0)); x += t.width + 6
sh.save(HERE / "work" / "v2" / f"zoom_{n}.png")
