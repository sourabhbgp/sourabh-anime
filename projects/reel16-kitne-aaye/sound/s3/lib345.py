"""Shared by build_s3.py, build_s4.py, build_s5.py (reel 16). The approved voice chain, room and limiter of scenes 1 and 2 (../s1/mix_s1_r2.py), at scene 2's loudness.
All times are SCENE seconds. V0 = the stereo loudness a line at gain 0 gets; scene 2's approved lines sit at -12.0 (gain 0); these scenes are 0.9 dB lower: more talk, quieter hours."""
import os, sys, json, subprocess, contextlib, io, numpy as np, soundfile as sf, pyloudnorm as pl
HERE = os.path.dirname(os.path.abspath(__file__)); RD = os.path.normpath(f"{HERE}/../..")
M = {"__name__": "helpers"}; _s = open(f"{HERE}/../s1/mix_s1_r2.py").read(); exec(_s[:_s.index("# ---- voices")], M)
SR, db, load, filt, fade, room, comp, tame, pan, limit_src = (M[k] for k in "SR db load filt fade room comp tame pan CEIL".split())
V0 = -12.9; I = lambda x, b=.4: pl.Meter(SR, block_size=b).integrated_loudness(x)
band = lambda x, lo, hi, o=2: filt(filt(x, lo, "high", o), hi, "low", o)
def limit(x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", f"aresample=192000,alimiter=limit={db(-1.9)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(p, "<f8").reshape(-1, 2); return np.vstack([y, np.zeros((max(0, len(x) - len(y)), 2))])[:len(x)]
class Scene:
    def __init__(s, name, length, tail=1.0):
        s.name, s.L, s.N, s.NE = name, length, round((length + tail) * SR), round(length * SR); s.T = np.arange(s.N) / SR; s.lines, s.fx, s.beds, s.mus = {}, {}, {}, None; s.words = {}
    def put(s, x, t): y = np.zeros(s.N); i = round(t * SR); x = x[:s.N - i]; y[i:i + len(x)] = x; return y
    def env(s, p): t, v = zip(*p); return db(np.interp(s.T, t, v))
    def line(s, key, f, parts, gain, p=0., wet=-18, lp=None, words=()):
        """parts = [(file start, file end, scene second)]; words = [(name, start, end)] measured later by check345.py"""
        y = sum(s.put(fade(load(f, a, b), .005, .04), t) for a, b, t in parts); y = filt(y, 85, "high")
        z = lambda q: pl.Meter(SR, block_size=.2).integrated_loudness(q); y *= db(-20 - z(y)); y = tame(comp(y, -19), -6)
        if lp: y = filt(y, lp, "low", 1)
        y = pan(room(y, wet), p); s.lines[key] = y * db(V0 + gain - z(y)); s.words[key] = list(words)
    def hit(s, key, f, a, b, t, lev, lo=200, hi=8000, p=0., wet=-16, i=.004, o=.06, sec=.03):
        """one placed sound: loudest `sec` of it sits `lev` dB from the speech level"""
        x = fade(band(load(f, a, b), lo, hi), i, o); pk = np.sqrt(np.convolve(x ** 2, np.ones(int(sec * SR)) / int(sec * SR), "same").max())
        s.fx[key] = s.fx.get(key, 0) + pan(room(s.put(x / pk * db(V0 + lev), t), wet), p)
    def bed(s, key, x, lev, e, p=0.):
        """a running sound: its own average at V0 + lev, times the drawn curve e [(second, dB)]"""
        x = np.pad(x[:s.N], (0, max(0, s.N - len(x)))); s.beds[key] = pan(x / np.sqrt(np.mean(x[:s.NE] ** 2)) * db(V0 + lev) * s.env(e), p)
    def write(s):
        os.makedirs("stems", exist_ok=True); V, F, B = sum(s.lines.values()), sum(s.fx.values()), sum(s.beds.values()); parts = {"voice": V, "effects": F, "room": B}
        if s.mus is not None: parts["music"] = s.mus
        def out(n, x):
            y = limit(x)[:s.NE]; k = 96; y[-k:] *= np.linspace(1, 0, k)[:, None] if s.name == "s5" else 1; sf.write(n, np.round(np.clip(y, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24")
            print(n, "len %.2f LUFS %.1f peak before limiter %.1f" % (len(y) / SR, I(y), 20 * np.log10(np.abs(x[:s.NE]).max())))
        nm = V + F + B; out(f"{s.name}-r1.wav", nm + (s.mus if s.mus is not None else 0)); out(f"{s.name}-r1-nomusic.wav", nm)
        for n, x in {**parts, **{"line-" + k: v for k, v in s.lines.items()}, **{"fx-" + k: v for k, v in s.fx.items()}, **{"bed-" + k: v for k, v in s.beds.items()}}.items(): sf.write(f"stems/{n}.wav", x[:s.NE].astype("float32"), SR, subtype="FLOAT")
# the night/evening room: ONE recording runs on through scenes 3, 4 and 5 (never heard twice), 5.0 s in at scene 3's -0.30
ROOM = f"{HERE}/src/fs-656629.mp3"; ROOM0 = 5.0
def flat(a, n):                                           # its even level kept, single small bumps held down
    x = filt(filt(load(ROOM, a, a + n / SR + .1), 140, "high", 4), 6000, "low")[:n]; e = np.sqrt(np.convolve(x ** 2, np.ones(SR // 2) / (SR // 2), "same")); return x * np.minimum(1, 1.15 * np.median(e) / np.maximum(e, 1e-9))
def crickets(a, n):                                       # thin, behind a shut window; the owl of this recording (300 to 900 Hz) is cut out
    return band(load(f"{HERE}/src/fs-451946.mp3", a, a + n / SR + .1), 2600, 5200, 4)[:n]
