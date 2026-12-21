"""Reel 16, the ending (scene 6), 28.1 s, from the cut out of scene 5. Plans: director/PLAN-S6-S8-R2.md (S6-1, S6-2), director/PLAN-DOOR.md (from the palm on). bash run.sh build_s6.py [out version]
Writes s6-<v>.wav, s6-<v>-nomusic.wav, stems-<v>/. SCENE seconds: S6-1 0.00, S6-2 9.20, S6-3 14.40, his face 17.90, floor 21.90, face 24.50, black 27.10."""
import sys; sys.path.insert(0, "../s3")
import lib_r3; from lib_r3 import *
from scipy.signal import resample
VER = sys.argv[1] if len(sys.argv) > 1 else "r1"; os.chdir(f"{HERE}/../s6"); assert not os.path.exists(f"s6-{VER}.wav"), "never overwrite"
B, C, L = 9.20, 14.40, 28.10; STOP = C + 4.45; T_ = "takes/"; s = Scene("s6", L)
# ---- voices. Same chain and level as scenes 3 to 5; softer at the bed and at the door
s.line("kisne", T_ + "papa-kisne-3.mp3", [(1.0, 2.46, .50)], -1.5, -.12, -19, None, ["PAPA Yeh kisne utaara?"])
s.line("khud-diya", T_ + "mum-khud-3.mp3", [(2.60, 4.20, 2.16)], -1.5, .2, -18, None, ["MUMMY Usne khud de diya."])
s.line("khud", T_ + "papa-khud-3.mp3", [(2.12, 2.66, 3.90)], -1.5, -.12, -19, None, ["PAPA Khud?"])
s.line("baat", T_ + "papa-baat-2.mp3", [(.02, 2.56, 6.18)], -1.0, -.12, -19, None, ["PAPA Main baat karta hoon.", "PAPA Exam hi toh hai."])
s.line("sogaya", T_ + "papa-sogaya-2.mp3", [(.07, 2.30, B + 2.42)], -2.0, -.12, -16, None, ["PAPA So gaya.", "PAPA Subah."])
s.line("subah", T_ + "papa-subah-2.mp3", [(.17, 2.24, C + 1.12)], 0, -.1, -16, None, ["PAPA Beta... subah ho gayi."])
# ---- small sounds
up = lambda x, r: resample(x, int(len(x) / r)); _ld = lib345.load
def src(x): lib345.load = lambda f, a, b: x                                                                            # give Scene.hit an already made piece
def hit(key, x, t, lev, lo, hi, p, wet, i=.004, o=.06, sec=.03): src(x); s.hit(key, "", 0, 0, t, lev, lo, hi, p, wet, i, o, sec); lib345.load = _ld
g = up(load("src/fs-207116.mp3", 1.85, 4.1), 1.6)                                                                  # the little one's breath, only OUT (a breath in read as a gasp under "Khud?"): a real sleeper, made child-size; every 3 s, the last over by 8.3
for t in (1.75, 4.75): hit("her-breath", g, t, -21, 350, 4000, .28, -14, .4, .7, .2)
hit("her-breath", g[:round(1.05 * SR)], 7.22, -21, 350, 4000, .28, -14, .4, .5, .2)
s.hit("quilt", "../s3/src/fs-481075.mp3", 34.03, 34.28, .10, -20, 300, 4000, -.1, -14, .03, .12)
hit("turns-over", load("src/fs-856380.mp3", 29.15, 29.85), B + .18, -12, 160, 3000, .3, -9, .05, .18, .1)               # behind the shut door, but plain
hit("his-breath", up(load("src/fs-207116.mp3", 1.85, 4.1), 1.12)[:round(1.6 * SR)], B + .72, -12, 200, 2600, .3, -9, .3, .8, .2)
s.hit("vessel", "../s5/src/fs-569388.mp3", 18.82, 19.20, C + 3.12, -20, 300, 3000, .45, -5, .004, .2)                   # after his last word, before the palm lands
s.hit("tick", "../s5/src/fs-735435.mp3", .10, .24, C + 3.50, -11, 250, 6000, .3, -14, .003, .05)
bl = load("src/fs-394355.mp3", 0, 5.8); h = 48; q = band(bl, 220, 9000); v = np.array([abs(q[i:i + h]).max() for i in range(0, len(q) - h, h)]); on = []; i = 2300
while i < len(v):
    if v[i] > .02 and v[i] > 4 * np.median(v[i - 40:i]): on.append(i + int(v[i:i + 8].argmax())); i += 75
    else: i += 1
for k, t in enumerate((7.70, 8.33, 8.79, 9.12, 9.36)):                                                                  # one real tennis ball on tile, its own five bounces, each on its picture frame
    a = on[k] / 1000 - .006; x = load("src/fs-394355.mp3", a, a + .2); hit("ball", x * np.exp(-np.arange(len(x)) / (.06 * SR)), C + t - .006, -8.5 - 4 * k, 170, 9000, .05, -15, .003, .05)
