"""Listening file: last 6 s of scene 4 (r8), scene 5 (r4), scene 6 (r7) to the end of the bed. bash ../s6/run.sh join_s4_s5_s6.py"""
import os, numpy as np, soundfile as sf
SR = 48000; assert not os.path.exists("s4end-s5-s6.wav"); rd = lambda f: sf.read(f)[0]; d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); D4, D5, D6 = "../s4-r8/", "", "../s6-r7/"
cat = lambda a, b, c: np.vstack([rd(a)[-6 * SR:], rd(b), rd(c)[:10 * SR]]); J = cat(D4 + "s4-r8.wav", "s5-r4.wav", D6 + "s6-r7.wav"); f = J.copy(); f[:240] *= np.linspace(0, 1, 240)[:, None]; f[-2400:] *= np.linspace(1, 0, 2400)[:, None]; sf.write("s4end-s5-s6.wav", f, SR, subtype="PCM_24"); print("%.2f s" % (len(f) / SR))
for k in ("music", "bed-room"):
    x = cat(*(p + f"stems/{k}.wav" for p in (D4, D5, D6)))
    for n, t in (("4 > 5", 6.0), ("5 > 6", 26.4)): q = round(t * SR); s = abs(np.diff(x[q - 2400:q + 2400], axis=0)).max(1); print(k, n, "step %.5f, usual %.5f | 0.1 s levels" % (s[2399], np.percentile(s, 99)), " ".join("%.0f" % d(x[q + i * 4800:q + (i + 1) * 4800]) for i in range(-6, 6)))
