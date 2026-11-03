#!/usr/bin/env python3
"""The review set for a render: one strip per beat, 2x joint crops, phone size, frame-difference numbers."""
import subprocess, sys
from PIL import Image, ImageChops, ImageStat
S = lambda *a: subprocess.run([sys.executable, 'tools/strip.py', *a], check=True, stdout=subprocess.DEVNULL)
F = '120,150,960,1300'
S('shots/anim-strip-alive.png', 'smooth', '0-52:4', 'h=420', 'cols=7', f'crop={F}')
S('shots/anim-strip-blink.png', 'smooth', '40-56', 'crop=240,500,840,760', 'h=170', 'cols=6')
S('shots/anim-strip-look-right.png', 'smooth', '50-90:3', 'h=420', 'cols=7', f'crop={F}')
S('shots/anim-strip-look-left.png', 'smooth', '92-132:3', 'h=420', 'cols=7', f'crop={F}')
S('shots/anim-strip-nod-tilt.png', 'smooth', '132-156:2', 'h=420', 'cols=7', f'crop={F}')
S('shots/anim-strip-talk.png', 'smooth', '152-236:6', 'h=420', 'cols=8', f'crop={F}')
S('shots/anim-strip-mouth.png', 'smooth', '152-234:2', 'crop=380,780,700,1040', 'h=160', 'cols=14')
S('shots/anim-strip-laugh.png', 'smooth', '238-320:3', 'h=420', 'cols=7', f'crop={F}')
S('shots/anim-strip-ha.png', 'smooth', '246-272', 'crop=120,150,960,1100', 'h=300', 'cols=9')
S('shots/anim-strip-laugh-twos.png', 'twos', '246-272:2', 'crop=120,150,960,1100', 'h=300', 'cols=7')
S('shots/anim-strip-twos.png', 'twos', '56-71', 'h=420', 'cols=8', f'crop={F}')
S('shots/anim-crop-neck.png', 'smooth', '0,62,72,84,114,142,178,210', 'crop=300,840,780,1120', 'h=560', 'cols=4')
S('shots/anim-crop-face.png', 'smooth', '0,64,72,84,96,112,118,140', 'crop=240,250,840,1050', 'h=800', 'cols=4')
S('shots/anim-phone.png', 'smooth', '0,58,72,84,112,142,178,210,252,258,290,320', 'h=640', 'cols=6')
g = lambda f: Image.open(f'shots/anim-frames/smooth/f{f:04d}.png').convert('L')
N = len(__import__('glob').glob('shots/anim-frames/smooth/f*.png'))
fr = [g(i) for i in range(N)]
d = [ImageStat.Stat(ImageChops.difference(fr[i], fr[(i + 1) % N])).mean[0] for i in range(N)]
srt = sorted(d)
print('seam last->0', round(d[-1], 3), 'median', round(srt[N // 2], 3), 'max', round(srt[-1], 3))
print('biggest steps', sorted(sorted(range(N), key=lambda i: d[i])[-8:]))
