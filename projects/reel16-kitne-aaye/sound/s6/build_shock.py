"""The door, shock. bash run.sh build_shock.py : shock-A.wav (no voice), shock-B.wav (one broken sound, cut), shock-C.wav (last Schubert chord)."""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); Z = lambda q: pl.Meter(SR, block_size=.2).integrated_loudness(q)
LINE, PALM, WOOD, STOP, BALL, STILL, END = 1.45, 3.95, 4.30, 4.60, 6.85, 10.10, 11.60; TOT = 17.6; N = round(TOT * SR); T = np.arange(N) / SR
def put(x, t): y = np.zeros(N); i = round(t * SR); x = x[:N - i]; y[i:i + len(x)] = x; return y
def lev(y, g): return y * db(V0 + g - Z(y))
pk = lambda x, d: x / abs(x).max() * db(d); rms = lambda x: np.sqrt(np.mean(x ** 2))
sub = filt(put(fade(load("takes/papa-subah-2.mp3", .17, 2.24), .005, .04), LINE), 85, "high"); sub *= db(-20 - Z(sub)); sub = lev(pan(room(tame(comp(sub, -19), -6), -16), -.1), -1)
rm = filt(filt(load("../hook/src/fs-565536_10869493.mp3", 6.0, 6.1 + TOT), 140, "high", 4), 6000, "low")[:N]; rm = np.pad(rm, (0, N - len(rm))); rm = rm / rms(rm[:4 * SR])
bi = band(load("../s4/src/fs-854272.mp3", 2.0, 2.0 + 6), 1500, 6500); bi = np.pad(bi, (0, N - len(bi))); bi = pan(bi / rms(bi[:4 * SR]) * db(V0 - 29), .4)
palm = pan(room(put(pk(fade(band(load("../s1/src/fs-802602.mp3", 5.84, 6.05), 120, 5000), .004, .06), -12), PALM), -16), .25)
wood = pan(room(put(pk(fade(band(load("../s5/src/fs-735435.mp3", .10, .27), 250, 6000), .003, .06), -16), WOOD), -14), .3)
g = np.interp(T, [0, STOP - .006, STOP], [1, 1, 0]); live = (sub + bi + palm + wood) * g[:, None]                                                  # every sound stops
air = pan(rm * db(np.interp(T, [0, STOP - .006, STOP, TOT], [V0 - 32, V0 - 32, -60, -60])), 0)                                                       # only the trace of the room stays
b = band(load("src/fs-394355.mp3", 0, 5.8), 220, 9000); h = 48; v = np.array([abs(b[i:i + h]).max() for i in range(0, len(b) - h, h)]); on = []; i = 2300
while i < len(v):
    if v[i] > .02 and v[i] > 4 * np.median(v[i - 40:i]): on.append(i + int(v[i:i + 8].argmax())); i += 75
    else: i += 1
e = np.zeros(len(b))
for o in on: a = (o - 5) * h; n = int(.22 * SR); e[a:a + n] = np.maximum(e[a:a + n], np.exp(-np.arange(n) / (.055 * SR))[:len(e[a:a + n])])
b = (b * e)[on[0] * h - 480:]; last = BALL + (on[-1] - on[0]) / 1000
r = band(load("src/fs-705791.mp3", 5.0, 5.0 + STILL + .02 - last + .1), 180, 3500); k = np.arange(len(r)) / SR; D = STILL - last
ph = 2 * np.pi * np.cumsum(np.interp(k, [0, D], [4.2, .8])) / SR; r = r / rms(r) * np.interp(k, [0, .12, D * .55, D, D + .02], [0, 1, .55, .16, 0]) * (1 + .35 * np.sin(ph))      # rolls, slower, stands still
ball = pan(room(put(pk(b, -9), BALL - .01), -14), .1) + pan(room(put(r * db(-37), last), -16), -.05)
print("bounces", [round(BALL + (o - on[0]) / 1000, 2) for o in on], "rolls to", STILL)
x = fade(filt(load("takes/sh-7.mp3", 1.66, 2.56), 85, "high"), .008, .004); vo = lev(pan(room(put(x, END - .90), -15), 0), -3)
a0 = 534.04; m = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a0), "-t", "8", "-i", "../music/src/schubert-d959-andantino-pitman.flac", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
mu = np.zeros((N, 2)); i = round(STILL * SR); m = m[:N - i]; mu[i:i + len(m)] = m; mu[i:i + 480] *= np.linspace(0, 1, 480)[:, None]; mu *= db(V0 - 13 - 20 * np.log10(rms(mu[i:i + 2 * SR])) - 3) * np.interp(T, [0, TOT - 2.5, TOT], [1, 1, 0])[:, None]
d = lambda y, p, q: 20 * np.log10(rms(y[round(p * SR):round(q * SR)]) + 1e-9)
for n, z, end in (("A", 0, END), ("B", vo, END), ("C", mu, TOT)):
    out = f"shock-{n}.wav"; assert not os.path.exists(out); y = limit(live + air + ball + z)[:round(end * SR)]; f = 144 if n == "B" else 960; y[-f:] *= np.linspace(1, 0, f)[:, None]; sf.write(out, y, SR, subtype="PCM_24")
    print(out, "%.2f s LUFS %.1f peak %.1f | morning %.0f line %.0f palm %.0f wood %.0f silence %.0f bounce %.0f roll %.0f after %.0f last .9 s %.0f" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max()), d(y, .1, 1.2), d(y, 1.5, 3.4), d(y, PALM, PALM + .1), d(y, WOOD, WOOD + .1), d(y, 4.7, 6.8), d(y, BALL, BALL + .05), d(y, last + .15, STILL - .1), d(y, 10.3, 10.65), d(y, 10.7, 11.59)))
