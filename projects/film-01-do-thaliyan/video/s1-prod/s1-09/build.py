#!/usr/bin/env python3
"""S1-09 LAP (KEY): the LAP-N plate (her lap and hands are part of the plate), push 1.00 to 1.08. The thumb of the upper
hand strokes out and back: drawn states T1, T2, T3 (prod/cuts/S1-09/states.py) swapped hard on frame numbers through
one fixed mask. Thin steam at the top. 2.6 s = 62 frames.
Run: prod/cuts/py build.py ; prod/cuts/render.sh s1-09 S1-09"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path.insert(0, os.path.join(HERE, '../g3lib')); sys.path.insert(0, os.path.join(PROJ, 'prod/cuts'))
from engine import *; import g3tools as T
from PIL import Image
N = 62; SRC = os.path.join(PROJ, 'prod/cuts/S1-09')
c = Cut(HERE, 'S1-09', N, T.PW, T.PH)
Image.open(os.path.join(SRC, 'plate.png')).save(os.path.join(HERE, 'assets/plate.jpg'), quality=95)
B = json.load(open(os.path.join(SRC, 'out/box.json')))
for n in ('T1', 'T2', 'T3'): shutil.copy(os.path.join(SRC, 'out/%s.png' % n), os.path.join(HERE, 'assets/thumb-%s.png' % n))
c.img('plate', 'plate.jpg', 0, 0, on=True)
# still 0.5 s; stroke out (eased: quick start, slow arrival), held, and back; still
SCHED = [(0, None), (12, 'T1'), (16, 'T2'), (21, 'T3'), (30, 'T2'), (36, 'T1'), (42, None)]
c.seq('thumb', {n: 'thumb-%s.png' % n for n in ('T1', 'T2', 'T3')}, B['x'], B['y'], SCHED)
c.steam('st', 1500, 470, 250, 540, 0.0, 0.38)
for f in range(N):
    u = f / (N - 1); c.cam(f, lerp(1.00, 1.08, u), 0.50, lerp(0.50, 0.57, u))
c.write()
