"""N5-07 lettering: "Sourabh," / "2 saal" as drawn ballpoint strokes, no font: each letter is a hand-set stroke path, smoothed, with per-letter jitter in size, tilt and baseline and uneven pressure.
Out: board/ekonte/N5-07-name.png (RGBA overlay, 1024x1536, same transform as the plate), build/up/N5-07-name.png (x2), board/ekonte/N5-07-named.png (preview)."""
import os, math, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
rng = np.random.default_rng(1994)
def ell(cx, cy, rx, ry, a0=0, a1=360, n=14): return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
G = {  # x, y with y up: baseline 0, x-height .62, cap 1
 'S': (.62, [[(.54, .86), (.42, .98), (.2, .98), (.07, .84), (.12, .64), (.32, .52), (.5, .4), (.57, .22), (.46, .05), (.24, .0), (.04, .1)]]),
 'o': (.56, [ell(.27, .31, .25, .31, 100, 470)]),
 'u': (.56, [[(.03, .6), (.05, .22), (.14, .03), (.3, .02), (.46, .2), (.48, .6)], [(.48, .6), (.47, .25), (.5, .0)]]),
 'r': (.42, [[(.05, .6), (.06, .0)], [(.06, .38), (.16, .56), (.3, .63), (.4, .56)]]),
 'a': (.58, [[(.47, .5), (.34, .62), (.16, .56), (.03, .34), (.07, .1), (.24, .0), (.4, .12), (.47, .32)], [(.47, .6), (.46, .2), (.53, .0)]]),
 'b': (.56, [[(.07, 1.02), (.05, .0)], [(.06, .36), (.2, .58), (.38, .6), (.5, .4), (.46, .14), (.28, .0), (.08, .08)]]),
 'h': (.56, [[(.07, 1.02), (.05, .0)], [(.06, .36), (.2, .58), (.36, .6), (.46, .46), (.47, .0)]]),
 ',': (.2, [[(.1, .1), (.08, -.04), (.0, -.18)]]),
 '2': (.62, [[(.06, .76), (.16, .94), (.36, .98), (.52, .84), (.5, .62), (.3, .34), (.04, .02), (.28, .05), (.58, .02)]]),
 's': (.46, [[(.4, .52), (.28, .62), (.1, .58), (.06, .42), (.2, .32), (.36, .22), (.4, .1), (.26, .0), (.04, .06)]]),
 'l': (.2, [[(.1, 1.02), (.08, .3), (.09, .04), (.17, -.01)]]),
 ' ': (.34, []),
}
def smooth(p, k=10):
    p = np.array(p, float)
    if len(p) < 3: return p
    q = np.vstack([p[0], p, p[-1]]); o = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for t in np.linspace(0, 1, k, endpoint=False):
            o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o.append(p[-1]); return np.array(o)
SS = 4; W, H = 1024 * SS, 1536 * SS
ink = np.zeros((H, W), np.float32)
def write(txt, x, y, cap, tilt):
    for ch in txt:
        adv, strokes = G[ch]; s = cap * rng.uniform(.95, 1.06); rot = math.radians(tilt + rng.uniform(-2.6, 2.6)); dy = rng.uniform(-.03, .03) * cap
        for st in strokes:
            P = smooth(st); P = P + rng.normal(0, .007, P.shape); P = np.cumsum(np.r_[[P[0]], np.diff(P, axis=0) * rng.uniform(.96, 1.04, (len(P) - 1, 1))], axis=0) if len(P) > 2 else P
            X = x + s * (P[:, 0] * math.cos(rot) + P[:, 1] * math.sin(rot)); Y = y + dy + s * (P[:, 0] * math.sin(rot) - P[:, 1] * math.cos(rot))
            pr = 1 + .22 * np.sin(np.linspace(0, rng.uniform(4, 9), len(X)) + rng.uniform(0, 6)); start = rng.uniform(.8, 1)
            for i in range(len(X) - 1):
                cv2.line(ink, (int(X[i] * SS), int(Y[i] * SS)), (int(X[i + 1] * SS), int(Y[i + 1] * SS)), float(np.clip(.78 * pr[i] * start, .35, 1)), int(round(3.1 * SS * (.78 + .22 * pr[i]))), cv2.LINE_AA)
        x += (adv + rng.uniform(.0, .05)) * s * 1.02 * math.cos(math.radians(tilt)); y += adv * s * math.sin(math.radians(tilt))
write('Sourabh,', 442, 750, 62, -3.2)
write('2 saal', 476, 820, 52, -2.0)
al = cv2.resize(ink, (1024, 1536), interpolation=cv2.INTER_AREA)
grain = cv2.GaussianBlur(rng.uniform(.72, 1, al.shape).astype(np.float32), (0, 0), .8); al = np.clip(al * grain * 1.05, 0, .92)
col = np.array([112, 58, 36], np.float32)  # BGR faded blue ballpoint
o = np.dstack([np.full(al.shape, c, np.float32) for c in col] + [al * 255]).astype(np.uint8)
cv2.imwrite(os.path.join(PRJ, 'board/ekonte/N5-07-name.png'), o); cv2.imwrite(os.path.join(PRJ, 'build/up/N5-07-name.png'), cv2.resize(o, (2048, 3072), interpolation=cv2.INTER_CUBIC))
b = cv2.imread(os.path.join(PRJ, 'board/ekonte/N5-07.png')).astype(np.float32); a = al[..., None]
p = (b * (1 - a) + col * a).astype(np.uint8); cv2.imwrite(os.path.join(PRJ, 'board/ekonte/N5-07-named.png'), p)
