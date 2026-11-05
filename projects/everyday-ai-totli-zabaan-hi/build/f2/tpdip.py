"""One local peak touch so the AAC stays under -1.0 dBTP: the AAC of film-FINAL/UNCUT reads -0.99 dBTP at 12.113 s (S1-2, the only spot over -1.05).
Gain -0.3 dB from 12.07 to 12.16 s, 20 ms raised-cosine ramps; the rest of the wav is untouched (bit for bit). Usage: tpdip.py in.wav out.wav"""
import sys, numpy as np, soundfile as sf
x, sr = sf.read(sys.argv[1], dtype='float64', always_2d=True)
t0, t1, r, db = 12.07, 12.16, 0.02, -0.3
g = np.ones(len(x)); a, b, n = int(t0 * sr), int(t1 * sr), int(r * sr); k = 10 ** (db / 20)
ramp = 1 - (1 - k) * (0.5 - 0.5 * np.cos(np.pi * np.arange(n) / n))
g[a - n:a] = ramp; g[a:b] = k; g[b:b + n] = ramp[::-1]
sf.write(sys.argv[2], x * g[:, None], sr, subtype='PCM_24'); print('dip', t0 - r, t1 + r)
