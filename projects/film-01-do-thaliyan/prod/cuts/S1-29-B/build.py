"""S1-29-B (arm B: one key-frame sequence sheet): layer files + spec. Run: prod/lib/py prod/cuts/S1-29-B/build.py [--render]
plate = DOOR-M 2x (closed, empty). door = the opening rectangle, 'open' = the warm empty room. shadow = contact shadow
(multiply). amma = ONE figure from the sheet (cell 6) with part edits from the same sheet (hem + feet, head). leaf = the
door leaf states of the sheet, over her (she stands behind the leaf)."""
import sys, json; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np
from PIL import Image
from b1 import *
OX, OY = RG[0], RG[1]
def rgba(a, p): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA').save(p)
names = ['base', 'sA', 'sB', 't1', 't2']; P = {n: np.load(T + 'pose-%s.npy' % n) for n in names}
U = np.max([P[n][..., 3] for n in names], 0) / 255; bb = L.bbox(U, pad=16, mult=4); x0, y0, x1, y1 = bb
for n in names:
    X, m = P[n][..., :3], P[n][..., 3] / 255; rgba(np.concatenate([X, m[..., None] * 255], 2)[y0:y1, x0:x1], A + 'amma-%s.png' % n)
abox = [OX + x0, OY + y0, x1 - x0, y1 - y0]
m = P['base'][..., 3] / 255; ys, xs = np.where(m > 0.5); toes = int(np.percentile(ys, 99.7)); feet = [float(OX + xs[ys > toes - 40].mean()), float(OY + toes)]
print('amma box', abox, 'feet origin', feet, 'height master px', (ys.max() - ys.min()) / 2)
for i in range(1, 7): rgba(np.load(T + 'leaf-L%d.npy' % i), A + 'leaf-L%d.png' % i)
S = np.load(T + 'shadow.npy'); S = np.roll(S, int(round(feet[0] - FEET[0])), 1); sbox = L.save_shadow(S, [2560, 1300, 3100, 1376], A + 'shadow.png')
step_scale = [[59, 1.0], [60, 1.012], [63, 1.012], [64, 1.03]]
step_slide = [[59, 0, 0], [60, 0, 4], [63, 0, 4], [64, 0, 15], [67, 0, 15], [68, 0, 12]]
Sp = {'cut': 'S1-29-B', 'frames': 84, 'iw': 3344, 'ih': 1882,
      'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': 84, 'z': 1.0 + 0.0603 * 84 / 83, 'cx': 0.5 + 0.022 * 84 / 83, 'cy': 0.5, 'ease': 'lin'}],
      'layers': [{'id': 'plate', 'src': 'plate.png'},
                 {'id': 'dapple', 'src': 'dapple.png', 'blend': 'multiply', 'box': [700, 230], 'slide': [[0, 0, 0], [84, 16, 7]]},
                 {'id': 'door', 'rigid': True, 'box': DOOR, 'states': {'open': 'door-open.png'}, 'sched': [[0, None], [15, 'open']]},
                 {'id': 'shadow', 'blend': 'multiply', 'box': sbox, 'states': {'on': 'shadow.png'}, 'sched': [[0, None], [15, 'on']], 'slide': step_slide},
                 {'id': 'amma', 'figure': True, 'box': abox, 'states': {n: 'amma-%s.png' % n for n in names}, 'origin': feet,
                  'sched': [[0, None], [15, 'base'], [56, 'sA'], [60, 'sB'], [64, 'base'], [74, 't1'], [80, 't2']],
                  'scale': step_scale, 'slide': step_slide, 'breath': {'from': 31 / 24, 'period': 4.2, 'amp': 1.2}},
                 {'id': 'leaf', 'rigid': True, 'box': [OX, OY, RG[2] - RG[0], RG[3] - RG[1]], 'states': {'L%d' % i: 'leaf-L%d.png' % i for i in range(1, 7)},
                  'sched': [[0, None], [15, 'L1'], [17, 'L2'], [20, 'L3'], [22, 'L4'], [24, 'L5'], [27, 'L6'], [30, None]]}],
      'kit': {'dust': [900, 300, 2500, 1300, 7, 0.5]}}
json.dump(Sp, open(D + 'spec.json', 'w'), indent=1)
if '--render' in sys.argv:
    import s1comp; s1comp.render(s1comp.build(D + 'spec.json', 'video/s1-prod/s1-29-B', A), 'render/cuts/S1-29-B.mp4')
