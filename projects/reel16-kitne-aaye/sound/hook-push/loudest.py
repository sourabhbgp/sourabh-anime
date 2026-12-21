"""Is the clang the loudest? K-weighted 0.1 s and 0.2 s maxima of the shout, her line and the clang in the finished mix. loudest.py file clang_second"""
import sys, numpy as np, soundfile as sf
from scipy.signal import lfilter
x, sr = sf.read(sys.argv[1], always_2d=True); c = float(sys.argv[2]); SH = float(sys.argv[3]) if len(sys.argv) > 3 else 1.32
y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x, axis=0); y = lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], y, axis=0)
for w in (.1, .2):
    m = lambda a, b: max(-.691 + 10 * np.log10((y[i:i + int(w * sr)] ** 2).mean(0).sum()) for i in range(int(a * sr), int((b - w) * sr), 240)); print(f"{w} s: her line {m(0, SH - .02):.1f}, shout {m(SH, c - .05):.1f}, clang {m(c - .01, c + .5):.1f}, his breath {m(3.7, 4.7):.1f} LUFS")
