import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); os.makedirs("cuts-mix4", exist_ok=True); D = "stems-draft1/"; r = lambda k: sf.read(D + k + ".wav")[0]; rms = lambda x: np.sqrt(np.mean(x ** 2)); C = 14.4
base = r("voice") + r("effects") + r("room") + r("music"); nb = base - r("bed-sparrows"); N = len(base)
def gate(x, f, fl):                                                                      # hiss between the chirps goes down
    e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")); t = np.median(e) * f; g = np.clip((e / t) ** 2, db(fl), 1); return x * np.convolve(g, np.ones(240) / 240, "same")
sp = lambda a, lo=2000: band(load("src/fs-512805.mp3", a, a + 5), lo, 9000); ind = lambda a: band(load("../s2r3b/src/fs-690626.mp3", a, a + 5), 1500, 9000)
V = {"s-gate": (gate(sp(31), 2.2, -18), -26), "s-gate2": (gate(sp(10), 2.2, -18), -26), "ind": (ind(56), -27), "ind-low": (ind(56), -30), "ind+s": (ind(56) / rms(ind(56)) * .6 + gate(sp(31), 2.2, -18) / rms(gate(sp(31), 2.2, -18)), -26)}
for k, (x, l) in V.items():
    y = np.zeros(N); a = round(C * SR); y[a:a + round(4.45 * SR)] = (x / rms(x) * db(V0 + l))[:round(4.45 * SR)]; z = nb + pan(y, .4); sf.write(f"cuts-mix4/{k}.wav", z[round(14.4 * SR):round(18.8 * SR)], SR)
sf.write("cuts-mix4/s-none.wav", nb[round(14.4 * SR):round(18.8 * SR)], SR)
nr = base - r("fx-roll"); t0, t1 = 9.30, 9.82; n = round((t1 - t0) * SR); w = np.arange(n) / SR; flatten = lambda q: q / (np.sqrt(np.convolve(q ** 2, np.ones(2400) / 2400, "same")) + 1e-6); env = np.interp(w, [0, .06, .3, n / SR - .03, n / SR], [0, 1, .6, .15, 0])
A = lambda lo, hi, dep, f0=9, f1=3: flatten(band(load("src/fs-705791.mp3", 5, 5.6)[:n], lo, hi)) * env * (1 + dep * np.sin(2 * np.pi * np.cumsum(np.interp(w, [0, n / SR], [f0, f1])) / SR))
R = {"r-hi": (A(700, 4500, .2), -20), "r-mid": (A(450, 2500, .15), -20), "r-real": (band(load("src/fs-579680.mp3", 1.02, 1.6)[:n], 400, 5000) * np.interp(w, [0, .02, n / SR], [0, 1, 0]), -19), "r-hi-tick": (A(700, 4500, .85, 16, 6), -19), "r-soft": (A(500, 3500, 0), -24)}
for k, (x, l) in R.items():
    pk = np.sqrt(np.convolve(x ** 2, np.ones(2400) / 2400, "same").max()); y = np.zeros(N); a = round((C + t0) * SR); y[a:a + n] = x / pk * db(V0 + l); z = nr + pan(room(y, -15), 0); sf.write(f"cuts-mix4/{k}.wav", z[round(22 * SR):round(24.5 * SR)], SR); sf.write(f"cuts-mix4/{k}-only.wav", z[round(23.65 * SR):round(24.4 * SR)], SR)
sf.write("cuts-mix4/r-none.wav", nr[round(22 * SR):round(24.5 * SR)], SR)
