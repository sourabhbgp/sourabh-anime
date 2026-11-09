"""QA for the hook render: contact strips and frame checks, read back from the encoded mp4 (what a viewer gets).

Run: lab/draw-test/.venv/bin/python hook-test/build/hook_qa.py [render/hook-v1.mp4]
Out (build/qa/): strip-<cut>.png (every frame of each cut, plus 3 frames either side of its cut-in),
strip-hands.png (every frame f84-212, larger), hook-qa.json + printed summary:
 - black / near-white frames, per-frame luma jumps (flash), frozen runs where motion is expected
 - background stability in the fixed cuts: max change outside every layer of that cut (output px)
"""
import json, os, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
HT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
QA = os.path.join(HERE, 'qa')
W, H, FPS = 1080, 1920, 30
mp4 = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HT, 'render/hook-v1.mp4')
os.makedirs(QA, exist_ok=True)

raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                     capture_output=True, check=True).stdout
n = len(raw) // (W * H * 3)


def frame(i):
    return np.frombuffer(raw, np.uint8, W * H * 3, i * W * H * 3).reshape(H, W, 3)


import render_hook as rh   # cut map and layer list (no render happens on import)

CUTS = rh.CUTS


def strip(frames, path, tw=180, cols=12, label=None):
    th = int(tw * H / W); rows = (len(frames) + cols - 1) // cols
    sheet = np.full((rows * (th + 20), cols * tw, 3), 30, np.uint8)
    for k, t in enumerate(frames):
        im = cv2.resize(frame(t), (tw, th), interpolation=cv2.INTER_AREA)
        y = (k // cols) * (th + 20); x = (k % cols) * tw
        sheet[y + 20:y + 20 + th, x:x + tw] = im
        cv2.putText(sheet, f'{t} {rh.cut_of(t)[0][3:]}', (x + 3, y + 15), cv2.FONT_HERSHEY_SIMPLEX, 0.42,
                    (255, 255, 255), 1)
    cv2.imwrite(path, sheet)


for name, a, k in CUTS:
    fr = list(range(max(0, a - 3), min(n, a + k)))
    strip(fr, os.path.join(QA, f'strip-{name}.png'), tw=120 if k > 40 else 180, cols=16 if k > 40 else 12)
strip(list(range(84, 213)), os.path.join(QA, 'strip-hands.png'), tw=180, cols=12)

# ---- frame checks
small = [cv2.resize(cv2.cvtColor(frame(i), cv2.COLOR_BGR2GRAY), (135, 240), interpolation=cv2.INTER_AREA)
         .astype(np.float32) for i in range(n)]
luma = [float(s.mean()) for s in small]
diff = [0.0] + [float(np.abs(small[i] - small[i - 1]).mean()) for i in range(1, n)]
black = [i for i in range(n) if luma[i] < 12]
white = [i for i in range(n) if luma[i] > 235]
flash = [i for i in range(1, n - 1) if abs(luma[i] - luma[i - 1]) > 12 and abs(luma[i + 1] - luma[i - 1]) < 4]
identical = [i for i in range(1, n) if diff[i] == 0.0]

# background stability: union of every layer mask used in a fixed cut, in output space
stab = {}
for name, a, k in CUTS:
    if name in ('S1-01', 'S1-02', 'S1-03'):
        continue
    union = None
    for t in range(a, a + k):
        kind, names, cam = rh.state(t)
        for nm in names[1:]:
            if nm is None or nm.startswith('final:') or nm.startswith('plate__'):
                continue
            m = rh.mask(nm)[..., 0]
            mw = rh.rd.warp(m, cam[0], cam[1], cv2.INTER_LINEAR)
            union = mw if union is None else np.maximum(union, mw)
        if name == 'S1-05':   # the handset leaves the clip: the clip area is a layer too
            m = cv2.imread(os.path.join(HT, 'art/anim/static/handset-in-clip.png'), cv2.IMREAD_UNCHANGED)[..., 3]
            m = cv2.resize(m, (1440, 2160)).astype(np.float32) / 255
            mw = rh.rd.warp(m, cam[0], cam[1], cv2.INTER_LINEAR)
            union = np.maximum(union, mw)
    outside = cv2.dilate((union > 0.01).astype(np.uint8), np.ones((15, 15), np.uint8)) == 0
    ref = frame(a).astype(np.int16)
    worst = 0; worst_t = a
    for t in range(a + 1, a + k):
        d = np.abs(frame(t).astype(np.int16) - ref).max(2)[outside]
        v = float(np.percentile(d, 99.9))
        if v > worst:
            worst, worst_t = v, t
    stab[name] = dict(p999_change_outside_layers=round(worst, 1), at=worst_t,
                      outside_pct=round(100 * outside.mean(), 1),
                      note='S1-04b pushes in (camera move), so its number includes the push' if name == 'S1-04b' else '')

res = dict(frames=n, black=black, white=white, flash=flash, identical_to_previous=len(identical),
           diff=[round(x, 2) for x in diff], luma=[round(x, 1) for x in luma], background=stab)
json.dump(res, open(os.path.join(QA, 'hook-qa.json'), 'w'), indent=0)
print('frames', n, '| black', black, '| white', white, '| flash', flash)
print('identical-to-previous frames:', len(identical))
for k, v in stab.items():
    print('background', k, v)
# motion per cut (mean of per-frame diff) and the biggest single steps
for name, a, k in CUTS:
    d = diff[a + 1:a + k]
    top = sorted(range(a + 1, a + k), key=lambda i: -diff[i])[:3]
    print(f'{name}: cut-in diff {diff[a]:.1f}, mean {np.mean(d):.2f}, biggest steps',
          [(i, round(diff[i], 2)) for i in top])
