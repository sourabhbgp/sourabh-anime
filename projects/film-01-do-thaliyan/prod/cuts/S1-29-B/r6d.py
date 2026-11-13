"""S1-29-B round 6 step 2d: the 13 drawings as one 'gif' layer, each pasted through ONE fixed feathered mask (the door
opening, 2 px inside the jambs, feather 2.5 px). Drawings: D1, D2b, D3, D4, D5 (r6c.py), G07 to G14 (r6a.py), all registered
on our jambs by r6b.py. Run: prod/lib/py prod/cuts/S1-29-B/r6d.py"""
import sys, json; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import numpy as np
from scipy import ndimage as ndi
from PIL import Image
from r1a import DR
from b1 import DOOR
D = 'prod/cuts/S1-29-B/'; A = D + 'assets/'; T = '/tmp/s1lib/s29b/r6/'
W, H = DR[2] - DR[0], DR[3] - DR[1]
DRAW = ['D1', 'D2b', 'D3', 'D4', 'D5'] + ['G%02d' % k for k in range(7, 14)] + ['G14b']
x0, y0 = DOOR[0] - DR[0] + 2, DOOR[1] - DR[1] + 2; x1, y1 = DOOR[0] + DOOR[2] - DR[0] - 2, DOOR[1] + DOOR[3] - DR[1] - 1
m = np.zeros((H, W), np.float32); m[y0:y1, x0:x1] = 1; m = ndi.gaussian_filter(m, 2.5); m[:y0 - 4] = 0
ref = np.asarray(Image.open(D + 'refR4-open.png').convert('RGB'), np.float32)
for n in DRAW:
    a = np.asarray(Image.open(T + 'reg-%s.png' % n).convert('RGB'), np.float32)
    Image.fromarray(np.dstack([np.clip(a, 0, 255), m[..., None] * 255]).astype(np.uint8), 'RGBA').save(A + 'gif-%s.png' % n)
    room = (slice(40, 110), slice(75, 140))   # top-left of the opening: room or leaf
    print(n, 'top-left patch mean', a[room].mean((0, 1)).round(1), 'ref', ref[room].mean((0, 1)).round(1))
Image.fromarray((m * 255).astype(np.uint8)).save(T + 'mask.png')
print('box', [DR[0], DR[1], W, H])
