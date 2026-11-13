"""Fix round 1 (check-G3 item 2): the dart eyes ('listen2') and the half-lid frame after them ('lidhalf2') are single
edits of a tight eye crop of the HOPE drawing (crop-eyes-hope.png), so the eye openings are the hope eyes: same size,
only the irises (and, in lidhalf2, the upper lids) move. Each edit is fitted whole (scale + shift) on the crop outside
the eyes and put back into the hope state as a registered cell: reg/listen2.png, reg/lidhalf2.png (for patches.py)."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
x0, y0, x1, y1 = json.load(open('crop-eyes.json'))['box2x']; w, h = x1 - x0, y1 - y0
H = T.load('chk/state-hope.png'); ref = H[y0:y1, x0:x1]
zone = np.ones((h, w), bool); zone[int(h*0.36):int(h*0.86), int(w*0.08):int(w*0.40)] = False; zone[int(h*0.30):int(h*0.82), int(w*0.52):int(w*0.90)] = False
zone[:10] = zone[-10:] = False; zone[:, :10] = zone[:, -10:] = False
for src, name in (('eyes-listen2.png', 'listen2'), ('eyes-lidhalf2.png', 'lidhalf2')):
    a = T.load(src, (w, h)); (s, dx, dy, e), b = T.fit_sim(ref, a, zone, np.arange(0.98, 1.0201, 0.0025))
    b = T.tone(b, ref, zone.astype(np.float32), sig=30)
    out = H.copy(); out[y0:y1, x0:x1] = b; T.save(out, 'reg/%s.png' % name)
    print(name, 'scale %.4f shift %.2f,%.2f err %.2f' % (s, dx, dy, e))
