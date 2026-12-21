"""B9 (FIXES-S2V5-V1): s2-r2.wav = s2-r1.wav with only the plate scrape changed: +5 dB, 0.10 s earlier, out by 14.55.
The difference is added to s2-r1 (nothing there is near the limiter), so every other sample stays as it was. Run from sound/s2v5:
uv run --no-project --python 3.12 --with numpy,soundfile python build_s2r2.py"""
import numpy as np, soundfile as sf
x, SR = sf.read("stems/fx-scrape.wav"); r1 = sf.read("s2-r1.wav")[0]; N = len(r1); t = np.arange(N) / SR
ramp = lambda a, b: np.clip((t - a) / (b - a), 0, 1) * np.pi / 2
old = x[:N]; s = round(.10 * SR)
env = 10 ** (5 / 20) * np.sin(ramp(14.05, 14.17)) ** 2 * np.cos(ramp(14.40, 14.55)) ** 2
new = x[s:s + N] * env[:, None]
mask = np.where(t >= 14.0, np.cos(ramp(14.67, 14.70)) ** 2, 0.0); mask[t >= 14.70] = 0
y = r1 + (new - old) * mask[:, None]
sf.write("s2-r2.wav", np.round(np.clip(y, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24")

z = sf.read("s2-r2.wav")[0]; d = np.abs(z - r1).max(1); ch = t[d > 0]
db = lambda v: 20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-9); w = lambda a, b: slice(round(a * SR), round(b * SR))
print("changed %.3f to %.3f | max difference outside 14.0-14.7: %g | peak of mix %.1f dBFS" % (ch[0], ch[-1], d[(t < 14.0) | (t >= 14.7)].max(), 20 * np.log10(np.abs(z).max())))
for n, v in (("old", old), ("new", new)):
    e = [(db(v[w(a, a + .03)]), a) for a in np.arange(13.9, 15.0, .01)]; top, at = max(e); on = [a for l, a in e if l > top - 20]
    print(n, "loudest 30 ms %.1f dB at %.2f-%.2f | within 20 dB of it %.2f to %.2f" % (top, at, at + .03, on[0], on[-1] + .03))
rest = z - new
print("in the mix: everything else at 14.2-14.5 %.1f dB, new scrape %.1f, old scrape %.1f; old tail after 14.70 %.1f dB, mix there %.1f" % (db(rest[w(14.2, 14.5)]), db(new[w(14.2, 14.5)]), db(old[w(14.2, 14.5)]), db(old[w(14.7, 14.8)]), db(z[w(14.7, 14.8)])))
