"""Candidates for the night: easy breaths, one turn in bed. bash run.sh parts_mix.py -> cuts-mix/"""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
from scipy.signal import resample
os.chdir(f"{HERE}/../s6")
def up(x, r): return resample(x, int(len(x) / r))
n = lambda x: x / abs(x).max() * .5; w = lambda k, x: sf.write(f"cuts-mix/{k}.wav", np.pad(n(x), int(.2 * SR)), SR)
for k, f, a, b in (("boy1", "beta-neend-1", 5.08, 6.15), ("boy1b", "beta-neend-1", 2.42, 3.70), ("boy2", "beta-neend-2", 2.62, 3.95), ("boy2b", "beta-neend-2", 5.45, 6.65), ("boy3", "beta-neend-3", 2.45, 3.55)):
    x = fade(load(f"takes/{f}.mp3", a, b), .08, .25); w(k, x); w(k + "-door", filt(filt(x, 200, "high"), 2800, "low", 1))
for k, f, a, b in (("girl207a", "207116", .3, 4.6), ("girl207b", "207116", 9.4, 14.2), ("girl735", "735296", 12.0, 15.0)): w(k, fade(up(filt(load(f"src/fs-{f}.mp3", a, b), 250, "high"), 1.35), .1, .3))
w("turn", fade(load("src/fs-856380.mp3", 41.2, 41.95), .05, .15)); x = load("src/fs-856380.mp3", 0, 81); e = [20 * np.log10(np.sqrt((x[i:i + 4800] ** 2).mean()) + 1e-9) for i in range(0, len(x) - 4800, 4800)]
print("bed", " ".join("%.1f:%.0f" % (i / 10, v) for i, v in enumerate(e) if v > np.percentile(e, 88)))
x = load("src/fs-856380.mp3", 41, 46.5); print("turn 41+", " ".join("%.0f" % (20 * np.log10(np.sqrt((x[i:i + 2400] ** 2).mean()) + 1e-9)) for i in range(0, len(x) - 2400, 2400)))
for f, lo, a, b in (("src/fs-207116.mp3", 250, 0, 15), ("../s5/src/fs-569388.mp3", 300, 0, 40)):
    x = filt(load(f, a, b), lo, "high"); print(f, " ".join("%.0f" % (20 * np.log10(np.sqrt((x[i:i + 9600] ** 2).mean()) + 1e-9)) for i in range(0, len(x) - 9600, 9600)))
