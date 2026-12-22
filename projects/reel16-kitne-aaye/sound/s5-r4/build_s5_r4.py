"""Reel 16 scene 5 with the push, round 4: 20.40 s = 612 frames. Plan: director/PLAN-S5-PUSH.md. Run from sound/s5-r4: bash ../s6/run.sh build_s5_r4.py
0 to 2.45 the hook's own stems (../hook-push/stems-r7), voices at this film's level; clang 5 dB under the hook's, more room; from 13.10 scene 5 r3's own stems, 3.50 s later, sample for sample.
Piano: ../s4-r8/stems/music-for-s5.wav from 0.00, untouched. Room: scene 4's recording runs on (file 42.77), it ends at 57.2, so it goes over to an earlier stretch of itself (13.5 on, heard some 45 s before) under "Aapne bola tha"."""
import sys; sys.path.insert(0, "../s3"); D = __import__("os").getcwd()
from lib345 import *
os.chdir(D); assert not os.path.exists("s5-r4.wav"), "never overwrite"; L = 20.4; s = Scene("s5", L); N, NE, T = s.N, s.NE, s.T; F = 1600
H = lambda n: sf.read(f"../hook-push/stems-r7/{n}.wav")[0]; O = lambda n: sf.read(f"../s5/stems-r3/{n}.wav")[0]
def at(x, frames, a=0., b=99., g=0.):                              # a stem's seconds a to b, moved by whole samples
    y = np.zeros((N, 2)); i, j = round(a * SR), min(round(b * SR), len(x)); k = i + round(frames * F); m = min(j - i, N - k); y[k:k + m] = x[i:i + m]; return y * db(g)
rms = lambda x: np.sqrt(np.mean(x ** 2)); pk30 = lambda x: np.sqrt(np.convolve((x ** 2).mean(1), np.ones(1440) / 1440, "same").max())
# ---- 1, 2: the hook again
s.lines["sister"] = at(H("line-sister"), 0, g=1.0); s.lines["beta"] = at(H("line-beta"), 0, g=1.0)
for k in ("cloth", "tear", "chair", "push", "steps", "land"): s.fx[k] = at(H("fx-" + k), 0)
s.fx["ball"] = at(H("fx-ball"), 0)
h = at(H("fx-thali"), 0); m = h.mean(1); wet = room(m, 0) - m          # only the room's part
wet = filt(wet, 5000, "low", 1); y = h + pan(wet * db(-5) * rms(m) / rms(wet), .12); s.fx["thali"] = y * pk30(h) / pk30(y) * db(-5)
s.lines["his-breath"] = at(H("line-his-breath"), -17.4, 3.9, g=2.0)       # 3.50 to 4.25
s.lines["breath-out"] = at(O("line-breath-out"), 33)                 # +1.10 s
# ---- the washing-up: one recording; it runs, stops dead at the clang, two soft touches 5.40, gone by 6.30
def dishes(a, b, t, lev, fi, fo, sq=.45):
    x = band(load("../s5/src/fs-569388.mp3", a - .5, b + .5), 300, 3200); e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, "same")) + 1e-6; x = x * (e / e.max()) ** (sq - 1); i, j = round(.5 * SR), round((.5 + b - a) * SR); x = x[i:j]   # the hard touches held down, the water comes up
    p = np.sqrt(np.convolve(x ** 2, np.ones(1440) / 1440, "same").max()); return pan(room(s.put(fade(x, fi, fo), t), -10) * db(V0 + lev) / p, .4)
s.fx["washing-up"] = dishes(27.88, 29.73, .60, -16, .10, .010) + dishes(39.10, 39.98, 5.40, -19, .02, .25)      # the two stretches a tagger hears as dishes; touches 1.4 and 2.0 to 2.2, in the gaps of the voices
s.fx["washing-up"] *= s.env([(0, 0), (1.55, 0), (1.7, -6), (2.32, -6), (2.36, 0), (30, 0)])[:, None]      # off the word "se"
s.hit("rustle", "../s3/src/fs-481075.mp3", 34.75, 35.10, 5.20, -21, 300, 4000, .3, -10, .05, .18, .08)           # she gets up; the cloth of her landing, softer
# ---- 7: r3 from 9.60 on
for k in ("bola", "kisi"): s.lines[k] = at(O("line-" + k), 105, 9.0)
s.fx["sleeves"] = at(O("fx-sleeves"), 105); s.fx["palms"] = at(O("fx-palms"), 105)
# ---- the room
Z = 18.9 + 716 / 30; S4 = sf.read("../s4-r8/stems/bed-room.wav")[0].mean(1); q = 2 * SR; a = flat(Z - 2, round(16.3 * SR)); a4 = S4[-q:]
c = max(range(-60, 61), key=lambda k: a[4800 + k:q - 4800 + k] @ a4[4800:q - 4800]); u = a[4800 + c:q - 4800 + c]; v = a4[4800:q - 4800]; g = (u @ v) / (u @ u); print("room against scene 4: shift %d samples, corr %.4f, gain %.2f dB" % (c, (u @ v) / np.sqrt((u @ u) * (v @ v)), 20 * np.log10(g)))
a = a[q + c:] * g; b = flat(13.5, round(8.5 * SR)); i, j = round(13.35 * SR), round(14.15 * SR); b *= rms(a[round(9 * SR):i]) / rms(b[SR:]); th = np.linspace(0, np.pi / 2, j - i); r = np.zeros(N); r[:i] = a[:i]; r[i:j] = a[i:j] * np.cos(th) + b[:j - i] * np.sin(th); k = min(N - j, len(b) - j + i); r[j:j + k] = b[j - i:j - i + k]
s.beds["room"] = np.stack([r, r], 1) * (rms(S4) and rms(sf.read("../s4-r8/stems/bed-room.wav")[0][-q:, 0]) / rms(a4)); s.bed("crickets", crickets(1.0, N), -42, [(0, -12), (.06, 0), (30, 0)], .3)
m5 = sf.read("../s4-r8/stems/music-for-s5.wav")[0]; s.mus = np.vstack([m5, np.zeros((N, 2))])[:N]
# ---- out: no fade at the end, scene 6 goes on from the same sample
V, X, B = sum(s.lines.values()), sum(s.fx.values()), sum(s.beds.values())
for n, x in (("s5-r4.wav", V + X + B + s.mus), ("s5-r4-nomusic.wav", V + X + B)):
    y = limit(x)[:NE]; sf.write(n, y, SR, subtype="PCM_24"); print(n, "%.3f s %.1f frames LUFS %.1f peak %.1f, before the limiter %.1f" % (len(y) / SR, len(y) / F, I(y), 20 * np.log10(abs(y).max()), 20 * np.log10(abs(x).max())))
for n, x in {"voice": V, "effects": X, "room": B, "music": s.mus, **{"line-" + k: v for k, v in s.lines.items()}, **{"fx-" + k: v for k, v in s.fx.items()}, **{"bed-" + k: v for k, v in s.beds.items()}}.items(): sf.write(f"stems/{n}.wav", x[:NE].astype("float32"), SR, subtype="FLOAT")
np.save("check/tail.npy", np.hstack([s.beds["room"][NE:], s.beds["crickets"][NE:]]))                      # 1 s more of both beds, for scene 6's head
