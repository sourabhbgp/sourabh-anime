#!/usr/bin/env python3
"""S1-10 FACE-N: rest 1.6 (one blink) / the far bark: eyes snap left through two drawn frames, eyes only 0.5 / hope
arrives in 12 frames through two in-betweens (brows, then lips part), hold 1.9 / eyes dart further left, hold 1.0.
Push 1.00 to 1.12. The breath stops on the bark. 5.5 s = 132 frames.
Run: prod/cuts/py build.py ; prod/cuts/render.sh s1-10 S1-10"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from face import *
HERE = os.path.dirname(os.path.abspath(__file__))        # (face.py exports its own HERE)
N = 132; BARK = 38
UPPER = [(0, None), (17, 'blink_half-EYES'), (18, 'blink_shut-EYES'), (20, 'blink_half-EYES'), (21, None),
         (BARK, 'snap_ib-EYES'), (BARK + 1, 'snap_ib2-EYES'), (BARK + 2, 'snap-EYES'),
         (52, 'hope_ib0-UPPER'), (56, 'hope_ib-UPPER'), (60, 'hope-UPPER'), (108, 'listen2-UPPER')]
LOWER = [(0, None), (56, 'hope_ib-LOWER'), (60, 'hope-LOWER')]
def cam(f): u = f / (N - 1); return lerp(1.00, 1.12, u), lerp(0.50, 0.555, u), lerp(0.50, 0.47, u)
def breath(f):                      # 3 px (2x) up and back over 4.4 s; frozen from the bark on (she holds her breath)
    t = min(f, BARK) / FPS; return -1.5 * (1 - math.cos(2 * math.pi * t / 4.4))
build(HERE, 'S1-10', N, UPPER, LOWER, cam, breath)
