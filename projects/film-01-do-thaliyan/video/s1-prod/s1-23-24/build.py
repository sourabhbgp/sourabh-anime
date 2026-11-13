#!/usr/bin/env python3
"""S1-23/24 HAND (KEY), ONE shot: the stranger is a forearm and a hand only. Camera travels right 6% with the wrist,
zoom 1.04 to 1.10. Layers (prod/cuts/S1-23-24/layers.py): the cut's fixed plate, a soft black shadow layer, the arm cel.
 0.0  the K2 arm cel slides in from the left edge at a tired man's natural reach (0.8 s, easing to a stop), warm lit
      from its first frame, its shadow under it, never ahead of the fingers
 0.9  it comes down beside the rim and stops (in-between, then DIP): asking leave. No hover, no tremor
 1.7  two fingertips rest on the rim (in-between, then K3)
 2.4  the fingers pinch the edge of the roti (two in-betweens, then K4)
 4.1  picture fades to black over the last 12 frames
Fix round 1: the plate is plate-cold.png (cold food, prod/cuts/S1-23-24/cold.py) and the arm layers are out-cold/.
4.6 s = 110 frames. Run: prod/cuts/py build.py ; prod/cuts/render.sh s1-23-24 S1-23-24"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path.insert(0, os.path.join(HERE, '../g3lib')); sys.path.insert(0, os.path.join(PROJ, 'prod/cuts'))
from engine import *; import g3tools as T
from PIL import Image
N = 110; SRC = os.path.join(PROJ, 'prod/cuts/S1-23-24')
c = Cut(HERE, 'S1-23-24', N, T.PW, T.PH)
Image.open(os.path.join(SRC, 'plate-cold.png')).save(os.path.join(HERE, 'assets/plate.jpg'), quality=95)
B = json.load(open(os.path.join(SRC, 'out-cold/box.json')))
NAMES = ['K2T', 'IBA', 'DIP', 'IBB', 'K3', 'IBC', 'IBD', 'K4']
for n in NAMES:
    for k in ('arm', 'sh'): shutil.copy(os.path.join(SRC, 'out-cold/%s-%s.png' % (k, n)), os.path.join(HERE, 'assets'))
c.img('plate', 'plate.jpg', 0, 0, on=True)
SCHED = [(0, 'K2T'), (22, 'IBA'), (25, 'DIP'), (41, 'IBB'), (45, 'K3'), (58, 'IBC'), (64, 'IBD'), (70, 'K4')]
ARRIVE, D = 19, 1120                                     # the reach: 560 px (1x) in 0.8 s, easing to a stop
def slide(f): return (-D * (1 - ease_out(f / ARRIVE)), 0) if f < ARRIVE else (0, 0)
c.seq('sh', {n: 'sh-%s.png' % n for n in NAMES}, B['x'], B['y'], SCHED, slide)
c.seq('arm', {n: 'arm-%s.png' % n for n in NAMES}, B['x'], B['y'], SCHED, slide)
c.dust('d', (1900, 300, 3300, 1250), 5, size=7, op=0.30)
c.fade_black(98, 110)
for f in range(N):
    u = f / (N - 1); w = 0.65 * ease_out(f / 30) + 0.35 * u        # the camera goes with the wrist, then only creeps
    c.cam(f, lerp(1.04, 1.10, u), lerp(0.481, 0.541, w), lerp(0.56, 0.60, u))
c.write()
