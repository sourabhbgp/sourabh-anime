"""MEDIUM frames: N4-02 M-glass, N4-05 (M-glass with R7's fist, per the coordinator: no R6), N4-08 M-strain, N4-10 M-call (R7 plate with S3-10a's head, so the room, hall, glass and strip are the night ones) and its graded mouth set.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/s4_medium.py"""
import os, sys, json, shutil
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
LAMP = [(325, 1060, 430, 480, 1.0)]; FACE = [(190, 1240, 300, 340, .82)]; HAND = [(1000, 1800, 260, 170, .25)]
def gm(a): return n.grade(a, LAMP, gain=(.68, .58, .60), lift=(20, 12, 12), warm=(.94, 1.0, 1.03), extra=FACE + HAND)
glass = f.up('R5f-M-glass', 'N4-02-M-glass-raw'); strain = f.up('R7-M-strain', 'N4-08-M-strain-raw')
glass = n.bindi(glass, 167, 1171); strain = n.bindi(strain, 175, 1127)
g = gm(glass); print('N4-02', n.stats(g)); n.save('N4-02-M-glass', g)
g = gm(strain); print('N4-08', n.stats(g)); n.save('N4-08-M-strain', g)
hand = n.poly(glass.shape, [(860, 1640), (1160, 1640), (1160, 1800), (1130, 1900), (860, 1900)], 6)[..., None]
look = glass * (1 - hand) + strain * hand; g = gm(look); print('N4-05', n.stats(g)); n.save('N4-05-M-look', g)
s = cv2.imread(os.path.join(n.UP, 'S3-10a.png')).astype(np.float32)
head = n.poly(s.shape, [(0, 960), (190, 960), (262, 1040), (296, 1130), (328, 1220), (336, 1320), (320, 1470), (250, 1530), (0, 1530)], 5)[..., None]
call = strain * (1 - head) + s * head; g = gm(call); print('N4-10', n.stats(g)); n.save('N4-10-M-call', g)
D = os.path.join(n.PRJ, 'video-lip/mouths/N4-10-M-call'); S = os.path.join(n.PRJ, 'video-lip/mouths/S3-10a'); os.makedirs(D, exist_ok=True)
b = json.load(open(os.path.join(S, 'box.json'))); x, y, w = b['box']; b['panel'] = 'N4-10-M-call.png'; json.dump(b, open(os.path.join(D, 'box.json'), 'w'), indent=1)
for m in ('closed', 'slight', 'open', 'round', 'ee'):
    i = cv2.imread(os.path.join(S, m + '.png'), cv2.IMREAD_UNCHANGED); fr = call.copy(); r = cv2.resize(i[..., :3], (w, w)) if i.shape[0] != w else i[..., :3]; fr[y:y + w, x:x + w] = r
    o = np.clip(gm(fr)[y:y + w, x:x + w] + .5, 0, 255).astype(np.uint8); o = cv2.resize(o, (i.shape[1], i.shape[0]))
    if i.shape[2] == 4: o = np.dstack([o, i[..., 3]])
    cv2.imwrite(os.path.join(D, m + '.png'), o)
