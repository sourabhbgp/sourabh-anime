"""Reel 16 scene 1 mix: s1-r1.wav (16.0 s), on director/PLAN-S1.md. Run from sound/s1: <python with numpy scipy soundfile pyloudnorm> mix_s1.py [out] [beta take for line 1] [beta take for line 5]
Stems (16.4 s, so the end can ring) in stems/. Local 0.0 = 5.0 s in the film."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR, END, TAIL = 48000, 16.0, 16.4
N, NE = int(TAIL * SR), int(END * SR)
V = "../../voice/s1/takes/"; SPEECH, TARGET, CEIL = -20.0, -14.0, -1.9
OUT = sys.argv[1] if len(sys.argv) > 1 else "s1-r1"; B1 = sys.argv[2] if len(sys.argv) > 2 else "1"; B5 = sys.argv[3] if len(sys.argv) > 3 else "1"
db = lambda g: 10 ** (g / 20)
def load(p, a=0.0, b=None, af=None):
    c = ["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR)] + (["-af", af] if af else []) + ["-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).astype(float)
    return x[int(a * SR):int(b * SR) if b else None]
def filt(x, f, k, o=2): return sosfilt(butter(o, f, k, fs=SR, output="sos"), x)
def fade(x, i=.005, o=.03):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
lufs = lambda x: pl.Meter(SR, block_size=.2).integrated_loudness(x)
rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def env(*p):
    t, g = zip(*p); return db(np.interp(np.arange(N) / SR, t, g))
def put(x, t):
    y = np.zeros(N); i = int(round(t * SR)); x = x[:N - i]; y[i:i + len(x)] = x; return y
def pan(x, p):
    a = (p + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1) * np.sqrt(2)
def ir(rt=.45, n=.8, seed=3):                              # the hook's room, same hall
    t = np.arange(int(n * SR)) / SR; r = np.random.default_rng(seed).normal(0, 1, len(t)) * np.exp(-6.91 * t / rt)
    r = filt(r, 5000, "low"); r[:int(.006 * SR)] = 0; return r / np.sqrt(np.sum(r ** 2))
IR = ir(); room = lambda x, wet: x + fftconvolve(x, IR)[:len(x)] * db(wet)
def comp(x, thr, ratio=2.0):
    e = np.sqrt(np.maximum(sosfiltfilt(butter(1, 12, "low", fs=SR, output="sos"), x ** 2), 1e-12))
    return x * db(-np.maximum(20 * np.log10(e) - thr, 0) * (1 - 1 / ratio))
def tame(x, top):
    a = np.abs(x); k = db(top); return np.sign(x) * np.where(a > .7 * k, k * (.7 + .3 * np.tanh((a / k - .7) / .3)), a)
def say(take, parts, gain=0.0, af=None):                   # parts: (file start, file end, scene time); one gain for the line
    f = load(V + take, af=af); y = sum(put(fade(f[int(a * SR):int(b * SR)]), t) for a, b, t in parts)
    y = filt(y, 85, "high"); y *= db(SPEECH - lufs(y)); y = tame(comp(y, SPEECH + 1), SPEECH + 14); return y * db(SPEECH - lufs(y) + gain)

# ---- voices: (stem, line audio). File times measured on the takes.
L1 = {"1": (.06, 1.68, .07), "2": (.05, 1.74, .06), "3": (.14, 2.0, .07)}[B1]
L5 = {"1": [(2.08, 4.12, 13.11)], "2": [(2.12, 4.38, 13.11)], "3": [(2.72, 3.25, 13.12), (3.64, 4.76, 13.92)]}[B5]
boy1 = say(f"beta-{B1}.mp3", [L1]); boy5 = say(f"beta-{B5}.mp3", L5, -1.0)
pa = say("papa-4.mp3", [(0, 1.12, 1.72), (1.55, 3.60, 2.75)])                              # "kahan" falls at about 4.05
w = env((0, 0), (4.0, 0), (4.1, -90), (20, -90)); pa_on, pa_off = pa * w, pa * (1 - w)    # S1-02 in front; "kahan gaye?" behind the boy
pb = say("papa-2.mp3", [(3.46, 5.10, 8.11), (5.12, 5.62, 10.02), (5.84, 7.22, 11.0)], -.5) * env((0, 0), (9.9, 0), (10.0, 3), (10.6, 3), (10.7, 0), (20, 0))
sis = say("chhoti-1.mp3", [(0, .595, 6.42), (.69, 1.80, 7.03)], 0, "atempo=1.12")
v = (pan(room(boy1, -19), -.1) + pan(room(pa_on, -19), .25) + pan(room(filt(pa_off, 6000, "low", 1) * db(-3), -13), .3)
     + pan(room(sis, -18), -.22) + pan(room(pb * env((0, 0), (9.9, 0), (10.0, -1.5), (20, -1.5)), -16), .05) + pan(room(boy5, -18), .08))

# ---- the family laugh: cast voices only, words cut off. From 5.20 it goes far (he hears it from further off).
def laugh(f, segs, lev):
    x = load(V + f); y = sum(put(fade(x[int(a * SR):int(b * SR)], .01, .06), t) for a, b, t in segs); y = filt(y, 120, "high")
    return tame(y * db(SPEECH + lev - lufs(y)), SPEECH + lev + 13)
lp, lm, lc = laugh("laugh-papa-2.mp3", [(2.22, 3.70, 4.80)], -3.5), laugh("tw-laugh-mummy.mp3", [(.10, 1.97, 4.94)], -4.5) * env((0, 0), (6.32, 0), (6.46, -10), (20, -10)), laugh("laugh-chhoti-1.mp3", [(1.98, 2.70, 5.06), (2.86, 3.64, 5.66)], -6)
near = lambda x, p: pan(room(x, -15), p); far = lambda x, p: pan(room(filt(x, 1500, "low", 2) * db(-7), -5), p)
k = np.interp(np.arange(N) / SR, [0, 5.05, 5.35, 6.35, 6.6, 20], [0, 0, 1, 1, 0, 0])[:, None]
fam = sum(near(x, p) * np.sqrt(1 - k) + far(x, p) * np.sqrt(k) for x, p in ((lp, .4), (lm, .22), (lc, -.3)))
own = laugh("tw-laugh-beta.mp3", [(.17, .62, 5.95)], -2); fam_boy = pan(room(own, -22), -.05)
m2, c2 = laugh("laugh-mummy-2.mp3", [(4.06, 5.60, 15.02)], 0), laugh("laugh-chhoti-1.mp3", [(4.04, 4.82, 13.02), (1.98, 2.70, 15.35)], 0)
back = sum(pan(room(filt(x, 1800, "low", 2) * db(g), -2), p) for x, g, p in ((m2, -22, .3), (c2, -24, .15))) * env((0, 0), (15.40, 0), (15.48, -8), (15.92, -8), (16.05, 0), (20, 0))[:, None]      # behind him, no words

# ---- foley (real recordings), each levelled by its own loudest 30 ms, relative to speech
def hit(f, a, b, t, lev, lo=150, hi=12000, p=0, wet=-16, i=.001, o=.05, pre=0.0):
    x = fade(load(f"src/{f}", a, b), i, o); x = filt(filt(x, lo, "high"), hi, "low", 1)
    n = int(.03 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, "same")).max(); return pan(room(put(x * db(SPEECH + lev) / e, t - pre), wet), p)
sfx = {"paper": hit("fs-272496.mp3", .935, 1.12, 0.0, 0, 180, p=.1),
       "spoon": hit("fs-460242.mp3", 1.0, 1.5, 2.70, -8, 400, 7000, .35, -10),
       "ball": hit("fs-514989.mp3", .0, .18, 6.98, -10, 200, 5000, -.3),
       "cup": hit("fs-404922.mp3", .325, .62, 7.99, -9, 260, 6000, .3, -12, o=.2) + hit("fs-460242.mp3", 3.0, 3.3, 7.995, -15, 400, 7000, .3, -12),
       "batoff": hit("fs-879841.mp3", 18.32, 18.74, 8.48, -19, 250, 7000, .05, i=.06, o=.12),
       "slide": hit("fs-368654.mp3", 33.94, 34.12, 10.40, -12, 200, 6000, -.1, -12, o=.06) + hit("fs-368654.mp3", 34.26, 34.76, 10.52, -12, 200, 6000, -.15, -12, i=.06, o=.12),
       "pats": hit("fs-137084.mp3", .01, .25, 15.50, -3, 220, 6000, -.15, -14) + hit("fs-137084.mp3", .275, .50, 15.75, -4.5, 220, 6000, -.15, -14)}

# ---- room: the hook's flat, an earlier stretch of the same file, and a far evening street, both unlooped
def bed(f, a, lo, hi, lev):
    r = filt(filt(load(f, a, a + TAIL), lo, "high", 4), hi, "low"); r = r[:N]; assert len(r) >= N - 2, f; r = np.pad(r, (0, N - len(r))); return r * db(SPEECH + lev - rms(r))
dip = env((0, 0), (5.05, 0), (5.4, -5), (6.3, -5), (6.6, 0), (20, 0))
bd = pan(bed("../hook/src/fs-565536_10869493.mp3", 2, 140, 6000, -27) * dip, 0) + pan(bed("src/fs-686846.mp3", 60, 160, 1400, -30) * dip, -.2)
bd[:96] *= np.linspace(0, 1, 96)[:, None]

def limit(x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", f"aresample=192000,alimiter=limit={db(CEIL)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(p, "<f8").reshape(-1, 2); return np.vstack([y, np.zeros((max(0, len(x) - len(y)), 2))])[:len(x)]
st = {"voice": v, "laugh": fam, "laugh-boy": fam_boy, "behind": back, "room": bd, **sfx}; mix = sum(st.values())
g = TARGET - pl.Meter(SR).integrated_loudness(mix[:NE])
for _ in range(4):
    out = limit(mix * db(g)); g += TARGET - pl.Meter(SR).integrated_loudness(out[:NE])
out = limit(mix * db(g)); cut = out[:NE].copy(); cut[-240:] *= np.linspace(1, 0, 240)[:, None]
sf.write(f"{OUT}.wav", cut, SR, subtype="PCM_24")
if OUT == "s1-r1":
    os.makedirs("stems", exist_ok=True)
    for n, s in st.items(): sf.write(f"stems/{n}.wav", s * db(g), SR, subtype="PCM_24")
print(OUT, "gain", round(g, 2), "pre-limiter peak", round(20 * np.log10(np.abs(mix * db(g)).max()), 2))
