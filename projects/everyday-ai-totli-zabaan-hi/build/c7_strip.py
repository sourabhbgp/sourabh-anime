"""C7 mouth strip: every frame of the look line (his face) at full size from render/s1-test-C16.mp4, with the plate moved by the camera.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/c7_strip.py <t0> <t1> <out.jpg>"""
import sys, subprocess, json, os
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); MP4 = os.path.join(HERE, '..', 'render', 's1-test-C16.mp4')
t0, t1, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
cap = cv2.VideoCapture(MP4); fps = 30
# mouth centre on the plate (panel fractions)
mx, my = (753 + 54) / 1398, (654 + 60) / 2487
cam = json.load(open(os.path.join(HERE, 's1-test-C8-shots.json')))
SHOT = sys.argv[4] if len(sys.argv) > 4 else 'I'
sh = [s for s in cam if s['name'] == SHOT][0]['cam']
if SHOT == 'A':       # line 1: mouth of S1-03b, one eased travel at a fixed zoom
    mx, my = 859.0 / 1398, 714.2 / 2487
    sh = dict(z0=sh['z'], xy0=sh['xy0'], segs=[dict(z=sh['z'], xy=sh['xy1'], t0=sh['t0'], t1=sh['t1'], ease='power2')])
def ease(k, name):
    if name == 'sine.inOut': return (1 - np.cos(np.pi * k)) / 2
    return 2 * k * k if k < .5 else 1 - 2 * (1 - k) ** 2     # power1 is quad-ish; only for the crop
tiles = []
f = int(round(t0 * fps))
while f < t1 * fps:
    cap.set(cv2.CAP_PROP_POS_FRAMES, f); ok, im = cap.read()
    t = f / fps; z, xy = sh['z0'], sh['xy0']
    for g in sh['segs']:
        k = min(max((t - g['t0']) / (g['t1'] - g['t0']), 0), 1); e = ease(k, g['ease'])
        z2 = z + (g['z'] - z) * e; xy2 = [xy[i] + (g['xy'][i] - xy[i]) * e for i in (0, 1)]
        if t < g['t1']:
            z, xy = z2, xy2; break
        z, xy = g['z'], g['xy']
    X = 540 + (mx * 1080 - 540) * z + xy[0]; Y = 960 + (my * 1920 - 960) * z + xy[1]
    x, y = int(X), int(Y); c = im[max(y - 60, 0):y + 60, max(x - 75, 0):x + 75]
    c = cv2.copyMakeBorder(c, 0, 120 - c.shape[0], 0, 150 - c.shape[1], cv2.BORDER_CONSTANT)
    cv2.putText(c, f'{t:.2f}', (2, 12), 0, .38, (255, 255, 255), 1); tiles.append(c); f += 1
n = 10; tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % n)
cv2.imwrite(out, np.vstack([np.hstack(tiles[i:i + n]) for i in range(0, len(tiles), n)]))
print(len(tiles))
