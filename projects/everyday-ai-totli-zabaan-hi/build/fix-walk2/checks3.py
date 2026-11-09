"""walk3 picture checks: identical to walk2 except N5-08 after 96.817 (no second settle); per-frame vertical motion 2884..2921;
flash scan; frame count. Writes render/fix-walk/walk3-checks.json"""
import os, sys, json
HERE2 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE2), 'fix-walk'))
from walklib import *
RD = os.path.join(P, 'render/fix-walk')
w2 = read_frames(2580, 356, os.path.join(RD, 'film-FINAL5-walk2.mp4')); w3 = read_frames(2580, 356, os.path.join(RD, 'film-FINAL5-walk3.mp4'))
diff = [n for n in range(2580, 2936) if not np.array_equal(w2[n - 2580], w3[n - 2580])]
def shift(a, b):
    g = lambda im: cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (540, 960), interpolation=cv2.INTER_AREA).astype(np.float64)
    return 2 * cv2.phaseCorrelate(g(a), g(b), cv2.createHanningWindow((540, 960), cv2.CV_64F))[0][1]
mv = {n: round(shift(w3[n - 2581], w3[n - 2580]), 2) for n in range(2885, 2921)}
mv2 = {n: round(shift(w2[n - 2581], w2[n - 2580]), 2) for n in range(2885, 2921)}
L = {n: float(cv2.cvtColor(w3[n - 2580], cv2.COLOR_BGR2GRAY).mean()) for n in range(2580, 2936)}
flash = [n for n in range(2581, 2935) if (L[n] - L[n - 1]) * (L[n] - L[n + 1]) > 0 and min(abs(L[n] - L[n - 1]), abs(L[n] - L[n + 1])) > 1.0]
rep = dict(frames_differing_from_walk2=[diff[0], diff[-1], len(diff)] if diff else [], dy_per_frame_walk3=mv, dy_per_frame_walk2=mv2, flash_frames=flash)
json.dump(rep, open(os.path.join(RD, 'walk3-checks.json'), 'w'), indent=1)
print('differ from walk2:', rep['frames_differing_from_walk2'], 'flash', flash)
print('walk3 dy', mv); print('walk2 dy', mv2)
