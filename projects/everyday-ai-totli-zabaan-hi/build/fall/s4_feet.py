"""N4-07/09 feet from the foot end of the bed (v2, coordinator): R11c F-rest, R12b F-push. Up, MEDIUM-style night grade. F-push pasted on F-rest through the good foot's zone only, so the dead foot and room are identical. Run with lab/draw-test/.venv/bin/python; old v1 in board/chatgpt/s4-keys/rejects."""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
K = 1404 / 941; P = lambda pts: [(int(x * K), int(y * K)) for x, y in pts]
def g(a): return n.grade(a, [(1275, 560, 420, 460, 1.0)], gain=(.75, .57, .59), lift=(24, 14, 14), warm=(.95, 1, 1.03), extra=[(660, 1620, 760, 300, .52)])
r = f.up('R11c-F-rest', 'N4-07-F-rest-raw')
# v3: her head and shoulders (R11d, coordinator: a blanket over the pillow read as a covered body). Top band from R11d, feathered in the blanket; the feet stay R11c's so F-push still registers
h = f.up('R11d-F-rest', 'N4-07-F-rest-head-raw'); top = np.clip((int(760 * K) - np.arange(r.shape[0], dtype=np.float32)) / (60 * K), 0, 1)[:, None, None]; r = n.bindi((r * (1 - top) + h * top).astype(np.uint8), 721, 579, 12)
o = g(r); print('rest', n.stats(o)); n.save('N4-07-F-rest', o)
if os.path.exists(os.path.join(f.K, 'R12b-F-push.png')):
    p = f.up('R12b-F-push', 'N4-07-F-push-raw')
    z = n.poly(r.shape, P([(600, 860), (860, 860), (900, 1000), (880, 1260), (640, 1260), (580, 1100)]), 10)[..., None]
    o = g(r * (1 - z) + p * z); print('push', n.stats(o)); n.save('N4-07-F-push', o)
