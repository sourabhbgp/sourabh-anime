"""Reel 16, scene 6 round 4: the bat first, no night door, 23.7 s. bash run.sh build_s6_r4.py -> s6-r4.wav, s6-r4-nomusic.wav, stems-r4/
SCENE seconds: S6-1 0.00, S6-3 10.00, his face 13.50, all sound stops 14.45, floor 17.50, face 20.10, black 22.70. From the morning door on every voice, sound and air stem is s6-r1's own, moved 4.40 s earlier; the piano runs on from scene 5 and so is at another place of the same piece."""
import sys; sys.path.insert(0, "../s3")
import lib_r3; from lib_r3 import *
from scipy.signal import resample
VER = "r4"; os.chdir(f"{HERE}/../s6"); assert not os.path.exists(f"s6-{VER}.wav") and not os.path.exists(f"stems-{VER}"), "never overwrite"
C, L, MOVE = 10.00, 23.70, 4.40; STOP = C + 4.45; T_ = "takes/"; s = Scene("s6", L); N, T = s.N, s.T
s.line("kisne", T_ + "papa-kisne-3.mp3", [(1.0, 2.46, 1.10)], -1.5, -.12, -19, None, ["PAPA Yeh kisne utaara?"])
s.line("khud-diya", T_ + "mum-khud-3.mp3", [(2.60, 4.20, 2.78)], -1.5, .2, -18, None, ["MUMMY Usne khud de diya."])
s.line("khud", T_ + "papa-khud-3.mp3", [(2.12, 2.66, 4.79)], -1.5, -.12, -19, None, ["PAPA Khud?"])
s.line("exam", T_ + "papa-exam-5.mp3", [(3.72, 6.36, 6.82)], -1.0, -.12, -19, None, ["PAPA Exam hi toh hai.", "PAPA Subah baat karta hoon."])
# ---- her breath out, twice: alone on the bat, then low under Mummy. None from 4.4 on: after "Khud?" it could be taken for Papa's
def breath(a, L=.95, i=.3, o=.55):                                                      # an even slice of one long breath out of a real sleeper, child-size, slow in, slower out (the first try read as a gasp)
    x = load("src/fs-207116.mp3", a, a + L * 1.5 + .1); x = band(resample(x, int(len(x) / 1.5)), 250, 1700)[:round(L * SR)]; q = np.sqrt(np.convolve(x ** 2, np.ones(4800) / 4800, "same")) + 1e-6; x = x * (np.median(q) / q) ** .6
    w = np.ones(len(x)); p, k = round(i * SR), round(o * SR); w[:p] = np.sin(np.linspace(0, np.pi / 2, p)) ** 2; w[-k:] = np.cos(np.linspace(0, np.pi / 2, k)) ** 2; x = x * w; y = band(x, 300, 3800, 4); return x / np.sqrt(np.convolve(y ** 2, np.ones(9600) / 9600, "same").max())
y = np.zeros(N)
for a, t, lev in ((2.2, .05, -19), (7.3, 3.12, -21)): x = breath(a); i = round(t * SR); y[i:i + len(x)] += x * db(V0 + lev)
s.fx["her-breath"] = pan(room(y, -10), .28)
# ---- rooms: scene 5's room runs out over the cut, her room to the morning
xf = lambda t, d: np.clip((T - t) / d + .5, 0, 1); rms = lambda x: np.sqrt(np.mean(x ** 2)); eq = lambda a: np.sin(a * np.pi / 2); pad = lambda x: np.pad(x[:N], (0, max(0, N - len(x))))
z5 = round(16.9 * SR); old = lambda x, lev: x / rms(x[:z5]) * db(V0 + lev)
rt = pad(old(flat(ROOM0 + .3 + 13.6 + 17.5, round(19.4 * SR)), -33)[z5:]); ct = pad(old(crickets(1.0, round(17.9 * SR)), -42)[z5:])
hv = filt(filt(load("../hook/src/fs-565536_10869493.mp3", 3.0, 3.1 + 28.1 + .4), 140, "high", 4), 6000, "low"); hv = pad(hv / rms(hv[:round(28.1 * SR)]))
i0 = 1 - xf(.15, .3); night = eq(1 - xf(C, .066)) * eq(1 - i0); c2 = crickets(58.0, round(16 * SR)); c2 = pad(c2 / rms(c2))
s.beds["room"] = pan(rt * eq(i0) + hv * db(V0 - 34) * night, 0); s.beds["crickets"] = pan(ct * eq(i0) + c2 * db(V0 - 45) * night, .3)
# ---- from the morning on: r1's own stems
i, j = round((C - .1) * SR), round((C - .1 + MOVE) * SR)
def r1(k): x = sf.read(f"stems-r1/{k}.wav", always_2d=True)[0]; y = np.zeros((N, 2)); q = x[j:]; y[i:i + len(q)] = q[:N - i]; return y
s.lines["subah"] = r1("line-subah"); s.words["subah"] = ["PAPA Beta... subah ho gayi."]
for k in ("vessel", "tick", "ball", "roll"): s.fx[k] = r1("fx-" + k)
for k in ("birds", "morning-air"): s.beds[k] = r1("bed-" + k)
# ---- the piano: on from scene 5 without a join, scene 5's level all through, cut dead at file 107.79: a plain held A, before the grace note at 107.87
Z6 = Z5 + 16.9; lm = long_music(Z6 + L + 1)[round(Z6 * SR):][:N]; tail = sf.read("../s5/stems-r3/music-with-4s-more.wav")[0][z5:]; k = SR; f = np.linspace(0, 1, k)[:, None]
lm[:k] = tail[:k] * (1 - f) + lm[:k] * f; s.mus = np.pad(lm, ((0, N - len(lm)), (0, 0))); e = np.interp(T, [0, STOP - .004, STOP], [1, 1, 0])[:, None]; s.mus = s.mus * e * db(np.interp(T, [0, STOP - .42, STOP - .05, 99], [0, 0, 8, 8]))[:, None]          # the last note is held up while it dies away, so the stop cuts something
for D in (s.lines, s.fx, s.beds):
    for key in D: D[key] = D[key] if key in ("ball", "roll", "morning-air") else D[key] * e
os.makedirs(f"stems-{VER}"); V, F, R = sum(s.lines.values()), sum(s.fx.values()), sum(s.beds.values())
for name, x in ((f"s6-{VER}.wav", V + F + R + s.mus), (f"s6-{VER}-nomusic.wav", V + F + R)):
    y = limit(x)[:s.NE]; sf.write(name, y, SR, subtype="PCM_24"); print(name, "%.2f s LUFS %.1f peak %.1f, before the limiter %.1f" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max()), 20 * np.log10(abs(x).max())))
for key, x in {"voice": V, "effects": F, "room": R, "music": s.mus, **{"line-" + a: b for a, b in s.lines.items()}, **{"fx-" + a: b for a, b in s.fx.items()}, **{"bed-" + a: b for a, b in s.beds.items()}}.items(): sf.write(f"stems-{VER}/{key}.wav", x[:s.NE].astype("float32"), SR, subtype="FLOAT")
json.dump(s.words, open(f"stems-{VER}/words.json", "w"))
