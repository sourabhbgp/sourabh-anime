"""HOME frames: room pixel-locked to M-strain; new head and neck from the raws (colour matched to M-strain's skin and hair); H-glass keeps M-glass's cupped hand. Run with lab/draw-test/.venv/bin/python raw=name[:hand]."""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
R = lambda x: cv2.imread(os.path.join(n.UP, x + '.png')).astype(np.float32)
base = R('N4-08-M-strain'); glass = R('N4-02-M-glass')
hand = n.poly(base.shape, [(860, 1640), (1160, 1640), (1160, 1800), (1130, 1900), (860, 1900)], 6)[..., None]
HEADZ = [(0, 900), (190, 900), (320, 960), (430, 1120), (470, 1330), (450, 1480), (420, 1620), (0, 1640)]
DOORZ = [(0, 900), (230, 900), (330, 1000), (420, 1100), (480, 1250), (480, 1400), (440, 1500), (372, 1640), (0, 1640)]
RAILZ = [(0, 900), (190, 900), (290, 1035), (345, 1072), (426, 1178), (448, 1250), (444, 1330), (430, 1400), (402, 1480), (350, 1545), (372, 1640), (0, 1640)]
def skinmatch(a, z):
    """face skin to M-strain's (median of skin pixels), only on skin; grey hair darkened a little so she stays dark haired"""
    def m(i): return (z > .5) & (i[..., 2] > i[..., 0] * 1.3) & (i[..., 2] > 90) & (i[..., 2] < 245)
    g = np.median(base[m(base)], axis=0) / np.median(a[m(a)], axis=0); sk = cv2.GaussianBlur(m(a).astype(np.float32), (0, 0), 3)[..., None]; o = a * (1 - sk) + np.clip(a * g, 0, 255) * sk
    sat = (o.max(2) - o.min(2)); hair = cv2.GaussianBlur(((sat < 40) & (o.mean(2) < 150) & (z > .5)).astype(np.float32), (0, 0), 2)[..., None]
    print('skin gain', g.round(2)); return o * (1 - hair * .4)
for arg in sys.argv[1:]:
    s, d = arg.split('='); h = d.endswith(':hand'); d = d.replace(':hand', '')
    r = f.up(s, d + '-raw').astype(np.float32); z = n.poly(base.shape, RAILZ if 'rail' in d else (DOORZ if 'door' in d else HEADZ))
    # keep only what differs from the room: pillow and old head stay M-strain outside the new head's silhouette
    z = cv2.GaussianBlur(z, (0, 0), 3 if ('rail' in d or 'door' in d) else 7)[..., None]; r = skinmatch(r, z[..., 0]); b = base * (1 - hand) + glass * hand if h else base
    o = b * (1 - z) + r * z; print(d, n.stats(o)); n.save(d, o)
