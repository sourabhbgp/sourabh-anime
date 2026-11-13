#!/usr/bin/env python3
"""S1-08 BULB (CAM): the BULB-N plate, push 1.00 to 1.06, two drawn moths (kit sprites of the S1-06 pilot), one lands
on the wall at 1.1 s and folds its wings, bulb glow breathing (never a flicker), dust in the light. 2.0 s = 48 frames.
Run: python3 build.py ; then (holding /tmp/s1-render.lock)
     npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/cuts/S1-08.mp4 ."""
import math, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path.insert(0, os.path.join(HERE, '../g3lib')); sys.path.insert(0, os.path.join(PROJ, 'prod/cuts'))
from engine import *; import g3tools as T
from PIL import Image
N = 48
c = Cut(HERE, 'S1-08', N, T.PW, T.PH)
T.plate2x(os.path.join(PROJ, 'prod/masters/BULB-N.png'), os.path.join(PROJ, 'prod/cuts/S1-08/plate.png'))
Image.open(os.path.join(PROJ, 'prod/cuts/S1-08/plate.png')).save(os.path.join(HERE, 'assets/plate.jpg'), quality=95)
for k in range(3): shutil.copy(os.path.join(HERE, '../s1-06/assets/moth-%d.png' % k), os.path.join(HERE, 'assets'))
c.img('plate', 'plate.jpg', 0, 0, on=True)
BX, BY = 2296, 876                      # the bulb's filament (2x plate px)
LAND = (2006, 1052); LAND_F = 26        # the wall spot, lower left of the bulb; 1.1 s
MW = (96, 82)                           # moth widths: A lands, B keeps circling
c.div('msh', LAND[0] - 46, LAND[1] - 8, 92, 40, 'shadow')
for m in ('a', 'b'):
    for k in range(3): c.img('m%s%d' % (m, k), 'moth-%d.png' % k, 0, 0, MW[0] if m == 'a' else MW[1], None, 'filter:brightness(0.95);', origin=((MW[0] if m == 'a' else MW[1]) / 2, 40))
c.glow('glow', BX, BY, 560, base=0.11)
c.dust('d', (1500, 500, 3000, 1500), 8, size=8, op=0.40)
TAU = 2 * math.pi
def orbit(t, rx, ry, ph, cx, cy):
    x = cx + rx * math.sin(TAU * t / 4.3 + ph) + 0.3 * rx * math.sin(TAU * t / 1.9 + 2 * ph)
    y = cy + ry * math.cos(TAU * t / 3.4 + ph) + 0.25 * ry * math.sin(TAU * t / 2.3 + ph)
    return x, y
def pa(t):                               # moth A: circling, then drawn to the wall spot over the last 0.55 s
    x, y = orbit(t, 250, 170, 0.3, BX - 60, BY + 40)
    u = smooth((t - (LAND_F / FPS - 0.55)) / 0.55)
    return lerp(x, LAND[0], u), lerp(y, LAND[1], u)
def pb(t): return orbit(t, 200, 150, 2.6, BX + 90, BY - 30)
for f in range(N):
    t = f / FPS; u = f / (N - 1)
    c.cam(f, lerp(1.00, 1.06, u), lerp(0.50, 0.56, u), lerp(0.50, 0.48, u))
    # moth B: wings up / down on twos
    x, y = pb(t); vx = pb(t + 0.02)[0] - x
    c.set(f, 'mb%d' % ((f // 2) % 2), 0.92, x - MW[1] / 2, y - 40, 0, 1 if vx > 0 else -1)
    # moth A
    if f < LAND_F:
        x, y = pa(t); vx = pa(t + 0.02)[0] - x
        c.set(f, 'ma%d' % ((f // 2 + 1) % 2), 0.92, x - MW[0] / 2, y - 40, 0, 1 if vx > 0 else -1)
    else:                                # landed: wings down for 2 frames, then folded; head up the wall
        k = 1 if f < LAND_F + 2 else 2
        c.set(f, 'ma%d' % k, 0.92, LAND[0] - MW[0] / 2, LAND[1] - 40, 58, -1)
        c.set(f, 'msh', 0.16 if k == 2 else 0.10)
c.write()
