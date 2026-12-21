"""Softer breaths, tried inside the finished mix (draft1 without its breaths). -> cuts-mix3/"""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
from scipy.signal import resample
os.chdir(f"{HERE}/../s6"); os.makedirs("cuts-mix3", exist_ok=True); D = "stems-draft1/"; r = lambda k: sf.read(D + k + ".wav")[0]
base = r("voice") + r("effects") + r("room") + r("music") - r("fx-her-breath") - r("fx-his-breath"); up = lambda x, q: resample(x, int(len(x) / q)) if q != 1 else x
def put(x, t, lev, lo, hi, p, wet, i, o):
    x = fade(band(x, lo, hi), i, o); pk = np.sqrt(np.convolve(x ** 2, np.ones(9600) / 9600, "same").max()); y = np.zeros(len(base)); a = round(t * SR); y[a:a + len(x)] = x / pk * db(V0 + lev); return pan(room(y, wet), p)
n = lambda k, a, b: load(f"takes/beta-neend-{k}.mp3", a, b); m = load("src/fs-207116.mp3", 1.85, 4.1); m2 = load("src/fs-207116.mp3", 11.55, 13.7)
G = {"g1": (n(2, 2.62, 3.95), 1.3, .35, .5), "g2": (n(1, 2.42, 3.75), 1.3, .4, .5), "g3": (m, 1.6, .4, .7), "g4": (m2, 1.6, .5, .7), "g5": (n(3, 2.45, 3.55), 1.25, .4, .4)}
H = {"b1": (n(2, 2.62, 3.95), 1, .3, .5), "b2": (n(1, 2.42, 3.75), 1, .35, .5), "b3": (m, 1.12, .3, .8), "b4": (m2, 1.12, .35, .8), "b5": (n(1, 5.08, 6.15), 1, .3, .4)}
o = lambda k, y, a, b: sf.write(f"cuts-mix3/{k}.wav", (y if y.ndim > 1 else y)[round(a * SR):round(b * SR)], SR)
o("none-girl", base, 4.4, 6.2); o("none-boy", base, 9.2, 11.2)
for k, (x, q, i, e) in G.items(): o(k, base + put(up(x, q), 4.75, -21, 350, 4000, .28, -14, i, e), 4.4, 6.2)
for k, (x, q, i, e) in H.items(): o(k, base + put(up(x, q), 9.2 + .72, -12, 200, 2600, .3, -9, i, e), 9.2, 11.2)
