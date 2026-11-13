"""FACE-N comp shared by S1-10 and S1-13 (FACE method of the S1-38-40 pilot). One flat picture: the FACE-N master with
the ONE locked head and body on it (prod/cuts/S1-10/CHAR.png), and feature patches (UPPER = brows + eyes, EYES = eyes
only, LOWER = mouth and chin) that are only ever swapped HARD in place on frame numbers: every frame is one drawing,
never a fade between two. The whole character layer (with its patches) breathes or sinks as one piece."""
import json, math, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path.insert(0, os.path.join(HERE, '../g3lib')); sys.path.insert(0, os.path.join(PROJ, 'prod/cuts'))
from engine import *; import g3tools as T
from PIL import Image
SRC = os.path.join(PROJ, 'prod/cuts/S1-10')
def build(here, cid, N, upper, lower, cam, shift):
    """upper / lower: [(frame, patch name or None)] (None = the base drawing). cam(f) -> (z, cx, cy). shift(f) -> dy px (2x)."""
    c = Cut(here, cid, N, T.PW, T.PH)
    Image.open(os.path.join(SRC, 'plate.png')).save(os.path.join(here, 'assets/plate.jpg'), quality=95)
    ch = Image.open(os.path.join(SRC, 'CHAR.png')); bb = ch.getbbox(); ch.crop(bb).save(os.path.join(here, 'assets/char.png'))
    man = json.load(open(os.path.join(SRC, 'patches/manifest.json')))['patches']
    used = sorted({n for _, n in upper + lower if n})
    c.img('plate', 'plate.jpg', 0, 0, on=True)
    c.img('char', 'char.png', bb[0], bb[1])
    for n in used:
        shutil.copy(os.path.join(SRC, 'patches/%s.png' % n), os.path.join(here, 'assets')); m = man[n]
        c.img(n, n + '.png', m['x'], m['y'])
    for f in range(N):
        dy = shift(f); c.set(f, 'char', 1, 0, dy)
        for sched in (upper, lower):
            n = pick(sched, f)
            if n: c.set(f, n, 1, 0, dy)
        c.cam(f, *cam(f))
    c.write()
    json.dump({'upper': upper, 'lower': lower}, open(os.path.join(here, 'timeline.json'), 'w'), indent=1)
