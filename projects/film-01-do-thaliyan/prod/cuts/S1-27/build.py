"""S1-27 (ROOSTER whole, 36 f): spec + render. Run: prod/lib/py prod/cuts/S1-27/build.py [--render]
plate = ROOSTER 2x (empty). rooster = ONE layer, states from b3.py (key body; neck/head/tail from the neck sheet).
Kit (code, kit27.py): a mist band drifting over the far tree line, 2 far birds crossing the sky.
Round 1: 'leaves' = the plate's own near neem leaves around the birds' path, cut out (everything not sky) and laid ABOVE
the birds, so a far bird passes behind the near leaves. Same pixels as the plate: nothing moves or changes but the order."""
import sys, json; sys.path.insert(0, 'prod/cuts/S1-27'); sys.path.insert(0, 'prod/lib')
import kit27
D = 'prod/cuts/S1-27/'; A = D + 'assets/'
kit27.mist(A + 'mist.png', 2400, 300)
for i, up in ((0, True), (1, False)): kit27.bird(A + 'bird-%d.png' % i, 18, up)
F = 36
import numpy as np; sys.path.insert(0, 'prod/lib'); import s1lib as L
from scipy import ndimage as ndi
LB = [1440, 220, 480, 220]                                          # x, y, w, h (plate px): both birds' paths with margin
P = L.load(A + 'plate.png'); c = P[LB[1]:LB[1] + LB[3], LB[0]:LB[0] + LB[2]]
sky = np.median(c[c.sum(2) > np.percentile(c.sum(2), 60)], 0)      # the pale sky
dist = np.abs(c - sky).sum(2); al = np.clip((dist - 30) / 25, 0, 1); al = ndi.gaussian_filter(np.maximum(al, ndi.binary_fill_holes(al > 0.5)), 0.6)
L.save_rgba(c, al, [0, 0, LB[2], LB[3]], A + 'leaves.png'); print('leaves px', int((al > 0.5).sum()), 'sky', np.round(sky))
box = json.load(open(A + 'rooster-box.json')) if False else [1728, 508, 388, 412]
names = ['crow', 'crowT', 'rest', 'up1', 'down1']
sched = [[0, 'rest'], [3, 'up1'], [9, 'crow'], [15, 'crowT'], [21, 'crow'], [27, 'down1'], [33, 'rest']]
def flap(ph): return [[f, 'b%d' % ((f // 3 + ph) % 2)] for f in range(0, F, 3)]
S = {'cut': 'S1-27', 'frames': F, 'iw': 3344, 'ih': 1882,
     'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': F, 'z': 1.03, 'cx': 0.5, 'cy': 0.5, 'ease': 'lin'}],
     'layers': [{'id': 'plate', 'src': 'plate.png'},
                {'id': 'mist', 'src': 'mist.png', 'box': [500, 860], 'slide': [[0, 0, 0], [F, 40, 0]]},
                {'id': 'bird1', 'box': [1560, 330], 'states': {'b0': 'bird-0.png', 'b1': 'bird-1.png'}, 'sched': flap(0), 'slide': [[0, 0, 0], [F, 150, -14]]},
                {'id': 'bird2', 'box': [1500, 372], 'states': {'b0': 'bird-0.png', 'b1': 'bird-1.png'}, 'sched': flap(1), 'slide': [[0, 0, 0], [F, 132, -8]]},
                {'id': 'leaves', 'src': 'leaves.png', 'box': LB},
                {'id': 'rooster', 'figure': True, 'box': box, 'states': {n: 'rooster-%s.png' % n for n in names}, 'sched': sched}]}
json.dump(S, open(D + 'spec.json', 'w'), indent=1)
if '--render' in sys.argv:
    import s1comp; s1comp.render(s1comp.build(D + 'spec.json', 'video/s1-prod/s1-27', A), 'render/cuts/S1-27.mp4')
