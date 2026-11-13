#!/usr/bin/env python3
"""S1-11 POV (CAM + LAYERS): the POV-N plate, one hold with a push 1.00 to 1.08. Steam on his plate (kit sprites), one
neem spray close to the lens at the top left (a real foreground object: its own whole layer, kit drawing
prod/cuts/kit/neem-spray.png) that hangs still and stirs from 1.3 s (the WHOLE layer turns a little about its twig).
No mist. The far light is steady. 2.5 s = 60 frames.
Run: prod/cuts/py build.py ; prod/cuts/render.sh s1-11 S1-11"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path.insert(0, os.path.join(HERE, '../g3lib')); sys.path.insert(0, os.path.join(PROJ, 'prod/cuts'))
from engine import *; import g3tools as T
from PIL import Image, ImageEnhance
N = 60
c = Cut(HERE, 'S1-11', N, T.PW, T.PH)
T.plate2x(os.path.join(PROJ, 'prod/masters/POV-N.png'), os.path.join(PROJ, 'prod/cuts/S1-11/plate.png'))
Image.open(os.path.join(PROJ, 'prod/cuts/S1-11/plate.png')).save(os.path.join(HERE, 'assets/plate.jpg'), quality=95)
# spray: trimmed to its alpha box, darkened for a leaf close to the lens at night
sp = Image.open(os.path.join(PROJ, 'prod/cuts/kit/neem-spray.png')).convert('RGBA'); bb = sp.getbbox(); sp = sp.crop(bb)
r, g, b, a = sp.split(); rgb = ImageEnhance.Brightness(Image.merge('RGB', (r, g, b))).enhance(0.75)
sp = Image.merge('RGBA', (*rgb.split(), a)); sp.save(os.path.join(HERE, 'assets/neem.png'))
SW = 1150; SH = SW * sp.height / sp.width; twig_x = (690 - bb[0]) / sp.width * SW     # the twig enters at the top of the drawing
SX, SY = 330 - twig_x, -150
c.img('plate', 'plate.jpg', 0, 0, on=True)
c.steam('st1', 2790, 1575, 300, 660, 0.0, 0.50)
c.steam('st2', 3090, 1560, 220, 480, 1.9, 0.42)
c.img('neem', 'neem.png', SX, SY, SW, SH, 'filter:blur(4px);', origin=(twig_x, 0))
STIR = 1.3
for f in range(N):
    t = f / FPS; u = f / (N - 1)
    c.cam(f, lerp(1.00, 1.08, u), lerp(0.50, 0.53, u), lerp(0.50, 0.52, u))
    rot = 0.12 * math.sin(2 * math.pi * t / 5.0)                         # hanging almost still
    if t > STIR:                                                       # the stir: one soft push of air, then it swings back
        v = t - STIR; rot += 1.5 * smooth(v / 0.5) * math.sin(2 * math.pi * v / 2.3) * math.exp(-v / 2.4)
    c.set(f, 'neem', 1, 0, 0, rot)
c.write()
