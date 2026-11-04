"""Contact strip of every unique drawing of the named parts, composited over their plates.
usage: contact.py out.png part:y0,y1,x0,x1:w,h ..."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import *
rows = []
for arg in sys.argv[2:]:
    part, box, sz = arg.split(':')
    y0, y1, x0, x1 = [int(v) for v in box.split(',')]
    sz = tuple(int(v) for v in sz.split(','))
    pd = os.path.join(ROOT, 'anim', part)
    t = json.load(open(os.path.join(pd, 'timing.json')))
    pl = load(os.path.normpath(os.path.join(pd, t['plate'])))
    seen = []; ims = []
    for d in t['drawings']:
        if d['file'] in seen:
            continue
        seen.append(d['file'])
        st = [load(os.path.normpath(os.path.join(pd, s['path'])), 'RGBA') for s in t.get('static_layers', []) if d['file'][:2] in s.get('on', [])]
        c = comp(pl, st + [load(os.path.join(pd, d['file']), 'RGBA')])
        ims.append(resize(c[y0:y1, x0:x1], sz))
    r = np.concatenate(ims, 1)
    canvas = np.zeros((sz[1], 1600, 3)); canvas[:, :min(1600, r.shape[1])] = r[:, :1600]
    rows.append(canvas)
save(np.concatenate(rows, 0), sys.argv[1])
