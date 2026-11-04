#!/usr/bin/env python3
"""Image buzz test on rendered frames: a pixel 'buzzes' at frame f if its class differs from f-1 and returns at f+1.
Classes: navy lit, navy shadow, mustard, skin, ink/black, background. Usage: tools/cloth-buzz.py <frames dir> [json out]"""
import json, os, sys
from PIL import Image

D = sys.argv[1]
W, H = 360, 640
names = sorted(n for n in os.listdir(D) if n.endswith('.png'))


def cls(p):
    r, g, b = p
    if r > 215 and g > 200 and b > 165: return 0  # background
    if b > r * 1.9 and 0x30 <= b < 110:
        return 1 if b > 0x47 else 2  # navy lit / navy shadow (hair is greyer, so it stays out)
    if r > 170 and g > 110 and b < 90: return 3  # mustard
    if r > 120 and r > b * 1.25: return 4  # skin
    return 5


def load(n):
    im = Image.open(os.path.join(D, n)).convert('RGB').resize((W, H), Image.NEAREST)
    return bytes(cls(p) for p in im.getdata())


prev2 = load(names[0]); prev = load(names[1])
pairs = {'lit<->shadow': {1, 2}, 'navy<->bg': None, 'navy<->skin': None, 'mustard': None}
per = []
regions = {}
for k, n in enumerate(names[2:], 2):
    cur = load(n)
    f = k - 1
    tot = ls = sil = sk = mu = 0
    grid = {}
    for i in range(W * H):
        a = prev[i]
        if a != prev2[i] and prev2[i] == cur[i]:
            b = prev2[i]
            s = {a, b}
            if not (s & {1, 2, 3}): continue  # only clothes
            tot += 1
            if s == {1, 2}: ls += 1
            elif 0 in s: sil += 1
            elif 4 in s: sk += 1
            elif 3 in s: mu += 1
            y = i // W; x = i % W
            if y < 250: tot -= 1; continue  # head and hair
            key = (min(x // 40, 8), y // 40)
            grid[key] = grid.get(key, 0) + 1
    per.append([f, tot, ls, sil, sk, mu])
    for key, v in grid.items(): regions[key] = regions.get(key, 0) + v
    prev2, prev = prev, cur
T = [p[1] for p in per]
print('frames', len(per), 'mean buzz px/frame (360x640)', round(sum(T) / len(T), 1), 'p95', sorted(T)[int(len(T) * .95)], 'max', max(T), 'at', per[T.index(max(T))][0])
for j, n in enumerate(['lit<->shadow', 'edge vs background', 'cloth vs skin', 'mustard'], 2):
    print(' ', n, 'mean', round(sum(p[j] for p in per) / len(per), 1), 'max', max(p[j] for p in per))
print('worst 24-frame window (sum):', max((sum(T[i:i + 24]), per[i][0]) for i in range(len(T) - 24)))
print('top regions (cell 40px of 360x640: x,y):', sorted(regions.items(), key=lambda kv: -kv[1])[:8])
if len(sys.argv) > 2: json.dump(per, open(sys.argv[2], 'w'))
