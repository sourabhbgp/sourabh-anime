"""S1-28 (PUMP whole, 48 f): layers + spec. Run b1.py first, then prod/lib/py prod/cuts/S1-28/build.py [--render]
plate = PUMP 2x with the painted handle taken out (plate-nohandle.png, from the DOWN edit's background).
woman = ONE figure layer, 2 drawings (card fallback 2: up / down, 12 f each, down on the squeak frames f6, f30),
each with its own handle. water = the full stream, its own layer, on with the down drawing. Contact shadow under
the sandals from the key drawing (multiply). Kit (code): mist band over the far fields, a smoke thread (kit steam)
above the house roof."""
import sys, json, numpy as np; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-27'); import s1lib as L, kit27
from scipy import ndimage as ndi
D = 'prod/cuts/S1-28/'; A = D + 'assets/'; W = '/tmp/s1lib/b3/'; F = 48
E = L.load(A + 'plate-nohandle.png')
st = {n: (L.load(W + '28-%s-fg.png' % n), np.load(W + '28-%s-m.npy' % n)) for n in ('up', 'down')}
U = np.maximum(st['up'][1], st['down'][1]); box = L.bbox(U)
for n, (X, m) in st.items(): b = L.save_rgba(X, m, box, A + 'woman-%s.png' % n)
Xw, wm = L.load(W + '28-water-fg.png'), np.load(W + '28-water-m.npy'); wbox = L.save_rgba(Xw, wm, L.bbox(wm), A + 'water.png')
# contact shadow: only around the sandals, from the key drawing
X, m = st['up']; Sh = L.shadow(X, E, m, reach=60); feetzone = np.zeros(Sh.shape, np.float32); feetzone[1340:1430, 2330:2620] = 1
Sh = 1 - (1 - Sh) * ndi.gaussian_filter(feetzone, 8); sbox = L.bbox((Sh < 0.995).astype(np.float32)); sb = L.save_shadow(Sh, sbox, A + 'shadow.png')
print('woman box', b, 'water box', wbox, 'shadow box', sb, 'shadow min %.3f' % Sh.min())
kit27.mist(A + 'mist.png', 2200, 260, rgb=(214, 216, 232), op=0.14)
sched = [[0, 'up'], [6, 'down'], [18, 'up'], [30, 'down'], [42, 'up']]
S = {'cut': 'S1-28', 'frames': F, 'iw': 3344, 'ih': 1882,
     'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': F, 'z': 1.02, 'cx': 0.5, 'cy': 0.5, 'ease': 'lin'}],
     'layers': [{'id': 'plate', 'src': 'plate-nohandle.png'},
                {'id': 'mist', 'src': 'mist.png', 'box': [700, 880], 'slide': [[0, 0, 0], [F, 36, 0]]},
                {'id': 'shadow', 'src': 'shadow.png', 'blend': 'multiply', 'box': sb[:2]},
                {'id': 'water', 'box': wbox[:2], 'states': {'on': 'water.png'}, 'sched': [[0, None], [6, 'on'], [18, None], [30, 'on'], [42, None]]},
                {'id': 'woman', 'figure': True, 'free': True, 'box': b, 'states': {'up': 'woman-up.png', 'down': 'woman-down.png'}, 'sched': sched}],
     'kit': {'steam': [{'x': 3200, 'y': 150, 'w': 70, 'h': 180, 'ph': 0.3, 'op': [[0, 0.35]]}]}}
json.dump(S, open(D + 'spec.json', 'w'), indent=1)
if '--render' in sys.argv:
    import s1comp; s1comp.render(s1comp.build(D + 'spec.json', 'video/s1-prod/s1-28', A), 'render/cuts/S1-28.mp4')
