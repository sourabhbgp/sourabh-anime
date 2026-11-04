"""QA for render/s1-s3-v1.mp4, read back from the encoded file (what a viewer gets).

Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/qa_s1s3.py
Out (build/qa-s1s3/): cut-<id>.png (every frame from 6 before to 12 after each cut and panel change), dive.png (f0-60),
tilt.png (f1280-1320), dissolve.png (f1360-1410), joins.png (last 3 s / first 3 s at the S1-S2 and S2-S3 joins, 2 fps),
safe-<cut>.png (one frame per panel with Instagram's UI zones and the bottom 20 % line), qa.json, and a printed
event table: every audio event of events-A.json against the panel on screen and the nearest picture change.
"""
import json, os, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
PRJ = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import render_s1s3 as R

V2 = '--v2' in sys.argv
QA = os.path.join(HERE, 'qa-s1s3-v2' if V2 else 'qa-s1s3'); os.makedirs(QA, exist_ok=True)
MP4 = os.path.join(PRJ, 'render/s1-s3-v2.mp4' if V2 else 'render/s1-s3-v1.mp4')
if V2:
    import render_s1s3_v2 as V
W, H, FPS = 1080, 1920, 30
SW, SH = 270, 480          # decoded at quarter size (the full file would be 10.8 GB of RAM); K = 4
K = W // SW
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', MP4, '-vf', f'scale={SW}:{SH}:flags=area', '-f', 'rawvideo',
                      '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
n = len(raw) // (SW * SH * 3)
def frame(i):
    return np.frombuffer(raw, np.uint8, SW * SH * 3, i * SW * SH * 3).reshape(SH, SW, 3)

def label(t):
    if V2:
        return f'{t} ' + V.SHOTS[max(i for i in range(len(V.SHOTS)) if V.F(V.SHOTS[i][2]) <= t)][0][1:]
    name, a, b, p, cam = R.cut_of(t)
    return f'{t} {p[-4:] if p != "tilt" else "tilt"}'

