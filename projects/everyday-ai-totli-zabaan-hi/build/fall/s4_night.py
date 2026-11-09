"""Scene 4 night tools and the N4-01 plates. Reads S2-05bF, G, H and their window-old originals (same drawing, dark blue glass, so the night window is registered by construction); writes only new N4- names.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/s4_night.py"""
import os
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte'); OLD = os.path.join(HERE, 'pats/window-old')
def radial(shape, cx, cy, rx, ry, p=2.0):
    y, x = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float32); d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
    return np.exp(-d ** (p / 2))
def poly(shape, pts, f=0):
    m = np.zeros(shape[:2], np.float32); cv2.fillPoly(m, [np.int32(pts)], 1.0)
    return cv2.GaussianBlur(m, (0, 0), f) if f else m
def grade(im, lamp, gain=(.72, .49, .51), lift=(26, 15, 15), warm=(.84, .96, 1.04), extra=None):
    """im BGR uint8 -> night. lamp = list of (cx, cy, rx, ry, strength). extra: same list of fill lights on the face."""
    a = im.astype(np.float32); n = a * np.float32(gain) + np.float32(lift); w = a * np.float32(warm)
    m = np.zeros(a.shape[:2], np.float32)
    for l in lamp: m = np.maximum(m, radial(a.shape, *l[:4]) * l[4])
    for l in (extra or []): m = np.maximum(m, radial(a.shape, *l[:4]) * l[4])
    return n * (1 - m[..., None]) + w * m[..., None]
def save(n, a, ek=(468, 832)):
    a = np.clip(a + .5, 0, 255).astype(np.uint8); cv2.imwrite(os.path.join(UP, n + '.png'), a); cv2.imwrite(os.path.join(EK, n + '.png'), cv2.resize(a, ek, interpolation=cv2.INTER_AREA)); return a
def stats(a, lamp_box=None):
    g = cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY); r = [round(float(v)) for v in np.percentile(g, [5, 50])]
    if lamp_box: x0, y0, x1, y1 = lamp_box; r.append(round(float(np.median(g[y0:y1, x0:x1]))))
    return r
def pocket(a, cx, cy, rx, ry, ang=0):
    L = a.copy()
    cv2.ellipse(L, (cx, cy), (rx, ry), ang, 0, 360, (165, 172, 180), -1, cv2.LINE_AA)
    cv2.ellipse(L, (cx, cy - ry // 3), (rx - 3, ry - 3), ang, 180, 360, (105, 112, 122), -1, cv2.LINE_AA)
    cv2.ellipse(L, (cx, cy), (rx, ry), ang, 0, 360, (45, 40, 55), 3, cv2.LINE_AA)
    return L
def water_out(a):
    """S2-05b glass: pale water disc replaced by a dull steel wall, the vertical highlight kept."""
    o = a.copy(); H, W = a.shape[:2]
    m = np.zeros((H, W), np.float32); cv2.ellipse(m, (958, 1868), (73, 38), 0, 0, 180, 1, -1, cv2.LINE_AA); m[:1868] = 0
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); t = np.clip((x - 885) / 146, 0, 1)
    wall = 62 + 62 * np.sin(np.pi * t) ** 2 + 34 * np.exp(-((x - 962) / 9) ** 2); steel = np.dstack([wall * 1.02, wall * .98, wall * .96])
    m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; return (o * (1 - m) + steel * m).astype(np.uint8)
def bindi(a, cx, cy, r=18):
    """ChatGPT draws her bindi red; Scenes 1 to 3 have it black. Red pixels in a small circle go ink dark, soft edge kept."""
    o = a.astype(np.float32); y0, y1, x0, x1 = cy - r, cy + r, cx - r, cx + r; c = o[y0:y1, x0:x1]
    red = np.clip((.5 - c[..., 1] / np.maximum(c[..., 2], 1)) / .12, 0, 1) * (np.hypot(*np.mgrid[-r:r, -r:r]) < r)
    red = cv2.GaussianBlur(red.astype(np.float32), (0, 0), .8)[..., None]; o[y0:y1, x0:x1] = c * (1 - red) + np.float32((28, 22, 30)) * red; return o.astype(a.dtype)
HALL = [(1062, 512), (1334, 512), (1334, 1400), (1062, 1400)]
LAMP = [(405, 1000, 420, 460, 1.0)]
def night_plate(name):
    day = cv2.imread(os.path.join(UP, name + '.png')); old = cv2.imread(os.path.join(OLD, name + '-up.png'))
    dry = water_out(day); pk = pocket(dry, 1005, 2206, 34, 25, 12)
    glass = (np.abs(old.astype(np.int16) - day).sum(2) > 0).astype(np.uint8)
    glass = cv2.GaussianBlur(cv2.dilate(glass, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.0)[..., None]
    n = grade(pk, LAMP, extra=[(300, 1290, 300, 300, .55)])
    win = old.astype(np.float32) * np.float32((.62, .52, .52)) + np.float32((16, 8, 8))
    n = n * (1 - glass) + win * glass
    hall = poly(n.shape, HALL, 3)[..., None] * (1 - np.clip((np.arange(n.shape[0], dtype=np.float32) - 1285) / 95, 0, 1))[:, None, None]; dark = pk.astype(np.float32) * np.float32((.2, .13, .14)) + np.float32((30, 19, 19)); n = n * (1 - hall) + dark * hall
    floor = poly(n.shape, [(1110, 1500), (1404, 1520), (1404, 1760), (1000, 1640)], 40)[..., None] * .55; n = n * (1 - floor) + (n * np.float32((.86, .72, .72))) * floor
    wedge = poly(n.shape, [(1066, 1326), (1300, 1330), (1340, 1190), (1215, 1165)], 16)[..., None]
    fade = np.clip((np.arange(n.shape[0], dtype=np.float32) - 1150) / 175, 0, 1)[:, None, None] ** 1.3 * .8
    n = n * (1 - wedge * fade) + (pk.astype(np.float32) * np.float32((.42, .62, .86)) + np.float32((8, 14, 24))) * wedge * fade
    return dry, n
if __name__ == '__main__':
    for s, d in (('S2-05bF', 'N4-01'), ('S2-05bG', 'N4-01G'), ('S2-05bH', 'N4-01H')):
        dry, n = night_plate(s); print(d, stats(n, (340, 900, 480, 1020)))
        save(d + '-day', dry.astype(np.float32)); save(d + '-night', n)