t0, t1 = 9.30, 9.82; n = round((t1 - t0) * SR); w = np.arange(n) / SR; r = load("src/fs-705791.mp3", 5.0, 5.0 + (t1 - t0) + .05)[:n]; r = band(r, 450, 2800); r /= np.sqrt(np.convolve(r ** 2, np.ones(2400) / 2400, "same")) + 1e-6
r *= np.interp(w, [0, .08, .3, n / SR - .03, n / SR], [0, 1, .7, .22, 0]) * (1 + .3 * np.sin(2 * np.pi * np.cumsum(np.interp(w, [0, n / SR], [10, 4])) / SR)); hit("roll", r, C + t0, -20, 400, 2800, 0, -15, .003, .01, .05)
# ---- rooms: scene 5's room runs out over the cut, then her room, the passage, the morning; from the stop on only a trace of air
N = s.N; T = s.T; xf = lambda t, d: np.clip((T - t) / d + .5, 0, 1); rms = lambda x: np.sqrt(np.mean(x ** 2)); eq = lambda a: np.sin(a * np.pi / 2)
old = lambda x, lev: x / rms(x[:round(16.9 * SR)]) * db(V0 + lev); z5 = round(16.9 * SR); pad = lambda x: np.pad(x[:N], (0, max(0, N - len(x))))
rt = pad(old(flat(ROOM0 + .3 + 13.6 + 17.5, round(19.4 * SR)), -33)[z5:]); ct = pad((old(crickets(1.0, round(17.9 * SR)), -42))[z5:])
hv = filt(filt(load("../hook/src/fs-565536_10869493.mp3", 3.0, 3.1 + L + .4), 140, "high", 4), 6000, "low"); hv = pad(hv / rms(hv[:round(L * SR)]))
i0 = 1 - xf(.15, .3); night = eq(1 - xf(C, .066)) * eq(1 - i0); c2 = crickets(58.0, round(16 * SR)); c2 = pad(c2 / rms(c2))
air = eq(xf(C, .066)); ap = db(np.interp(T, [0, STOP - .004, STOP, 99], [V0 - 34, V0 - 34, -60, -60]))
s.beds["room"] = pan(rt * eq(i0) + hv * db(V0 - 34 + np.interp(T, [0, B - .03, B + .03, 99], [0, 0, 1, 1])) * night, 0)
s.beds["crickets"] = pan(ct * eq(i0) + c2 * db(V0 - 42 - np.interp(T, [0, B - .03, B + .03, 99], [3, 3, 6, 6])) * night, .3)
s.beds["morning-air"] = pan(hv * ap * air, 0)
sp = band(load("../s2r3b/src/fs-690626.mp3", 56.0, 60.7), 1500, 9000); sp = pad(np.r_[np.zeros(round((C - .1) * SR)), sp]); s.beds["birds"] = pan(sp / rms(sp[round(C * SR):round((C + 4.4) * SR)]) * db(V0 - 27) * air, .4)
# ---- the one theme: runs on from scene 5 without a join, 6 dB down for the listening, back up, and cut dead when he sees
Z6 = Z5 + 16.9; lib_r3.DRAWN[-1:] = [(Z6, -23), (Z6 + 8.65, -23), (Z6 + 9.20, -29), (Z6 + B + 1.60, -29), (Z6 + C - .2, -23), (Z6 + 60, -23)]
lm = long_music(Z6 + L + 1)[round(Z6 * SR):][:N]; tail = sf.read("../s5/stems-r3/music-with-4s-more.wav")[0][z5:]; k = SR; f = np.linspace(0, 1, k)[:, None]; lm[:k] = tail[:k] * (1 - f) + lm[:k] * f; s.mus = np.pad(lm, ((0, N - len(lm)), (0, 0)))
e = np.interp(T, [0, STOP - .004, STOP], [1, 1, 0])[:, None]; keep = ("ball", "roll"); s.mus = s.mus * e
for D in (s.lines, s.fx, s.beds):
    for key in D: D[key] = D[key] if key in keep + ("morning-air",) else D[key] * e
# ---- write
os.makedirs(f"stems-{VER}"); V, F, R = sum(s.lines.values()), sum(s.fx.values()), sum(s.beds.values())
for name, x in ((f"s6-{VER}.wav", V + F + R + s.mus), (f"s6-{VER}-nomusic.wav", V + F + R)):
    y = limit(x)[:s.NE]; sf.write(name, y, SR, subtype="PCM_24"); print(name, "%.2f s LUFS %.1f peak %.1f, before the limiter %.1f" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max()), 20 * np.log10(abs(x).max())))
for key, x in {"voice": V, "effects": F, "room": R, "music": s.mus, **{"line-" + a: b for a, b in s.lines.items()}, **{"fx-" + a: b for a, b in s.fx.items()}, **{"bed-" + a: b for a, b in s.beds.items()}}.items(): sf.write(f"stems-{VER}/{key}.wav", x[:s.NE].astype("float32"), SR, subtype="FLOAT")
json.dump(s.words, open(f"stems-{VER}/words.json", "w"))
