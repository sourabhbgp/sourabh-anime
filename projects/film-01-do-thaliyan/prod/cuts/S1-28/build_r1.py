"""S1-28 round 1 (PUMP, 48 f): GIF approach. Run r1a.py .. r1e.py first, then prod/lib/py prod/cuts/S1-28/build_r1.py [--render]
plate = plate-nohandle.png (pivot stub repainted, r1d). woman = ONE figure layer, 7 drawings (key + 6 in-place edits
of it, poses from the 4x4 sprite sheet), each carrying the SAME rigid handle (cut once from the key, rotated about
the pivot only). Two strokes of 24 f, on twos, the push down fast, the return slower. water = its own layer, 5 drawn
states (trickle, thin, full with splash, thinning, last drops). Contact shadow, mist, smoke thread as round 0."""
import sys, json; sys.path.insert(0, 'prod/lib')
D = 'prod/cuts/S1-28/'; A = D + 'assets/'; F = 48
R = json.load(open('/tmp/s1lib/r28/r1e.json')); b, wb = R['box'], R['wbox']
one = [[0, 'key'], [2, 'd02'], [4, 'd03'], [6, 'd04'], [8, 'd06'], [14, 'd07'], [18, 'd08'], [22, 'key']]
wat = [[0, None], [4, 'd03'], [6, 'd04'], [8, 'd06'], [14, 'd07'], [18, 'd08'], [22, None]]
sched = one + [[f + 24, n] for f, n in one[1:]]          # stroke 2 = the same drawings from f26 (key held f22 to f25)
wsched = wat + [[f + 24, n] for f, n in wat[1:]]
S = {'cut': 'S1-28', 'frames': F, 'iw': 3344, 'ih': 1882,
     'cam': [{'f': 0, 'z': 1.0, 'cx': 0.5, 'cy': 0.5}, {'f': F, 'z': 1.02, 'cx': 0.5, 'cy': 0.5, 'ease': 'lin'}],
     'layers': [{'id': 'plate', 'src': 'plate-nohandle.png'},
                {'id': 'mist', 'src': 'mist.png', 'box': [700, 880], 'slide': [[0, 0, 0], [F, 36, 0]]},
                {'id': 'shadow', 'src': 'shadow.png', 'blend': 'multiply', 'box': [2328, 1312]},
                {'id': 'water', 'box': wb, 'states': {n: 'r1-water-%s.png' % n for n in ('d03', 'd04', 'd06', 'd07', 'd08')}, 'sched': wsched},
                {'id': 'woman', 'figure': True, 'free': True, 'box': b,
                 'states': {n: 'r1-woman-%s.png' % n for n in ('key', 'd02', 'd03', 'd04', 'd06', 'd07', 'd08')}, 'sched': sched}],
     'kit': {'steam': [{'x': 3200, 'y': 150, 'w': 70, 'h': 180, 'ph': 0.3, 'op': [[0, 0.35]]}]}}
json.dump(S, open(D + 'spec.json', 'w'), indent=1); print('woman', sched); print('water', wsched)
if '--render' in sys.argv:
    import s1comp; s1comp.render(s1comp.build(D + 'spec.json', 'video/s1-prod/s1-28', A), 'render/cuts/S1-28.mp4')
