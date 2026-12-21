"""Rough listening piece, scene 8: grief-rough.wav. bash run.sh build_grief.py [out]. Not the film mix. Same voice level, room and limiter as scenes 3 to 5."""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
out = sys.argv[1]; O = dict(a.split("=") for a in sys.argv[2:]); PT, MT, MG, NM, DG = O.get("papa", "12"), float(O.get("mt", 10.1)), float(O.get("mg", -5)), O.get("music", "1"), O.get("mum", "5")
PC = {"12": (0, 7.95, 5.2), "8": (1.0, 8.4, 5.2), "10": (0.1, 7.95, 5.2), "11": (4.1, 9.3, 5.6), "13": (.9, 9.1, 5.2)}[PT]; MC = {"6": (.12, 5.30), "7": (.12, 5.0), "3": (.1, 4.0), "8": (0, 6.4), "1": (0, 5.0), "5": (4.35, 10.6), "2": (0, 6.2)}[DG]; SD = O.get("sis", "1")
os.chdir(f"{HERE}/../s6"); assert not os.path.exists(out), "never overwrite"
L = 24.7; N = round(L * SR); T = np.arange(N) / SR; Z = lambda q: pl.Meter(SR, block_size=.2).integrated_loudness(q)
def put(x, t): y = np.zeros(N); i = round(t * SR); x = x[:N - i]; y[i:i + len(x)] = x; return y
def v(parts, gain, p, wet, squeeze=True, lp=None):                                   # parts = [(take, from, to, second)]; the crying is NOT squeezed: its loud and soft stay
    y = filt(sum(put(fade(load(f"takes/{f}.mp3", a, b), .008, .06), t) for f, a, b, t in parts), 85, "high"); y *= db(-20 - Z(y)); y = tame(comp(y, -19), -6) if squeeze else y
    y = filt(y, lp, "low", 1) if lp else y; y = pan(room(y, wet), p); return y * db(V0 + gain - Z(y))
S = {"sister-khalo": v([("sis-khalo-1", .04, 3.25, .30)], -1.5, .25, -18), "papa": v([("papa-cry-" + PT, *PC)], 0, -.1, -18, False), "mummy": v([("mum-cry-" + DG, *MC, MT)], MG, .2, -16, False),
     "sister-door": v({"5": [("sis-empty-5", .0, .62, 18.95), ("sis-empty-5", .74, 1.56, 20.05)], "1": [("sis-empty-1", 0, .78, 18.8), ("sis-empty-1", 1.42, 2.3, 20.0)], "6": [("sis-empty-6", 0, 2.0, 18.95)]}[SD], -4.0, .1, -13, True, None)}
F = 474.3; a = 480.36; r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", "17", "-i", "../music/src/schubert-d959-andantino-pitman.flac", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
from scipy.signal import butter, sosfiltfilt
m = sosfiltfilt(butter(2, 90, "high", fs=SR, output="sos"), np.frombuffer(r, np.float32).reshape(-1, 2).astype(float), axis=0); m[:720] *= np.linspace(0, 1, 720)[:, None]
m *= db(V0 - 7 - I(m[round((481.4 - a) * SR):round((490 - a) * SR)])); mu = np.zeros((N, 2)); i = round((a - F) * SR); mu[i:i + len(m)] = m[:N - i]
S["music"] = mu * db(np.interp(T, [0, 6.0, 8.3, 15.4, 17.0, 20.9, 21.55, 21.65, 30], [-6, -6, 0, 0, 1, 6, -8, -80, -80]))[:, None]      # out before the next note at 21.7
R0 = 6.0; b = filt(filt(load("../hook/src/fs-565536_10869493.mp3", R0, R0 + .1 + L), 140, "high", 4), 6000, "low")[:N]; b = np.pad(b, (0, N - len(b))); S["room"] = pan(b / np.sqrt(np.mean(b ** 2)) * db(V0 - 33), 0)
S["music"] = S["music"] * (NM == "1"); y = limit(sum(S.values())); k = 960; y[-k:] *= np.linspace(1, 0, k)[:, None]; sf.write(out, y, SR, subtype="PCM_24")
print(out, "%.2f s LUFS %.1f peak %.1f" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max())))
d = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print("sec  " + " ".join(f"{t:4d}" for t in range(int(L))))
for n, x in S.items(): print(f"{n[:12]:12s}", " ".join("%4.0f" % d(x[t * SR:(t + 1) * SR]) if d(x[t * SR:(t + 1) * SR]) > -75 else "   ." for t in range(int(L))))
