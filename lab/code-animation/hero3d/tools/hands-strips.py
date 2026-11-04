#!/usr/bin/env python3
"""Review set for the hands clip: one strip per beat, hand zooms, armpit and sleeve crops through the lift, phone size."""
import subprocess, sys
S = lambda *a: subprocess.run([sys.executable, 'tools/strip.py', *a, 'clip=hands'], check=True, stdout=subprocess.DEVNULL)
F = 'crop=60,260,1020,1500'
S('shots/hands-strip-wave.png', 'smooth', '28-82:4', 'h=420', 'cols=7', F)
S('shots/hands-strip-point.png', 'smooth', '96-152:4', 'h=420', 'cols=7', F)
S('shots/hands-strip-thumb.png', 'smooth', '152-200:4', 'h=420', 'cols=7', F)
S('shots/hands-strip-chin.png', 'smooth', '206-268:5', 'h=420', 'cols=7', F)
S('shots/hands-strip-talk.png', 'smooth', '272-388:9', 'h=420', 'cols=7', F)
S('shots/hands-strip-shrug.png', 'smooth', '392-436:4', 'h=420', 'cols=6', F)
S('shots/hands-strip-twos.png', 'twos', '30-45', 'h=420', 'cols=8', F)
S('shots/hands-lift-right.png', 'smooth', '30-44:2,70-84:2', 'crop=60,620,560,1120', 'h=300', 'cols=8')
S('shots/hands-lift-left.png', 'smooth', '100-114:2,134-148:2', 'crop=520,620,1020,1120', 'h=300', 'cols=8')
S('shots/hands-zoom-wave.png', 'smooth', '50,56,62', 'crop=120,420,520,820', 'h=720', 'cols=3')
S('shots/hands-zoom-point.png', 'smooth', '118,126', 'crop=620,760,1000,1100', 'h=720', 'cols=2')
S('shots/hands-zoom-thumb.png', 'smooth', '172,180', 'crop=300,780,640,1120', 'h=720', 'cols=2')
S('shots/hands-zoom-chin.png', 'smooth', '226,240', 'crop=430,560,730,860', 'h=720', 'cols=2')
S('shots/hands-zoom-talk.png', 'smooth', '330,360', 'crop=220,900,860,1260', 'h=420', 'cols=2')
S('shots/hands-zoom-shrug.png', 'smooth', '412', 'crop=20,900,1060,1260', 'h=420', 'cols=1')
S('shots/hands-phone.png', 'smooth', '0,56,126,180,232,330,412', 'h=640', 'cols=7')
# before and after, one raise: the old frames were kept in shots/hands-before/
from PIL import Image, ImageDraw
fr = [30, 34, 38, 42, 46, 50, 54]
box = (40, 300, 640, 1400)
H = 420
W = round(600 * H / 1100)
sheet = Image.new('RGB', (W * len(fr) + 4 * (len(fr) - 1), H * 2 + 4), (30, 30, 30))
for r, d in enumerate(['shots/hands-before', 'shots/hands-frames/smooth']):
    for i, n in enumerate(fr):
        im = Image.open(f'{d}/f{n:04d}.png').convert('RGB').crop(box).resize((W, H), Image.LANCZOS)
        ImageDraw.Draw(im).text((6, 4), ('before ' if r == 0 else 'after ') + str(n), fill=(200, 0, 0))
        sheet.paste(im, (i * (W + 4), r * (H + 4)))
sheet.save('shots/hands-raise-before-after.png')
