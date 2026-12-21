import sys; sys.path.insert(0, "../s3")
from lib345 import *
from scipy.signal import resample
os.chdir(f"{HERE}/../s6"); os.makedirs("cuts-mix2", exist_ok=True)
w = lambda k, x: sf.write(f"cuts-mix2/{k}.wav", np.pad(x / abs(x).max() * .5, int(.2 * SR)), SR)
up = lambda x, r: resample(x, int(len(x) / r))
for k, f, a, b, r in (("g-ex1", "src/fs-207116.mp3", 1.85, 4.2, 1.5), ("g-ex2", "src/fs-207116.mp3", 11.6, 13.8, 1.5), ("g-n2", "takes/beta-neend-2.mp3", 2.62, 3.95, 1.3), ("g-n1", "takes/beta-neend-1.mp3", 1.2, 3.75, 1.3), ("g-n2io", "takes/beta-neend-2.mp3", 1.3, 3.95, 1.35)):
    w(k, fade(up(filt(load(f, a, b), 200, "high"), r), .15, .35))
for k, a, b in (("t29", 29.2, 29.95), ("t59", 59.25, 59.95), ("t31", 30.95, 31.55), ("t55", 55.3, 55.95), ("t12", 12.4, 13.0)):
    x = fade(load("src/fs-856380.mp3", a, b), .05, .15); w(k, x); w(k + "-door", filt(filt(x, 150, "high"), 2800, "low", 1))
for k, a, b in (("u4", 3.9, 4.6), ("u18", 18.0, 18.7)): w(k, fade(load("src/fs-388454.mp3", a, b), .05, .15))
