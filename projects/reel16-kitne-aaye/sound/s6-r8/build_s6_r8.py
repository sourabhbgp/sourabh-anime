"""Reel 16 scene 6, round 8 = s6-r7 with two changes only: the last piano theme (29.09 to the end) +8 dB, and at 15.81 a soft wooden door movement of 0.4 s in place of the tick.
Both are laid on the finished mixes as a difference (the limiter does nothing in these places), so every other sample is r7's. Then the same on film-r5.wav > film-r6.wav, at the film's own gain.
Run from sound/s6-r8: bash ../s6/run.sh build_s6_r8.py"""
import sys, glob; sys.path.insert(0, "../s3"); D = __import__("os").getcwd()
from lib345 import *
os.chdir(D); FILM = "../../video/film/"; assert not os.path.exists("s6-r8.wav") and not os.path.exists(FILM + "film-r6.wav"), "never overwrite"
R = {f.split("/")[-1][:-4]: sf.read(f)[0] for f in glob.glob("../s6-r7/stems/*.wav")}; N = len(R["music"]); NE = 34 * SR; O = 3233 * 1600; d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
UP, LEV = 8.0, -13.0
# ---- the door: Kinoton's wooden door coming off its frame, file 0.13 to 0.56 (the second knock at 0.65 stays out); its top held down and its end held up, so it is a movement and not a hit
x = band(load("src/fs-352439.mp3", .13, .56), 180, 4200); e = np.sqrt(np.convolve(x ** 2, np.ones(1440) / 1440, "same")) + 1e-6; x *= np.minimum(8, (e.max() / e) ** .5); x = fade(x, .03, .12)
pk = np.sqrt(np.convolve(x ** 2, np.ones(1440) / 1440, "same").max()); y = np.zeros(N); i = round(15.81 * SR); y[i:i + len(x)] = x / pk * db(V0 + LEV); T = np.arange(N) / SR
door = pan(room(y, -16), .3)[:N] * np.clip((16.6 - T) / .15, 0, 1)[:, None]          # its small room tail is gone 0.15 s before all sound stops
q = abs(door).max(1); on = np.flatnonzero(q > q.max() * db(-28)) / SR; print("door heard %.2f to %.2f, loudest %.3f, peak %.1f; old tick peak %.1f" % (on[0], on[-1], q.argmax() / SR, 20 * np.log10(q.max()), 20 * np.log10(abs(R["fx-tick"]).max())))
dd, dm = door - R["fx-tick"], R["music-theme"] * (db(UP) - 1)
R["fx-door"] = door; tick = R.pop("fx-tick"); R["effects"] = R["effects"] + dd; R["music-theme"] = R["music-theme"] + dm; R["music"] = R["music"] + dm
for k, v in R.items(): sf.write(f"stems/{k}.wav", v.astype("float32"), SR, subtype="FLOAT")
end = np.ones(NE); end[-240:] = np.linspace(1, 0, 240); dd, dm = dd[:NE] * end[:, None], dm[:NE] * end[:, None]
def put(src, dst, o, delta):
    z = sf.read(src)[0]; n = z.copy(); hit = abs(delta).max(1) > 1e-7; idx = np.flatnonzero(hit) + o; n[idx] += delta[hit]; sf.write(dst, n, SR, subtype="PCM_24"); n = sf.read(dst)[0]; assert len(n) == len(z)
    c = np.flatnonzero(abs(n - z).max(1) > 0) / SR; g = np.split(c, np.flatnonzero(np.diff(c) > .5) + 1); print(dst, "%.3f s" % (len(n) / SR), "changed only at", [(round(float(a[0]), 2), round(float(a[-1]), 2)) for a in g], "LUFS %.2f (was %.2f) peak %.2f, in the changed parts %s" % (I(n), I(z), 20 * np.log10(abs(n).max()), [round(20 * np.log10(abs(n[int(a[0] * SR):int(a[-1] * SR)]).max()), 1) for a in g])); return z, n
put("../s6-r7/s6-r7.wav", "s6-r8.wav", 0, dd + dm); put("../s6-r7/s6-r7-nomusic.wav", "s6-r8-nomusic.wav", 0, dd)
w, f = sf.read("../s6-r7/s6-r7.wav")[0], sf.read(FILM + "film-r5.wav")[0]
for a, b in ((15.8, 16.7), (29.1, 33.9)):
    u, v = w[int(a * SR):int(b * SR)].ravel(), f[O + int(a * SR):O + int(b * SR)].ravel(); g = u @ v / (u @ u); print("film gain at %.1f: %+.4f dB, rest %.0f dB of %.0f" % (a, 20 * np.log10(g), d(v - g * u), d(v)))
_, n = put(FILM + "film-r5.wav", FILM + "film-r6.wav", O, (dd + dm) * g)
print("theme alone in the film: %.1f LUFS, was %.1f" % (I(n[round(136.87 * SR):]), I(f[round(136.87 * SR):])))
phone = lambda x: band(x.mean(1), 400, 9000, 4)
for nm, z in (("r5", f), ("r6", n)):
    p = phone(z); print(nm, "phone: theme %.1f, 'Ek over' line %.1f, door 0.4 s %.1f, the 0.4 s before it %.1f" % tuple(d(p[round(a * SR):round(b * SR)]) for a, b in ((136.9, 140.6), (121.27, 122.68), (123.58, 123.98), (123.16, 123.56))))
    print("   0.2 s levels, last 5.2 s:", " ".join("%.0f" % d(z[round(t * SR):round((t + .2) * SR)]) for t in np.arange(136.5, 141.7, .2))); print("   50 ms levels round the door:", " ".join("%.0f" % d(z[round(t * SR):round((t + .05) * SR)]) for t in np.arange(123.45, 124.65, .05)))
