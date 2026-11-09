"""N4-11 close frames: each raw up (x4), bindi to black, room outside head and shoulders masked to C-A. Prints the head offset against C-A (hair and ear band, ECC). Run with lab/draw-test/.venv/bin/python; arguments raw=name. Night light is already in the raws; a small lift keeps the numbers."""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
from s4_tear import tear, pts
K = 1404 / 941; P = lambda pts: [(int(x * K), int(y * K)) for x, y in pts]
HEAD = [(130, 500), (330, 500), (560, 540), (620, 700), (610, 880), (870, 960), (941, 1090), (941, 1300), (120, 1300), (140, 1050), (130, 800)]
HAND = [(520, 800), (760, 790), (941, 1010), (941, 1140), (700, 1110)]
ca = f.up('R1b-C-A', 'N4-11-C-A-raw')
def head_off(a):
    g0 = cv2.cvtColor(ca, cv2.COLOR_BGR2GRAY)[800:1500, 200:800].astype(np.float32); g1 = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)[800:1500, 200:800].astype(np.float32)
    w = np.eye(2, 3, dtype=np.float32)
    cv2.findTransformECC(g0, g1, w, cv2.MOTION_TRANSLATION, (cv2.TERM_CRITERIA_COUNT + cv2.TERM_CRITERIA_EPS, 200, 1e-6), None, 5)
    return float(w[0, 2]), float(w[1, 2])
def auto_bindi(a):
    """the red blob nearest the expected spot; C-B's head sits right of the others, so the search box is wide"""
    y0, y1, x0, x1 = 900, 1090, 560, 790; c = a[y0:y1, x0:x1].astype(np.float32); m = (c[..., 1] < .52 * c[..., 2]).astype(np.uint8)
    k, l, st, ce = cv2.connectedComponentsWithStats(m, 8); idx = [i for i in range(1, k) if 120 < st[i, 4] < 2500 and st[i, 2] < 75 and st[i, 3] < 75]
    if not idx: return a
    i = min(idx, key=lambda j: abs(ce[j][0] + x0 - 660) + abs(ce[j][1] + y0 - 985)); return n.bindi(a, int(ce[i][0]) + x0, int(ce[i][1]) + y0, 30)
def cgrade(o): return n.grade(o, [(1270, 880, 340, 390, 1.0)], gain=(.76, .63, .65), lift=(20, 11, 11), warm=(.97, 1.0, 1.02), extra=[(670, 1130, 300, 360, .96)])
for a in sys.argv[1:]:
    s, d = a.split('='); r = f.up(s, d + '-raw'); off = head_off(r)
    if max(abs(off[0]), abs(off[1])) > 6: r = cv2.warpAffine(r, np.float32([[1, 0, -off[0]], [0, 1, -off[1]]]), (r.shape[1], r.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    m = n.poly(r.shape, P(HEAD + []), 9)
    if 'C-B' in d: m = np.maximum(m, n.poly(r.shape, P(HAND), 9))
    o = (ca * (1 - m[..., None]) + r * m[..., None]).astype(np.uint8)
    if d[-3:] in ('C-E', 'C-F', 'C-G', 'C-H', 'C-I'):                                # the same wet line on every wet frame: whatever ChatGPT kept comes out first
        tm = np.zeros(o.shape[:2], np.uint8); cv2.polylines(tm, [pts(K, -4.3, 72.6).astype(np.int32)], False, 255, 13, cv2.LINE_AA); o = tear(cv2.inpaint(o, tm, 5, cv2.INPAINT_TELEA), K, -4.3, 72.6)
    o = cgrade(n.bindi(o, 722, 1038, 24) if d.endswith('C-B') else auto_bindi(o)); fm = cv2.cvtColor(np.clip(o, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)[950:1330, 520:820]; print(d, 'head offset px before', [round(v, 1) for v in off], 'after', [round(v, 1) for v in head_off(r)], n.stats(o), 'face median', int(np.median(fm))); n.save(d, o)
