"""Reel 16 scene 1 round 2 mix: s1-r2.wav (25.6 s, film 4.00 to 29.60) and hook-plus-s1-r2.wav, on director/PLAN-S1-R2.md.
Run from sound/s1: <python with numpy scipy soundfile pyloudnorm> mix_s1_r2.py [master trim dB, default 0.5]. All times in the code are FILM time. Stems (1 s longer) in stems-r2/."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR, T0, END, TAIL = 48000, 4.0, 25.6, 26.6          # scene starts at film 4.00, ends at 29.60; stems run 1 s longer
N, NE = int(TAIL * SR), int(END * SR)
V = "../../voice/s1/takes/"; SPEECH, CEIL = -20.0, -1.9; H = "../hook/"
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
    t, g = zip(*p); return db(np.interp(np.arange(N) / SR + T0, t, g))     # film time
def put(x, t):
    y = np.zeros(N); i = int(round((t - T0) * SR)); x = x[:N - i]; y[i:i + len(x)] = x; return y       # t = film time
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

# ---- voices, all times FILM time. File times measured on the takes.
hk = sf.read(H + "stems/C-voice.wav")[0]; HOOKV = pl.Meter(SR, block_size=.2).integrated_loudness(hk[:4 * SR])          # the hook's voice level
b1 = say("beta-1.mp3", [(.06, .625, 5.57), (.64, 1.68, 6.38)]); cutb = env((0, 0), (6.30, 0), (6.31, -90), (40, -90)); far1, near1 = b1 * cutb, b1 * (1 - cutb)
pa = say("papa-4.mp3", [(0, 1.12, 8.31), (1.55, 3.60, 9.34)]); w = env((0, 0), (10.56, 0), (10.64, -90), (40, -90)); pa_on, pa_off = pa * w, pa * (1 - w)
sis = say("chhoti-1.mp3", [(0, .595, 15.22), (.69, 1.80, 15.91)])
bat = say("papa-2.mp3", [(3.46, 5.10, 17.90)], -.5); haan = say("papa-2.mp3", [(5.12, 5.62, 20.35)], -2)
sau = say("r2-papa-2.mp3", [(3.10, 4.45, 22.92)], -1)
last = say("r2-beta-1.mp3", [(.0, 1.10, 25.55), (1.17, 3.30, 26.32)], -1)
breath = filt(put(fade(load(V + "r2-breath-2.mp3", 3.42, 3.90), .06, .15), 14.32), 200, "high"); breath = filt(breath, 3000, "low")
breath *= db(SPEECH - 13) / np.sqrt(np.convolve(breath ** 2, np.ones(4800) / 4800, "same").max())                       # loudest 100 ms, 13 dB under speech
v = (pan(room(filt(far1, 5000, "low", 1) * db(-4), -8), -.45) + pan(room(near1, -19), -.1) + pan(room(pa_on, -19), .25) + pan(room(filt(pa_off, 7000, "low", 1) * db(-1.5), -14), .3)
     + pan(room(sis, -18), -.22) + pan(room(bat, -17), .1) + pan(room(filt(haan, 7000, "low", 1), -14), .1) + pan(room(sau, -13), -.15) + pan(room(last, -19), .08))
br = pan(room(breath, -20), -.05)

# ---- the family laugh: full at 11.40, far from 12.2, gone by 13.20. He does not laugh.
def laugh(f, segs, lev):
    x = load(V + f); y = sum(put(fade(x[int(a * SR):int(b * SR)], .01, .06), t) for a, b, t in segs); y = filt(y, 120, "high")
    return tame(y * db(SPEECH + lev - lufs(y)), SPEECH + lev + 13)
lp, lm, lc = laugh("laugh-papa-2.mp3", [(2.22, 3.70, 11.40)], -3.5), laugh("tw-laugh-mummy.mp3", [(.10, 1.97, 11.52)], -4.5), laugh("laugh-chhoti-1.mp3", [(1.98, 2.70, 11.64), (2.86, 3.64, 12.24)], -6)
near = lambda x, p: pan(room(x, -15), p); far = lambda x, p: pan(room(filt(x, 1500, "low", 2) * db(-7), -5), p)
k = np.interp(np.arange(N) / SR + T0, [0, 11.85, 12.35, 40], [0, 0, 1, 1])[:, None]
fam = sum(near(x, p) * np.sqrt(1 - k) + far(x, p) * np.sqrt(k) for x, p in ((lp, .4), (lm, .22), (lc, -.3))) * env((0, 0), (12.3, 0), (12.9, -9), (13.2, -40), (13.3, -90), (40, -90))[:, None]

# ---- foley (real recordings), each levelled by its own loudest 30 ms, relative to speech
def hit(f, a, b, t, lev, lo=150, hi=12000, p=0, wet=-16, i=.001, o=.05, soft=None):
    x = fade(load(f"src/{f}", a, b), i, o); x = filt(filt(x, lo, "high"), hi, "low", 1)
    if soft is not None:                                  # round the first contact so a palm does not click
        q = np.sqrt(np.convolve(x ** 2, np.ones(1440) / 1440, "same")).max(); x = filt(tame(x, 20 * np.log10(q) + soft), hi, "low", 2)
    n = int(.03 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, "same")).max(); return pan(room(put(x * db(SPEECH + lev) / e, t), wet), p)
sfx = {"spoon": hit("fs-181716.mp3", .55, 1.06, 4.60, -15, 400, 6000, .3, -12, o=.15) + hit("fs-181716.mp3", 1.69, 2.20, 5.10, -16, 400, 6000, .3, -12, o=.2) + hit("fs-181716.mp3", 2.41, 2.95, 7.80, -13, 400, 6000, .35, -12, o=.2),
       "paper": hit("fs-272496.mp3", .935, 1.12, 6.10, -2, 180, p=-.05),
       "ball": hit("fs-514989.mp3", .0, .18, 16.30, -12, 200, 5000, -.35),
       "batoff": hit("fs-879841.mp3", 18.32, 18.74, 18.48, -18, 250, 7000, .05, i=.06, o=.12),
       "slide": hit("fs-368654.mp3", 33.94, 34.12, 22.25, -19, 250, 5000, -.15, -10, i=.02, o=.06, soft=6) + hit("fs-368654.mp3", 34.26, 34.76, 22.36, -15, 250, 5000, -.2, -10, i=.06, o=.15),
       "pat": hit("fs-802602.mp3", 17.80, 18.05, 28.47, -16, 250, 3000, -.25, -7, i=.02, o=.12, soft=7)}

# ---- piano: five single notes, the softest layer of a real upright, made felt-soft. No onset between 26.90 and 28.20.
def note(n, t, lev, semi=0):
    x = load(f"src/vcsl-knight-{n}.wav", 0, 8.0)
    if semi: x = np.interp(np.arange(0, len(x) - 1, 2 ** (semi / 12)), np.arange(len(x)), x)
    x = filt(filt(x, 220, "high"), 1800, "low", 1); a = int(.012 * SR); x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    s = np.arange(len(x)) / SR; x *= db(np.interp(s, [0, .1, .6, 1.2, 8], [0, 0, 8, 12, 12])) * np.interp(s, [0, 3.0, 4.5], [1, 1, 0])       # lift the ring, fade before its noise
    return put(x * db(lev) / np.sqrt(np.mean(x[:int(.4 * SR)] ** 2)), t)
NOTES = [("A3", 21.70, 0, 0), ("Cs4", 23.35, 3, -1), ("G3", 25.00, 0, 0), ("F3", 26.50, -4, 0), ("A3", 28.70, 0, 0)]          # sounds A4, C5, G4, F4, A4 (the library names them an octave lower)
piano = sum(note(n, t, SPEECH - 19.5 + g, s) for n, t, g, s in NOTES); piano = pan(room(piano, -9), .1)

# ---- room: the hook's own room file runs on from where the hook leaves it (file 24.0 s); the street comes in from 4.30
GH = db(json.load(open(H + "hook-mix.json"))["C"]["gain_db"])
r0 = load(H + "src/fs-565536_10869493.mp3", 20.0, 25.0); fr = lambda x: filt(filt(x, 140, "high", 4), 6000, "low")
# file is 32.7 s long: 24.0 to 32.5, then 0.5 to 12.0, then the first stretch played backwards (12 to 22 left out: a faint neighbour's voice). 1 s equal-power joins
rf = load(H + "src/fs-565536_10869493.mp3"); rf = fr(rf); kb = db(SPEECH - 31) / np.sqrt(np.mean(fr(r0)[:5 * SR] ** 2)) * GH
cutp = lambda a, b: rf[int(a * SR):int(b * SR)].copy()
def chain(parts, xf=1.0):
    y = parts[0]; n = int(xf * SR); q = np.linspace(0, np.pi / 2, n)
    for z in parts[1:]: y[-n:] = y[-n:] * np.cos(q) + z[:n] * np.sin(q); y = np.concatenate([y, z[n:]])
    return y
hall = chain([cutp(24.0, 32.5), cutp(.5, 12.0), cutp(23.0, 32.4)[::-1].copy()])[:N]; assert len(hall) == N
slow = np.sqrt(np.convolve(np.pad(hall ** 2, 2 * SR, "reflect"), np.ones(4 * SR) / (4 * SR), "same")[2 * SR:-2 * SR]); hall *= slow[0] / slow      # one even level, no swell
hall *= kb * env((0, 0), (4.3, 0), (6.5, 2), (40, 2))       # ABSOLUTE level, as the hook plays it
st_ = load("src/fs-686846.mp3", 315, 316 + TAIL)[:N]; st_ = filt(filt(st_, 180, "high", 4), 1400, "low"); st_ *= db(SPEECH - 30) / np.sqrt(np.mean(st_ ** 2))
st_ *= env((0, -60), (4.3, -60), (4.5, -18), (5.6, 0), (11.9, 0), (12.6, -4), (14.2, -4), (15.2, 0), (20.8, 0), (21.5, -3), (40, -3))

# ---- the hook's third buzz, cut dead at 4.00 in the hook, rings out here (same recording, same place, same level), gone by 4.15
raw = load(H + "src/fs-384485_208707.mp3")
p = filt(raw[int(1.985 * SR):int(2.80 * SR)], 120, "high"); p = p + sosfiltfilt(butter(2, [900, 4500], "band", fs=SR, output="sos"), p); c = int(.55 * SR)
raw3 = p / np.sqrt(np.mean(p[:c] ** 2)) * db(SPEECH - 3); n0 = c - int(.05 * SR); e = np.ones(len(raw3)); q = np.linspace(0, np.pi / 2, int(.15 * SR)); e[c:c + len(q)] = np.cos(q) ** 2; e[c + len(q):] = 0
full = room(np.pad(raw3 * e, (0, SR)), -20)[c:][:SR]; bz = put(full, 4.0); bz = pan(bz, .1) * GH; bz[:48] *= np.linspace(0, 1, 48)[:, None]

def limit(x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", f"aresample=192000,alimiter=limit={db(CEIL)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(p, "<f8").reshape(-1, 2); return np.vstack([y, np.zeros((max(0, len(x) - len(y)), 2))])[:len(x)]
rel = {"voice": v, "breath": br, "laugh": fam, "piano": piano, "street": pan(st_, -.2), **sfx}; ab = {"hall": pan(hall, 0), "buzz-tail": bz}
I = pl.Meter(SR).integrated_loudness
g = HOOKV - lufs(v[:NE]); print("hook voice", round(HOOKV, 2), "gain for voices at the hook's level", round(g, 2))
g += float(sys.argv[1]) if len(sys.argv) > 1 else 0.5      # 0.5 dB up: the scene lands on -14 LUFS
st = {n: s * db(g) for n, s in rel.items()} | ab; mix = sum(st.values()); out = limit(mix); cut = out[:NE].copy()
print("pre-limiter peak", round(20 * np.log10(np.abs(mix).max()), 2), "scene LUFS", round(I(cut), 2))
hook = sf.read(H + "hook-C.wav")[0][:4 * SR]; whole = np.vstack([hook, cut]); print("whole LUFS", round(I(whole), 2), "len", len(whole) / SR)
assert len(cut) == NE
sf.write("s1-r2.wav", cut, SR, subtype="PCM_24"); sf.write("hook-plus-s1-r2.wav", whole, SR, subtype="PCM_24")
os.makedirs("stems-r2", exist_ok=True)
for n, s in st.items(): sf.write(f"stems-r2/{n}.wav", s, SR, subtype="PCM_24")
