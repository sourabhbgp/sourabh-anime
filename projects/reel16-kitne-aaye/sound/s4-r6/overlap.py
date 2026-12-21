"""M1 take x overlap: which keeps her "Taiyaari" clear while she still talks over his "main". Writes check/ov-*.wav (6.3 to 9.6 of the film clock)"""
import sys; sys.path.insert(0, "../s3"); D = __import__("os").getcwd()
from lib345 import *
os.chdir(D); B = 20 / 30; bed = sum(sf.read(f"stems/{k}.wav")[0] for k in ("room", "music", "effects")); a, b = round(6.3 * SR), round(9.6 * SR)
V = {"2": ("m1-2", (0, .70), (1.21, 1.545)), "1": ("m1-1", (.22, 1.06), (1.72, 2.10))}
for t, (f, p, q) in V.items():
    for ov in (.10, .05, 0.0):                       # seconds of "main" left when her T sounds (T = 0.05 s into her part)
        s = Scene("x", 12); e = 8.46 + ov; m = e - (q[1] - q[0]); s.line("m1", f"takes/{f}.mp3", [(*p, m - .30 - (p[1] - p[0])), (*q, m)], -1.5, -.1, -18, None); s.line("m2", "takes/m2-1.mp3", [(.13, 1.12, 8.41), (1.22, 1.80, 9.40)], -1.5, .18, -18, None)
        v = sum(s.lines.values())[round(B * SR):]; y = limit(v[a:b] + bed[a:b]); sf.write(f"check/ov-{t}-{round(ov * 100):02d}.wav", y, SR, subtype="PCM_24")
        if ov == 0: w = s.lines["m1"][round(B * SR):][a:b]; sf.write(f"check/solo-{t}.wav", w, SR, subtype="PCM_24")
