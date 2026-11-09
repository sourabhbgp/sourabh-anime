"""Periodicity (normalized autocorrelation peak, lag 1.4-8 ms, 25 ms windows, 2.5 ms hop) and its f0 across a..b. Usage: junction_ac.py file@a:b ..."""
import sys, numpy as np, librosa
for arg in sys.argv[1:]:
    p, sp = arg.split("@"); a, b = map(float, sp.split(":")); sr = 16000
    x, _ = librosa.load(p, sr=sr); w, h = 400, 40; lo, hi = int(sr / 700), int(sr / 125); res = []
    for i in range(int(a * sr), int(b * sr), h):
        s = x[i:i + w] - x[i:i + w].mean(); r = np.correlate(s, s, "full")[w - 1:]; r /= r[0] + 1e-12
        k = lo + np.argmax(r[lo:hi]); res.append((r[k], sr / k))
    pr = np.array([q for q, _ in res]); f = np.array([g for _, g in res])
    weak = pr < 0.5; best = cur = 0
    for v in weak: cur = cur + 1 if v else 0; best = max(best, cur)
    st = 12 * np.log2(f); jump = np.abs(np.diff(st))[~(weak[1:] | weak[:-1])]
    print(f"{p.split('/')[-2]} {a:.2f}-{b:.2f}: min periodicity {pr.min():.2f}, longest run <0.5 {best * 2.5:.1f} ms, max 2.5ms f0 step {jump.max():.1f} st")
