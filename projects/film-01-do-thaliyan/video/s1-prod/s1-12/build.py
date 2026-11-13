#!/usr/bin/env python3
"""S1-12 DOG (KEY): the DOG-N plate, push 1.00 to 1.05. The dog is one cel layer of drawn states (prod/cuts/S1-12/
layers.py: body always the K0 drawing, head and neck per state), swapped hard on frame numbers.
Awake 0.6, bark 0.5 (rise, open, close, drop), listens 0.9 (one ear turns), settles 1.0 (two in-betweens, head on
paws). 3.0 s = 72 frames. No moving background (no wind in the scene).
Run: prod/cuts/py build.py ; prod/cuts/render.sh s1-12 S1-12"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path.insert(0, os.path.join(HERE, '../g3lib')); sys.path.insert(0, os.path.join(PROJ, 'prod/cuts'))
from engine import *; import g3tools as T
from PIL import Image
N = 72; SRC = os.path.join(PROJ, 'prod/cuts/S1-12')
c = Cut(HERE, 'S1-12', N, T.PW, T.PH)
Image.open(os.path.join(SRC, 'plate.png')).save(os.path.join(HERE, 'assets/plate.jpg'), quality=95)
B = json.load(open(os.path.join(SRC, 'out/box.json')))
NAMES = ['K0', 'B1', 'B2', 'E1', 'S1', 'S2', 'S3']
for n in NAMES: shutil.copy(os.path.join(SRC, 'out/dog-%s.png' % n), os.path.join(HERE, 'assets'))
c.img('plate', 'plate.jpg', 0, 0, on=True)
SCHED = [(0, 'K0'), (14, 'B1'), (16, 'B2'), (22, 'B1'), (24, 'K0'),        # bark: rise, open (held 6), close, drop
         (31, 'E1'), (45, 'K0'),                                           # listens: the ear turns, and back
         (48, 'S1'), (52, 'S2'), (57, 'S3')]                               # settles: head down on the paws
c.seq('dog', {n: 'dog-%s.png' % n for n in NAMES}, B['x'], B['y'], SCHED)
for f in range(N):
    u = f / (N - 1); c.cam(f, lerp(1.00, 1.05, u), lerp(0.50, 0.53, u), lerp(0.50, 0.54, u))
c.write()
