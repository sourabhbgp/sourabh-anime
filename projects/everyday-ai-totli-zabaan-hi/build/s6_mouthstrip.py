"""Scene 6 G1 check: mouth crops per talking shot, every 2nd frame, labelled with the state. Writes build/s6/ms-<shot>.png"""
import sys, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_s6 as m
FACE = {'T3': ((445, 795), 'toddler', 84, 152), 'T4': ((500, 895), 'mummy1', 276, 396), 'T5': ((542, 740), 'mummy2a', 426, 468), 'T7': ((515, 963), 'mummy2b', 512, 548)}
for n in (sys.argv[1:] or FACE):
    (fx, fy), tr, a, b = FACE[n]; S = [s for s in m.SHOTS if s['n'] == n][0]; tiles = []
    for f in range(a, b + 1, 2):
        img = m.frame(f); _, M, k = m.shot_frame(S, f)
        x, y = M[0, 0] * fx * k + M[0, 2], M[1, 1] * fy * k + M[1, 2]; R = 70 if n == 'T5' else 140
        t = img[int(y - R):int(y + R), int(x - R):int(x + R)]; t = cv2.resize(t, (200, 200))
        cv2.putText(t, '%d s%d' % (f, m.TRACK[tr][f]), (4, 18), 0, .55, (0, 255, 255), 1); tiles.append(t)
    while len(tiles) % 10: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(m.ST + 'ms-%s.png' % n, np.vstack([np.hstack(tiles[i:i + 10]) for i in range(0, len(tiles), 10)]))
