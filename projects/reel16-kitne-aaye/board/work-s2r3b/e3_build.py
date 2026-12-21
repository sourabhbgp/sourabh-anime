"""E3 stills on one plate. base = E3-master-f (Papa neutral); E3-empty = base with the empty arch (e3_layers.py);
chin = base + Papa's head from the chin drawing (e3_chin.py); smile = chin + only his eyes, brows, mouth from the smile
drawing made on the chin composite; turn = empty + Papa's turned figure; down1-3 = empty + only the forearm and hand.
Every still prints its max change outside its matte (0 = locked). Layers: Papa states as RGBA over E3-empty."""
import os
from lib import *
B = load('E3-master-f.png'); E = load('E3-empty.png'); C = load('E3-chin-comp.png'); H, W = B.shape[:2]
HAIR = [0.40, 0.0, 1.0, 1.0]; TOP = 148
def mk(base, edit_name, box, thr=30, close=15, grow=3, extra_excl=None, ref=None):
    Ea = align(ref if ref is not None else base, load(edit_name + '.png'), [box])[0]
    m = diffmask(base, Ea, box, thr)
    for ex in (extra_excl or []):
        x0, y0, x1, y1 = px(B, ex); m[y0:y1, x0:x1] = 0
    m = solid(m, close=close, grow=grow)
    x0, y0, x1, y1 = px(B, box); k = np.zeros_like(m); k[y0:y1, x0:x1] = 1; m *= k
    for ex in (extra_excl or []):
        x0, y0, x1, y1 = px(B, ex); m[y0:y1, x0:x1] = 0
    mf = feather(m, 2); out = paste(base, Ea, mf)
    print(f'  {edit_name}: matte {int(m.sum())} px, outside {outside_diff(out, base, mf):.1f}')
    return out, mf
S = {'E3b-base': B, 'E3b-papa-chin': C, 'E3b-empty': E}
S['E3b-papa-smile'], _ = mk(C, 'E3-papa-smile2', [0.15, 0.085, 0.30, 0.17], thr=24, close=9, grow=2)
turn, tm = mk(E, 'E3-papa-turn', [0.0, 0.0, 0.40, 0.62], thr=34, close=25, grow=3, extra_excl=[[0.0, 0.0, 1.0, TOP / H]], ref=B)
S['E3b-papa-turn'] = turn
for d in ['down1', 'down2b', 'down3']:
    if os.path.exists(f'E3-{d}.png'):
        S[f'E3b-{d}'], m = mk(E, f'E3-{d}', [0.05, 0.18, 0.47, 0.70], thr=30, close=21, grow=4,
                              extra_excl=[[0.0, 0.0, 1.0, TOP / H], [0.0, 0.0, 0.30, 0.33], [0.47, 0.0, 1.0, 1.0]])
        cv2.imwrite(f'masks/E3-{d}.png', (m * 255).astype(np.uint8))
for k, v in S.items(): save(v, f'out/{k}.png')
pm = cv2.imread('masks-E3-papa.png', 0) / 255.0
rgba(B, pm, 'layers/E3-papa-neutral.png'); rgba(C, np.maximum(pm, cv2.imread('masks-E3-chin.png', 0) / 255.0), 'layers/E3-papa-chin.png')
rgba(S['E3b-papa-smile'], np.maximum(pm, cv2.imread('masks-E3-chin.png', 0) / 255.0), 'layers/E3-papa-smile.png')
rgba(turn, tm, 'layers/E3-papa-turn.png'); save(E, 'layers/E3-empty.png')
