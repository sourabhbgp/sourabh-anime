#!/usr/bin/env python3
"""S1-13 FACE-N (same head, same patches as S1-10; starts on S1-10's last drawing and last camera window): the lips
close through one in-between, hold 0.8 / the eyes come down as a 3 frame lid move, hold 1.2 / the breath out: brows
and mouth go heavy through two in-betweens while the whole figure sinks 2 px, hold to the end.
Push continues 1.12 to 1.18. 4.0 s = 96 frames.
Run: prod/cuts/py build.py ; prod/cuts/render.sh s1-13 S1-13"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../s1-10'))
from face import *
HERE = os.path.dirname(os.path.abspath(__file__))        # (face.py exports its own HERE)
N = 96; OUT = 48
UPPER = [(0, 'listen2-UPPER'), (19, 'lidhalf2-UPPER'), (21, 'down-UPPER'),       # fix round 1: both drawn from the hope eyes
        
         (OUT, 'heavy_ib-UPPER'), (OUT + 4, 'heavy_ib2-UPPER'), (OUT + 9, 'heavy-UPPER')]
LOWER = [(0, 'hope-LOWER'), (6, 'close_ib-LOWER'), (10, 'closed-LOWER'),
         (OUT, 'heavy_ib-LOWER'), (OUT + 4, 'heavy_ib2-LOWER'), (OUT + 9, 'heavy-LOWER')]
B0 = -1.5 * (1 - math.cos(2 * math.pi * (38 / FPS) / 4.4))          # where S1-10 left the held breath
def cam(f): u = f / (N - 1); return lerp(1.12, 1.18, u), lerp(0.555, 0.58, u), lerp(0.47, 0.455, u)
def sink(f): return B0 + (4.0 - B0) * smooth((f - OUT) / 14.0)       # the breath out: the figure settles 2 px on screen
build(HERE, 'S1-13', N, UPPER, LOWER, cam, sink)
