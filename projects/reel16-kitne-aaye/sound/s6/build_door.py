"""The end of the film, sound only, rough. bash run.sh build_door.py : door-rough.wav (cry cut dead in the middle), door-rough-b.wav (cut at its end)."""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); Z = lambda q: pl.Meter(SR, block_size=.2).integrated_loudness(q)
STOP, BALL, CRY = 3.90, 5.90, 8.95; N = round(13.4 * SR); T = np.arange(N) / SR
def put(x, t): y = np.zeros(N); i = round(t * SR); x = x[:N - i]; y[i:i + len(x)] = x; return y
def lev(y, g): return y * db(V0 + g - Z(y))
sub = filt(put(fade(load("takes/papa-subah-2.mp3", .17, 2.24), .005, .04), 1.0), 85, "high"); sub *= db(-20 - Z(sub)); sub = lev(pan(room(tame(comp(sub, -19), -6), -16), -.1), -1)
rm = filt(filt(load("../hook/src/fs-565536_10869493.mp3", 6.0, 6.0 + 13.5), 140, "high", 4), 6000, "low")[:N]; rm = pan(rm / np.sqrt(np.mean(rm ** 2)) * db(V0 - 32), 0)
bi = band(load("../s4/src/fs-854272.mp3", 2.0, 2.0 + 13.5), 1500, 6500)[:N]; bi = pan(bi / np.sqrt(np.mean(bi[:4 * SR] ** 2)) * db(V0 - 31), .4)
live = (sub + rm + bi) * (T < STOP)[:, None]; k = 240; e = round(STOP * SR); live[e - k:e] *= np.linspace(1, 0, k)[:, None]                                # every sound stops, 5 ms
b = band(load("src/fs-394355.mp3", 0, 5.8), 220, 9000); h = 48; v = np.array([abs(b[i:i + h]).max() for i in range(0, len(b) - h, h)]); on = []; i = 2300
while i < len(v):
    if v[i] > .02 and v[i] > 4 * np.median(v[i - 40:i]): on.append(i + int(v[i:i + 8].argmax())); i += 75
    else: i += 1
g = np.zeros(len(b))
for o in on: a = (o - 5) * h; n = int(.22 * SR); g[a:a + n] = np.maximum(g[a:a + n], np.exp(-np.arange(n) / (.055 * SR))[:len(g[a:a + n])])                    # only the bounces, no hiss between them
b = b * g; b0 = on[0] * h; b = b[b0 - 480:]; ball = pan(room(put(b / abs(b).max() * db(-9), BALL - .01), -14), .1); print("bounces at", [round(BALL + (o - on[0]) / 1000, 2) for o in on])
c = filt(put(fade(load("takes/dc-two-5.mp3", 4.15, 6.52), .008, .06), CRY), 85, "high"); c *= db(np.interp(T, [CRY, CRY + .55], [-5, 0])); c = lev(pan(room(c, -15), 0), 3)
for out, end in (("door-rough.wav", CRY + 1.40), ("door-rough-b.wav", CRY + 2.36)):
    assert not os.path.exists(out); M = round((end + 1.6) * SR); q = round(end * SR); y = limit(live + ball + c)[:M]; y[q - 96:q] *= np.linspace(1, 0, 96)[:, None]; y[q:] = 0
    a, z = e, round((BALL - .02) * SR); y[a:z] = 0; sf.write(out, y, SR, subtype="PCM_24")
    d = lambda p, r: 20 * np.log10(np.sqrt((y[round(p * SR):round(r * SR)] ** 2).mean()) + 1e-9)
    print(out, "%.2f s LUFS %.1f peak %.1f | room %.0f, line %.0f, silence %.0f, first bounce %.0f, cry %.0f, last 0.1 s of cry %.0f, after %.0f | silence %.2f s" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max()), d(.1, .9), d(1.1, 3), d(3.9, 5.85), d(5.9, 5.95), d(CRY, end), d(end - .1, end), d(end + .01, end + 1.5), BALL - STOP))
