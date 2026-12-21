"""Round 2: scene 4 as build_s4.py, only the ending is new: the piano does not fade, it goes on into scene 5. Plan: director/PLAN-S4-R2.md. Run from sound/s4, packages as ../s3/build_s3.py"""
import sys; sys.path.insert(0, "../s3")
from lib_r2 import *
os.chdir(f"{HERE}/../s4"); s = Scene2("s4", 17.5); T_ = "takes/"; X = f"{HERE}/src/"
s.line("ask", T_ + "beta-ask-5.mp3", [(0, 1.05, .32), (1.25, 3.42, 1.78)], -2, -.12, -13, None, ["BETA Mummy...", "BETA thodi der aapke paas baith jaaun?"])      # 1.6 m off, a little room; the wait is 0.2 s longer than in the take
s.line("aao", T_ + "mum-aao-3.mp3", [(3.44, 4.70, 3.84)], -1.5, .2, -18, None, ["MUMMY Aao na,", "MUMMY beta.@4.52"])
s.line("test", T_ + "mum-test-3.mp3", [(.05, 1.40, 7.96)], -1.5, .18, -18, None, ["MUMMY Test ka result aaya?"])
s.line("abhi", T_ + "beta-abhi-1.mp3", [(.02, 1.45, 10.02)], -2.5, -.1, -19, None, ["BETA Abhi nahi aaya."])
s.line("tension", T_ + "beta-tension-2.mp3", [(0, 2.25, 11.50)], -1, -.1, -18, None, ["BETA Aa jayega.", "BETA Aap tension mat lo."])
s.line("breath-out", T_ + "beta-breath-2.mp3", [(1.55, 2.55, 6.08)], -14, -.1, -20, 7000, ["BETA (long breath out)"])
s.line("breath-in", T_ + "beta-breath-2.mp3", [(4.05, 4.62, 7.50)], -11, -.1, -20, 8000, ["BETA (short breath in)"])
N = "../s2v5/src/fs-505487.mp3"                                                                                                    # Mummy's needles: a different click every time, uneven, never on a word
for i, (a, t, l) in enumerate([(10.570, 0.10, -22), (11.560, 0.52, -23), (21.435, 0.80, -24), (30.565, 5.30, -23), (52.330, 5.62, -24.5), (58.380, 6.30, -26), (84.570, 7.32, -26), (46.240, 9.42, -24), (54.160, 9.78, -25), (88.875, 13.92, -23), (90.375, 14.28, -24), (99.180, 14.70, -24), (55.540, 15.30, -23), (103.380, 15.76, -25)]):
    s.hit("needles", N, a - .012, a + .15, t - .012, l + 4, 1000 - 60 * (i % 3), 8000 - 600 * (i % 4), .5 if t < 5 or t > 15 else .4, -20, .002, .07, .015)
s.hit("cushion", "src/fs-154785.mp3", .55, 1.38, 4.84, -21, 300, 3500, 0, -18, .22, .35, .1)
s.hit("cloth", X + "fs-481075.mp3", 35.30, 35.95, 5.15, -21, 300, 6000, -.05, -20, .15, .25, .1)
s.hit("cloth", X + "fs-850704.mp3", 2.30, 2.75, 11.46, -17, 300, 6500, -.1, -20, .05, .18, .1)
s.hit("cushion-back", "src/fs-154785.mp3", 1.30, 1.90, 15.12, -21, 300, 3500, -.3, -16, .05, .3, .1)
s.bed("room", flat(ROOM0 + .3 + 13.6, s.N), -33, [(0, 0), (20, 0)])                                                                  # the same recording runs on from scene 3's last sample
b = band(load("src/fs-854272.mp3", 10.0, 29.5), 1500, 6500); q = 20 * np.log10(np.sqrt(np.convolve(b ** 2, np.ones(4800) / 4800, "same")) + 1e-9); b *= db(-np.maximum(q - np.median(q) - 5, 0) * .7)      # single loud calls held down
s.bed("birds", b, -38, [(0, -8), (.05, 0), (3.6, 0), (5.2, -6), (7.2, -9), (11, -10), (15, -16), (16.4, -60), (30, -60)], -.45)
s.bed("children", band(load("../s2v5/src/fs-634978.mp3", 24.0, 43.0), 250, 2200), -36, [(0, -10), (.05, 0), (3.4, 0), (4.5, -40), (4.6, -90), (30, -90)], -.55)
# ---- the Schubert: the very next note after the one scene 2 stopped on (file 49.87), unbroken; walks out with him
t0, f0 = 5.80, 49.87 - .012; src = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{f0:.4f}", "-t", "11.2", "-i", "../music/src/schubert-d959-andantino-pitman.flac", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
m = np.frombuffer(src, np.float32).reshape(-1, 2).astype(float); from scipy.signal import butter, sosfiltfilt; from scipy.ndimage import gaussian_filter1d
m = sosfiltfilt(butter(2, 90, "high", fs=SR, output="sos"), m, axis=0); m[:480] *= np.linspace(0, 1, 480)[:, None]; mu = np.zeros((s.N, 2)); i = round((t0 - .012) * SR); mu[i:i + len(m)] = m[:s.N - i]
VS = -12.9                                                                                                                           # scene 1's voice level: the zero of the "21 dB under" in the approved mixes
def curve(x, sec): 
    y = pl.Meter(SR); z = x.copy()
    from scipy.signal import lfilter
    for f in y._filters.values(): z = lfilter(f.b, f.a, z, axis=0) * f.passband_gain
    p = (z ** 2).sum(1); n = len(p) // 480; return -.691 + 10 * np.log10(gaussian_filter1d(p[:n * 480].reshape(n, 480).mean(1), sec * 40, mode="nearest") + 1e-10)
P = [(0, -18), (7.1, -18), (7.45, -21), (13.3, -21), (13.9, -20), (20, -20)]; tt = np.arange(s.N // 480) / 100; L0 = curve(mu, 1.5); on = (tt > 5.9) & (tt < 16.4); g = np.where(on, VS + np.interp(tt, *zip(*P)) - L0, 0)
g = np.interp(tt, tt[on], g[on]); g = gaussian_filter1d(g, 40, mode="nearest"); mu *= db(np.interp(s.T, tt, g))[:, None]
for _ in range(2):                                                                                                                   # settle on the drawn level, as build_music.py does
    e = np.where(on, VS + np.interp(tt, *zip(*P)) - curve(mu, 1.5), 0); e = np.interp(tt, tt[on], e[on]); mu *= db(np.interp(s.T, tt, gaussian_filter1d(e, 45, mode="nearest") * .8))[:, None]
lm = long_music()[:s.N]; w = np.clip((s.T - 14.2) / .8, 0, 1)[:, None]; mu = mu * (1 - w) + lm * w; s.mus = mu                          # to 14.20 sample for sample round 1, from 15.00 the one long piece (same recording, same place)
s.write()
