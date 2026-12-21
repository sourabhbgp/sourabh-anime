"""S6-3 round 5: 174 frames (5.80 s), frame 0 = the cut into the morning (10.00 in cues-s6-r5.json). Mouths set from the level and vowel of line-subah in s6-r5, frame by frame."""
def T(s): return [(int(k),v) for k,v in (p.split(':') for p in s.split())]
N=174
# RIGHT hand: the toss (as round 1), the small hop on "over". LEFT hand: five drawings to the door, flat on it from 168 (5.60), 6 frames
HAND=T('0:3-02 5:e-rest 8:e-mid 12:e-lift 16:e-mid 19:e-rest 24:3-02  107:e-mid 112:e-rest 118:3-02  158:dA 160:dB 162:3-04 165:3-05 168:3-06')
# h half, o round, W open, - shut (the still's smile)
MOUTH=T('0:-  42:h 44:W 46:h 48:W 54:h 57:-   68:h 71:o 74:- 75:W 78:o 80:W 83:h 90:-   104:h 106:W 108:h 110:o 114:h 115:W 118:h 121:-   133:W 135:h 140:W 143:h 148:-')
# he looks down at the ball for "ek over", up again before "mere saath"; one blink while he waits
EYE=T('0:- 100:half 123:-  150:half 151:shut 153:half 154:-')
TOSSES=[dict(start=5,up=13.5,down=24.,top=1084.,end=24,**{'from':'e-lift'}),dict(start=107,up=109.5,down=116.9,top=1270.,end=118,**{'from':'e-mid'})]
