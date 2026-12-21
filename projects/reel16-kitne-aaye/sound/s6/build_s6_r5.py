"""Reel 16, scene 6 round 5: "Ek over, mere saath?" at the door, and the last picture with the knees and the theme. 34.0 s. bash run.sh build_s6_r5.py -> s6-r5.wav, s6-r5-nomusic.wav, stems-r5/
SCENE seconds: S6-1 0.00, S6-3 10.00, his face 15.80, all sound stops 16.75, floor 19.80, face 22.40, S6-6 25.00 (black and white, knees 28.40, theme 29.10), end 34.00. S6-1 is r4's own; tick, ball and roll are r1's own."""
import sys; sys.path.insert(0, "../s3")
import lib_r3; from lib_r3 import *
from scipy.signal import resample_poly, lfilter, fftconvolve
VER = "r5"; os.chdir(f"{HERE}/../s6"); assert not os.path.exists(f"s6-{VER}.wav") and not os.path.exists(f"stems-{VER}"), "never overwrite"
C, FACE, END6, L = 10.00, 15.80, 25.00, 34.00; STOP = FACE + .95; KNEE, THEME = END6 + 3.40, END6 + 4.10; T_ = "takes/"; s = Scene("s6", L); N, T = s.N, s.T
def old(p, a, b, to):                                                                     # a piece of an older stem, moved
    x = sf.read(p, always_2d=True)[0][round(a * SR):round(b * SR)]; y = np.zeros((N, 2)); i = round(to * SR); x = x[:N - i]; y[i:i + len(x)] = x; return y
rms = lambda x: np.sqrt(np.mean(x ** 2)); xf = lambda t, d: np.clip((T - t) / d + .5, 0, 1); eq = lambda a: np.sin(a * np.pi / 2); pad = lambda x: np.pad(x[:N], (0, max(0, N - len(x))))
# ---- the bed: r4's stems, untouched. The morning: one new line, at the level of the old one
W4 = json.load(open("stems-r4/words.json"))
for k in ("kisne", "khud-diya", "khud", "exam"): s.lines[k] = old(f"stems-r4/line-{k}.wav", 0, 23.7, 0); s.words[k] = W4[k]
s.line("subah", T_ + "papa-over-2.mp3", [(.17, 3.97, C + 1.20)], 0, -.1, -16, None, ["PAPA Beta... subah ho gayi.", "PAPA Ek over, mere saath?"])
s.fx["her-breath"] = old("stems-r4/fx-her-breath.wav", 0, 10, 0)
s.fx["vessel"] = old("stems-r4/fx-vessel.wav", 13.0, 13.5, C + .12)                         # now at the head of the morning: in his wait it could be taken for an answer
for k, a, b in (("tick", 17.85, 18.4), ("ball", 22.0, 24.3), ("roll", 23.6, 24.8)): s.fx[k] = old(f"stems-r1/fx-{k}.wav", a, b, a - 14.40 + C + 2.30)
# ---- the knees and the cloth on the tile: a light body thud through clothing, twice (one knee, then the other), and cotton (cuts-knees/f-thud-cloth, the one version that is not heard as a door); quieter than the ball
pk = lambda x: x / np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same").max()); P = lambda x, g=0: pk(x) * db(g)
def lay(*Q):
    y = np.zeros(round(1.8 * SR))
    for x, at in Q: p = abs(x).argmax(); i = round(at * SR) - p; q = x[max(0, -i):]; i = max(0, i); y[i:i + len(q)] += q
    return y
thud = lambda lo, hi: fade(band(load("src/fs-496187.mp3", .035, .33), lo, hi), .006, .12); clo = fade(band(load("../s3/src/fs-481075.mp3", 34.0, 34.5), 300, 2600), .15, .2)
x = lay((P(thud(60, 450)), .7), (P(thud(60, 400), -5), .79), (P(clo, -10), .55), (P(clo[::-1], -13), 1.0)); s.fx["knees"] = pan(room(s.put(pk(x) * db(V0 - 13), KNEE - .7), -14), 0)
# ---- rooms
s.beds["room"] = old("stems-r4/bed-room.wav", 0, 10.2, 0); s.beds["crickets"] = old("stems-r4/bed-crickets.wav", 0, 10.2, 0)
air = lambda a, n: filt(filt(load("../hook/src/fs-565536_10869493.mp3", a, a + n + .1), 140, "high", 4), 6000, "low")[:round(n * SR)]
m = air(17.4 - .1, STOP - C + .1); t = air(15.2, L + .05 - STOP); on = eq(xf(C, .066)); y = np.zeros(N); i, j = round((C - .1) * SR), round(STOP * SR)
y[i:i + len(m)] = m / rms(m) * db(V0 - 34); y[j:] = 0; q = t / rms(t) * db(-60); y[j:j + len(q)] = q[:N - j]; y[j + len(q):] = 0; s.beds["morning-air"] = pan(y * on, 0)
sp = band(load("../s2r3b/src/fs-690626.mp3", 56.0, 63.2), 1500, 9000); sp = pad(np.r_[np.zeros(i), sp]); s.beds["birds"] = pan(sp / rms(sp[round(C * SR):round((C + 6.7) * SR)]) * db(V0 - 27) * on, .4)
# ---- the piano: on from scene 5, cut dead at file 110.09: the C sharp chord struck at 109.80 still rings, the home chord would come at 110.90
Z6 = Z5 + 16.9; lm = long_music(Z6 + L + 1)[round(Z6 * SR):][:N]; tail = sf.read("../s5/stems-r3/music-with-4s-more.wav")[0][round(16.9 * SR):]; k = SR; f = np.linspace(0, 1, k)[:, None]
lm[:k] = tail[:k] * (1 - f) + lm[:k] * f; lm = np.pad(lm, ((0, N - len(lm)), (0, 0))); e = np.interp(T, [0, STOP - .004, STOP], [1, 1, 0])[:, None]; run = lm * e
# ---- the theme comes back: scene 1's own first notes (file 8.38 to 12.50, the A, then the G sharp, end of the four-bar phrase), scene 1's own sound; its last note rings out
os.chdir(f"{HERE}/../music"); Q = json.load(open("../s1r7/cues-r7.json")); B = {"Q": Q}; exec(open("build_music.py").read().split('if __name__')[0].replace('json.load(open("cues.json"))', "Q"), B); o = Q["options"]["2"]; F = o["file"]
A0 = B["attack"](F, 8.39); LAST = B["attack"](F, 11.68); NXT = B["attack"](F, 12.52) - .02; PRE = .012
def ringon(x, sec, order=1500, win=.66):                                                  # the ring goes on by itself: Burg prediction of each channel from its last 0.66 s (12 kHz), so every string keeps its own pitch and its own dying away
    out = []
    for c in (0, 1):
        z = resample_poly(x[:, c], 1, 4); z = z[-round(win * 12000):]; f, b = z[1:].copy(), z[:-1].copy(); a = np.array([1.])
        for _ in range(order):
            g = -2 * (f @ b) / (f @ f + b @ b + 1e-20); a = np.r_[a, 0] + g * np.r_[a, 0][::-1]; f, b = f[1:] + g * b[1:], b[:-1] + g * f[:-1]
        n = round(sec * 12000); h = np.r_[z[-order:], np.zeros(n)]
        for i in range(order, order + n): h[i] = -(a[1:] @ h[i - order:i][::-1])
        out.append(resample_poly(np.r_[z[-order:], h[order:]], 4, 1)[order * 4:])
    return np.stack(out, 1)
