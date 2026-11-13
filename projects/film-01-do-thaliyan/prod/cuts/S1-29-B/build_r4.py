"""S1-29-B round 4 (door opening, Sourabh's staging): round 3 build + an `arm` layer OVER the leaf: her picture-left arm
opening the door (patches from r4d.py: A on L3, c1 on L4, c2 on L5 gripping the ring, c3 on L6 letting go). Leaf now
L1 f15, L3 f17, L4 f20, L5 f23, L6 f27, open f31. f30 = L6 with the base (arm down). f31 on unchanged.
Run: prod/lib/py prod/cuts/S1-29-B/build_r4.py [--render]
plate = DOOR-M 2x (closed, empty). door 'open' = the warm empty room. shadow = contact shadow (multiply).
amma = ONE figure (figure sheet cell 1, drawn at 1.5x master) with part edits from the same sheet (hem + feet, head).
leaf = the door sheet's leaf states, wood only (fingers painted out in r3.py), over her: she stands behind the leaf, arms down."""
import sys, json; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np
from PIL import Image
from r1a import *
from b1 import FEET
R = T + 'r2/'; OX, OY = FR[0], FR[1]
def rgba(a, p): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA').save(p)
names = ['base', 'sA', 'sB', 't1', 't2']; P = {n: np.load(R + 'pose-%s.npy' % n) for n in names}
U = np.max([P[n][..., 3] for n in names], 0) / 255; bb = L.bbox(U, pad=16, mult=4); x0, y0, x1, y1 = bb
for n in names: rgba(P[n][y0:y1, x0:x1], A + 'amma-%s.png' % n)
abox = [OX + x0, OY + y0, x1 - x0, y1 - y0]
m = P['base'][..., 3] / 255; ys, xs = np.where(m > 0.5); toes = int(np.percentile(ys, 99.7)); feet = [float(OX + xs[ys > toes - 40].mean()), float(OY + toes)]
print('amma box', abox, 'feet origin', feet, 'height master px', (ys.max() - ys.min()) / 2)
for i in range(1, 7): rgba(np.load(T + 'r3/leaf-L%d.npy' % i), A + 'leaf-L%d.png' % i)
PA = {'pA': 'A', 'p1': 'c1', 'p2': 'c2', 'p3': 'c3'}; Pt = {k: np.load(T + 'r4/patch-%s.npy' % v) for k, v in PA.items()}
U2 = np.max([p[..., 3] for p in Pt.values()], 0) / 255; qx0, qy0, qx1, qy1 = L.bbox(U2 > 0.01, pad=4, mult=4)
for k, p in Pt.items(): rgba(p[qy0:qy1, qx0:qx1], A + 'arm-%s.png' % k)
armbox = [DR[0] + qx0, DR[1] + qy0, qx1 - qx0, qy1 - qy0]; print('arm box', armbox)
S = np.load(T + 'shadow.npy'); S = np.roll(S, int(round(feet[0] - FEET[0])), 1); sbox = L.save_shadow(S, [2560, 1300, 3100, 1376], A + 'shadow.png')
step_scale = [[59, 1.0], [60, 1.012], [63, 1.012], [64, 1.03]]
step_slide = [[59, 0, 0], [60, 0, 4], [63, 0, 4], [64, 0, 17], [67, 0, 17], [68, 0, 15]]
Sp = {'cut': 'S1-29-B', 'frames': 84, 'iw': 3344, 'ih': 1882,
      'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': 84, 'z': 1.0 + 0.0603 * 84 / 83, 'cx': 0.5 + 0.022 * 84 / 83, 'cy': 0.5, 'ease': 'lin'}],
      'layers': [{'id': 'plate', 'src': 'plate.png'},
                 {'id': 'dapple', 'src': 'dapple.png', 'blend': 'multiply', 'box': [700, 230], 'slide': [[0, 0, 0], [84, 16, 7]]},
                 {'id': 'door', 'rigid': True, 'box': DOOR, 'states': {'open': 'door-open.png'}, 'sched': [[0, None], [17, 'open']]},
                 {'id': 'shadow', 'blend': 'multiply', 'box': sbox, 'states': {'on': 'shadow.png'}, 'sched': [[0, None], [17, 'on']], 'slide': step_slide},
                 {'id': 'amma', 'figure': True, 'box': abox, 'states': {n: 'amma-%s.png' % n for n in names}, 'origin': feet,
                  'sched': [[0, None], [17, 'base'], [56, 'sA'], [60, 'sB'], [64, 'base'], [74, 't1'], [80, 't2']],
                  'scale': step_scale, 'slide': step_slide, 'breath': {'from': 31 / 24, 'period': 4.2, 'amp': 1.2}},
                 {'id': 'leaf', 'rigid': True, 'box': [DR[0], DR[1], DR[2] - DR[0], DR[3] - DR[1]], 'states': {'L%d' % i: 'leaf-L%d.png' % i for i in (1, 3, 4, 5, 6)},
                  'sched': [[0, None], [17, 'L3'], [20, 'L4'], [23, 'L5'], [27, 'L6'], [31, None]]},
                 {'id': 'arm', 'box': armbox, 'states': {k: 'arm-%s.png' % k for k in PA},
                  'sched': [[0, None], [17, 'pA'], [20, 'p1'], [23, 'p2'], [27, 'p3'], [30, None]]}],
      'kit': {'dust': [900, 300, 2500, 1300, 7, 0.5]}}
json.dump(Sp, open(D + 'spec.json', 'w'), indent=1)
if '--render' in sys.argv:
    import s1comp; s1comp.render(s1comp.build(D + 'spec.json', 'video/s1-prod/s1-29-B', A), 'render/cuts/S1-29-B.mp4')
