"""S1-28 round 1 look: 1:1 screen crops of the focus (woman, handle, water) at every drawing of stroke 1, and a strip."""
import sys, numpy as np; sys.path.insert(0, 'prod/lib'); import s1lib as L
fs = [0, 2, 4, 6, 8, 14, 18, 22]; fr = L.frames('render/cuts/S1-28.mp4', fs)
t = [fr[f][360:860, 1300:1660] for f in fs]
L.save(np.concatenate([np.concatenate(t[:4], 1), np.concatenate(t[4:], 1)], 0), 'prod/cuts/S1-28/chk-r1-focus.jpg')
L.strip('render/cuts/S1-28.mp4', list(range(0, 48, 2)), 'prod/cuts/S1-28/chk-r1-strip.jpg')