full = B["src"](F, A0 - PRE, A0 - PRE + 25); x = full[:round((NXT - A0 + PRE) * SR)].copy(); ov = round(.05 * SR); g = ringon(x[:-ov], 3.2); w = np.linspace(0, np.pi / 2, ov)[:, None]
x[-ov:] = x[-ov:] * np.cos(w) ** 2 + g[:ov] * np.sin(w) ** 2; th = np.vstack([x, g[ov:]]); th[:round(.012 * SR)] *= np.linspace(0, 1, round(.012 * SR))[:, None] ** .5
def tone(y): y = B["hp"](y, o["highpass"]); h = sosfiltfilt(butter(1, 400, "high", fs=SR, output="sos"), y, axis=0); return y + h * (db(o["tilt_dB"]) - 1)
mid = np.median(B["loud"](tone(full), .12)[:2500]); y = tone(th); y = y * db(-np.maximum(B["up"](gaussian_filter1d(B["loud"](y, .12), 3), len(y)) - mid, 0) * (1 - 1 / o["comp"]))[:, None]
tt = np.arange(int(2.6 * SR)) / SR; r = np.random.default_rng(16).normal(0, 1, (len(tt), 2)) * np.exp(-6.91 * tt / 2.0)[:, None]; r[:int(.018 * SR)] = 0; sos = B["sosfilt"]
r = sos(butter(1, 3800, "low", fs=SR, output="sos"), sos(butter(2, 180, "high", fs=SR, output="sos"), r, axis=0), axis=0); r /= np.sqrt((r ** 2).sum(0)); y = y + np.stack([fftconvolve(y[:, c], r[:, c])[:len(y)] for c in (0, 1)], 1) * db(o["reverb_dB"])
os.chdir(f"{HERE}/../s6"); y = y * db(-33 - pl.Meter(SR).integrated_loudness(y[:round(4.1 * SR)])); theme = np.zeros((N, 2)); i = round((THEME - PRE) * SR); y = y[:N - i]; theme[i:i + len(y)] = y                    # ONE gain, no ride: no swell
theme *= np.interp(T, [0, L - .5, L - .01, 99], [1, 1, 0, 0])[:, None] ** 1.5; s.mus = run + theme
for D in (s.lines, s.fx, s.beds):
    for key in D: D[key] = D[key] if key in ("ball", "roll", "morning-air", "knees") else D[key] * e
os.makedirs(f"stems-{VER}"); V, Fx, R = sum(s.lines.values()), sum(s.fx.values()), sum(s.beds.values())
for name, x in ((f"s6-{VER}.wav", V + Fx + R + s.mus), (f"s6-{VER}-nomusic.wav", V + Fx + R)):
    y = limit(x)[:s.NE]; y[-240:] *= np.linspace(1, 0, 240)[:, None]; sf.write(name, y, SR, subtype="PCM_24"); print(name, "%.2f s LUFS %.1f peak %.1f, before the limiter %.1f" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max()), 20 * np.log10(abs(x).max())))
for key, x in {"voice": V, "effects": Fx, "room": R, "music": s.mus, "music-theme": theme, **{"line-" + a: b for a, b in s.lines.items()}, **{"fx-" + a: b for a, b in s.fx.items()}, **{"bed-" + a: b for a, b in s.beds.items()}}.items(): sf.write(f"stems-{VER}/{key}.wav", x[:s.NE].astype("float32"), SR, subtype="FLOAT")
json.dump(s.words, open(f"stems-{VER}/words.json", "w")); json.dump({"first": THEME, "last": round(THEME + LAST - A0, 3), "file_first": A0, "file_last": LAST, "file_next": NXT + .02}, open(f"stems-{VER}/theme.json", "w")); print(open(f"stems-{VER}/theme.json").read())
