"""Checks on render/fix-ending/film-FINAL5-ending.mp4 over frames 4600..4978 (decoded): per-frame luma, frame-difference (MAD) curve,
flash frames (luma step against both neighbours), spikes (MAD > 1.8x the median of its +-4 neighbours), the join, and the untouched
part (frames 0..4661 vs FINAL5). Writes checks.json and curve.png."""
import os, subprocess, json, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..')
W, H = 1080, 1920
def dec(path, a, b, s=2, fmt='rgb24'):
    w, h = W // s, H // s
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'select=between(n\\,{a}\\,{b}),scale={w}:{h}:flags=area', '-vsync', '0',
                        '-f', 'rawvideo', '-pix_fmt', fmt, '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
NEW = f'{P}/render/fix-ending/film-FINAL5-ending.mp4'; OLD = f'{P}/render/film-FINAL5.mp4'
A0 = 4600; X = dec(NEW, A0, 4978); O = dec(OLD, A0, 4978)
def stats(X):
    luma = (X @ np.array([0.299, 0.587, 0.114], np.float32)).mean((1, 2))
    mad = np.abs(np.diff(X, axis=0)).mean((1, 2, 3))
    return luma, mad
lN, mN = stats(X); lO, mO = stats(O)
fr = np.arange(A0, 4979)
flash = [int(fr[i]) for i in range(1, len(lN) - 1) if (lN[i] - lN[i - 1]) * (lN[i] - lN[i + 1]) > 0 and min(abs(lN[i] - lN[i - 1]), abs(lN[i] - lN[i + 1])) > 1.5]
spikes = []
for i in range(len(mN)):
    nb = np.r_[mN[max(i - 4, 0):i], mN[i + 1:i + 5]]
    if mN[i] > 1.8 * np.median(nb) and mN[i] > 1.0: spikes.append((int(fr[i]), int(fr[i + 1]), round(float(mN[i]), 2), round(float(np.median(nb)), 2)))
d2 = np.abs(np.diff(mN))
rep = dict(range=[A0, 4978], flash_frames=flash, mad_spikes=spikes,
           join={'4659->4660': round(float(mN[59]), 2), '4660->4661': round(float(mN[60]), 2), '4661->4662 (join)': round(float(mN[61]), 2), '4662->4663': round(float(mN[62]), 2), '4663->4664': round(float(mN[63]), 2)},
           mad_new_max=round(float(mN[61:].max()), 2), mad_new_max_at=int(fr[61 + mN[61:].argmax()]), largest_mad_step=round(float(d2[60:].max()), 2), largest_mad_step_at=int(fr[61 + d2[60:].argmax()]),
           luma_largest_step_new=round(float(np.abs(np.diff(lN[61:])).max()), 2), luma_largest_step_old_same_span=round(float(np.abs(np.diff(lO[61:])).max()), 2),
           mad_old_max_same_span=round(float(mO[61:].max()), 2))
# untouched part: sample frames 0..4661 vs FINAL5
smp = list(range(0, 4662, 97)) + [4600, 4661]
dd = []
for n in smp:
    a = dec(NEW, n, n, 4)[0]; b = dec(OLD, n, n, 4)[0]; dd.append(float(np.abs(a - b).mean()))
rep['untouched_vs_FINAL5_mean_abs_diff'] = dict(max=round(max(dd), 2), mean=round(float(np.mean(dd)), 2), n=len(smp))
json.dump(dict(rep, luma=[round(float(x), 2) for x in lN], mad=[round(float(x), 2) for x in mN]), open(f'{HERE}/checks.json', 'w'))
print(json.dumps(rep, indent=1))
# curve plot (PIL-free: cv2)
img = np.full((520, 1200, 3), 255, np.uint8); n = len(mN)
def px(i): return int(40 + i * 1120 / (n - 1))
for i in range(1, n):
    for arr, col, sc, off in ((mO, (180, 180, 180), 12, 260), (mN, (200, 60, 30), 12, 260), (lO, (160, 200, 160), 1.6, 500), (lN, (30, 140, 30), 1.6, 500)):
        y0 = int(off - arr[i - 1] * sc) if arr is not lO and arr is not lN else int(off - arr[i - 1] * sc + 0); y1 = int(off - arr[min(i, len(arr) - 1)] * sc)
        if i < len(arr): cv2.line(img, (px(i - 1), y0), (px(i), y1), col, 2)
x = px(61); cv2.line(img, (x, 0), (x, 519), (0, 0, 255), 1)
cv2.putText(img, 'MAD per frame (red new, grey FINAL5) x12 | luma (green new, light FINAL5) x1.6 | blue line = join 4662', (40, 18), 0, 0.45, (0, 0, 0), 1)
cv2.imwrite(f'{HERE}/curve.png', img)
