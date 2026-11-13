"""spec for S1-37. Camera = the background's camera (55% of the 1.00 to 1.06 push), fixed on his eyes; the character
layers take the rest as a whole-layer scale about his eyes (S1-30's scheme, so the gate can measure the plate).
Mouth schedule: measured on stems-v3/s1-voice.wav (spectrum per half frame), cut time 103.5 s = f0."""
from f7 import *
import json
W, H = 3344, 1882; N = 86
PJ = json.load(open(D + 'patches.json'))['zones']
EX, EY = 1370, 720                      # between his eyes, plate px
ex, ey = EX / W, EY / H
zb, zc = 1.06 ** .55, 1.06 ** .45
cam = [dict(f=0, z=1.0, cx=0.5, cy=0.5), dict(f=N, z=round(zb, 5), cx=round(ex - (ex - .5) / zb, 5), cy=round(ey - (ey - .5) / zb, 5), ease='lin')]
ch = dict(slide=[[0, 0, 0], [19, 0, 0], [35, 0, -1.8, 'smooth'], [N, 0, 0.4, 'smooth']],   # breath in after the eyes lift, out over the line
          scale=[[0, 1.0], [N, round(zc, 5), 'lin']], origin=[EX, EY])
MOUTH = [[0, None], [19, 'closed'],
         [41, 'slight'],   # b releases 105.22: "ee", then the s of bees and the s of saal (to 105.63)
         [51, 'aa'],       # saal: aa 105.64 to 105.78
         [55, 'slight'],   # l
         [57, 'o'],        # ho 105.87 to 106.03
         [60, 'slight'],   # g closure 106.04 to 106.07
         [62, 'slight'],   # ga (r1: aa was too big, the stem has no open vowel here)
         [64, 'slight'],   # ye, then the short a of Amma
         [67, 'closed'],   # mm 106.28 to 106.42
         [70, 'aa'],       # maa from 106.43, dying away to 106.8
         [76, 'slight']]   # tail of the aa (r1: from f76, -35 dB); the cut (f86) lands on the half open mouth
lay = [dict(id='bg', src='BG-VFACE.png', box=[0, 0, W, H]),
       dict(id='char', states={'base': 'CHAR-base.png'}, sched=[[0, 'base']], box=[64, 96, 2072, 1786], figure=True, **ch),
       dict(id='up', box=PJ['UPPER'], states={'up': 'p-up-UPPER.png'}, sched=[[0, None], [19, 'up']], **ch),
       dict(id='lo', box=PJ['LOWER'], states={n: 'p-%s-LOWER.png' % n for n in ('closed', 'slight', 'aa', 'o')}, sched=MOUTH, **ch)]
json.dump(dict(cut='S1-37', frames=N, iw=W, ih=H, cam=cam, layers=lay), open(D + 'spec.json', 'w'), indent=1); print('ok', cam)