def strip(frames, path, tw=150, cols=10):
    frames = [f for f in frames if 0 <= f < n]
    th = int(tw * H / W); rows = (len(frames) + cols - 1) // cols
    sheet = np.full((rows * (th + 18), cols * tw, 3), 30, np.uint8)
    for k, t in enumerate(frames):
        im = cv2.resize(frame(t), (tw, th), interpolation=cv2.INTER_AREA)
        y = (k // cols) * (th + 18); x = (k % cols) * tw
        sheet[y + 18:y + 18 + th, x:x + tw] = im
        cv2.putText(sheet, label(t), (x + 3, y + 13), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    cv2.imwrite(path, sheet)

# every picture change: cut starts and panel changes inside cuts
changes = []
if V2:
    for name, v1, a_s, panels, z0, z1, q, j in V.SHOTS:
        changes.append((V.F(a_s), name, panels[0][0]))
        for p, land, L in panels[1:]:
            changes.append((V.TILT1 if p == 'S3-05b' else V.F(land), name, p))
else:
    for name, a, panels, cam in R.CUTS:
        for p, f in panels:
            changes.append((f, name, p))
for f, name, p in changes:
    if f == 0:
        continue
    strip(range(f - 6, f + 13), os.path.join(QA, f'cut-{name}-{p}.png'), tw=135, cols=19)
strip(range(0, 61), os.path.join(QA, 'dive.png'), tw=135, cols=16)
strip(range(1280, 1321), os.path.join(QA, 'tilt.png'), tw=135, cols=14)
strip(range(1360, 1411, 2), os.path.join(QA, 'dissolve.png'), tw=135, cols=13)
strip(list(range(715 - 90, 715 + 90, 15)) + list(range(1111 - 90, 1111 + 90, 15)), os.path.join(QA, 'joins.png'),
      tw=150, cols=12)

# safe zones: one frame per panel, IG UI shaded, bottom 20 % line (y 1536)
for f, name, p in changes:
    t = f + 3 if p != 'tilt' else 1294
    im = frame(min(t, n - 1)).copy(); ov = im.copy()
    for (x0, y0, x1, y1) in [(0, 0, W, 230), (0, 1500, W, H), (940, 900, W, 1500), (0, 230, 60, 1500), (1020, 230, W, 900)]:
        cv2.rectangle(ov, (x0 // K, y0 // K), (x1 // K, y1 // K), (0, 0, 255), -1)
    im = cv2.addWeighted(ov, 0.3, im, 0.7, 0)
    cv2.line(im, (0, 1536 // K), (SW, 1536 // K), (0, 255, 255), 1)
    cv2.imwrite(os.path.join(QA, f'safe-{name}-{p}.png'), im)
# one sheet of all safe frames
fs = sorted(x for x in os.listdir(QA) if x.startswith('safe-') and x != 'safe-sheet.png')
ims = [cv2.imread(os.path.join(QA, x)) for x in fs]
for im, x in zip(ims, fs):
    cv2.putText(im, x[5:-4], (3, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
while len(ims) % 12:
    ims.append(np.zeros_like(ims[0]))
cv2.imwrite(os.path.join(QA, 'safe-sheet.png'),
            cv2.resize(np.vstack([np.hstack(ims[i:i + 12]) for i in range(0, len(ims), 12)]), None, fx=0.8, fy=0.8))

# frame checks
small = [cv2.resize(cv2.cvtColor(frame(i), cv2.COLOR_BGR2GRAY), (135, 240), interpolation=cv2.INTER_AREA)
         .astype(np.float32) for i in range(n)]
luma = [float(s.mean()) for s in small]
diff = [0.0] + [float(np.abs(small[i] - small[i - 1]).mean()) for i in range(1, n)]
black = [i for i in range(n) if luma[i] < 12]
flash = [i for i in range(1, n - 1) if abs(luma[i] - luma[i - 1]) > 12 and abs(luma[i + 1] - luma[i - 1]) < 4]
change_frames = {f for f, _, _ in changes}
unexpected_jumps = [(i, round(diff[i], 1)) for i in range(1, n) if diff[i] > 6 and i not in change_frames
                    and not (27 <= i <= 60) and not (1287 <= i <= 1302)]
if V2:   # only the two hard cuts may jump
    unexpected_jumps = [(i, round(diff[i], 1)) for i in range(1, n) if diff[i] > 6 and i not in (V.F(12.41), V.F(54.61))]
    unexpected_jumps = [x for x in unexpected_jumps if x[0] > 30]   # the aerial push frames are detailed
# moving stretches: the camera must move on every frame (no repeated frame inside a move)
stalls = [i for r in ((1, 61), (514, 561), (1288, 1302), (1369, 1407)) for i in range(*r) if diff[i] < 0.005]
if V2:   # every frame should move: list runs of 3+ frames with (almost) no change
    stalls = [i for i in range(1, n) if diff[i] < 0.02]

# events vs picture
ev = json.load(open(os.path.join(PRJ, 'audio-s1-s3/events-A.json')))['events']
rows = []
cf = sorted(change_frames)
for e in ev:
    if e['layer'] not in ('foley', 'voices') or e.get('file') is None:
        continue
    t = e['t']; f = int(t * FPS)
    if V2:
        name = V.SHOTS[max(i for i in range(len(V.SHOTS)) if V.F(V.SHOTS[i][2]) <= f)][0]; p = ''
    else:
        name, a, b, p, cam = R.cut_of(min(f, n - 1))
    near = min(cf, key=lambda c: abs(c - t * FPS))
    rows.append(dict(t=t, what=e['what'][:70], cut=name, panel=p, nearest_change_f=near,
                     offset_s=round(near / FPS - t, 2)))
for r in rows:
    print(f"{r['t']:6.2f} {r['cut']:7s} {r['panel']:8s} nearest change f{r['nearest_change_f']} "
          f"({r['offset_s']:+.2f} s)  {r['what']}")
res = dict(frames=n, black=black, flash=flash, unexpected_jumps=unexpected_jumps, stalls_in_moves=stalls, events=rows)
json.dump(res, open(os.path.join(QA, 'qa.json'), 'w'), indent=1)
print('frames', n, '| black', black, '| flash', flash, '| unexpected jumps', unexpected_jumps, '| stalls', stalls)
