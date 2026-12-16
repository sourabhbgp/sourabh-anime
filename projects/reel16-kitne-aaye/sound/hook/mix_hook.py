"""Reel 16 hook audition mixes: hook-A/B/C.wav (4.0 s + silent tail to 5.0), on director/PLAN-HOOK.md's timing table.
Run from sound/hook:  <python with numpy scipy soundfile pyloudnorm> mix_hook.py
The voice take is cut once, in its own silence after "Papa", to set the plan's wait. Nothing else in the line is touched.
Writes hook-X.wav, stems/X-{voice,buzz,bed,clock}.wav, hook-mix.json."""
import json, os, subprocess
import numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve

SR = 48000; END = 4.0; TAIL = 5.0
N = int(TAIL * SR); NE = int(END * SR)
VD = "../../voice/hook/takes/"
# name, take, file time of: Papa onset, the cut in the silence, "bhaiya" onset; phrase ride in dB on "Papa", "aa gaya"
TAKES = {"A": ("Mini", "mini-2.mp3", 0.085, 0.86, 1.035, 0.0, 2.0),
         "B": ("Gudiya", "gudiya-2.mp3", 0.070, 0.83, 0.940, -1.5, 1.5),
         "C": ("Mithi", "mithi-2.mp3", 0.080, 0.66, 1.045, -1.5, 0.0)}
T_PAPA, T_BHAIYA, T_CUT = 0.20, 1.15, 1.80
SPEECH = -20.0            # working speech level; the master gain comes last
TARGET, CEIL = -14.0, -1.9
db = lambda g: 10 ** (g / 20)


def load(p, ss=0.0, d=None):
    c = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(d)] if d else []) + ["-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).astype(float)
def filt(x, f, kind, o=2): return sosfilt(butter(o, f, kind, fs=SR, output="sos"), x)
def fade(x, i, o):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def lufs(x): return pl.Meter(SR, block_size=0.2).integrated_loudness(x)
def env(pts):
    t, g = zip(*pts); return db(np.interp(np.arange(N) / SR, t, g))
def put(x, t):
    y = np.zeros(N); i = int(round(t * SR)); x = x[:N - i]; y[i:i + len(x)] = x; return y
def pan(x, p):
    a = (p + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1) * np.sqrt(2)
def ir(rt=0.45, n=0.8, seed=3):
    t = np.arange(int(n * SR)) / SR; r = np.random.default_rng(seed).normal(0, 1, len(t)) * np.exp(-6.91 * t / rt)
    r = filt(r, 5000, "low"); r[:int(0.006 * SR)] = 0; return r / np.sqrt(np.sum(r ** 2))
IR = ir()
def room(x, wet): return x + fftconvolve(x, IR)[:len(x)] * db(wet)


def compress(x, thr, ratio=2.0):                       # light, slow: about 3 dB at most
    e = np.sqrt(np.maximum(sosfiltfilt(butter(1, 12, "low", fs=SR, output="sos"), x ** 2), 1e-12))
    return x * db(-np.maximum(20 * np.log10(e) - thr, 0) * (1 - 1 / ratio))


def tame(x, top):                                       # voice stem only: rounds single peaks above `top`
    a = np.abs(x); k = db(top); s = np.where(a > k * 0.7, k * (0.7 + 0.3 * np.tanh((a / k - 0.7) / 0.3)), a); return np.sign(x) * s


def voice(take, on, cut, bh, g_papa, g_end):
    x = filt(load(VD + take), 90, "high")
    a = fade(x[int((on - 0.03) * SR):int(cut * SR)], 0.005, 0.06)
    b = fade(x[int((bh - 0.02) * SR):], 0.008, 0.06)
    y = put(a, T_PAPA - 0.03) + put(b, T_BHAIYA - 0.02)
    y = y * db(SPEECH - lufs(y)) * env([(0, g_papa), (0.9, g_papa), (1.1, 0), (2.2, 0), (2.3, g_end), (5, g_end)])
    y = tame(compress(y, SPEECH + 1), SPEECH + 14)
    return y * db(SPEECH - lufs(y))


# ---- phone on the table: Freesound 384485, CC0, "cell phone vibrate wood table"
SRC = load("src/fs-384485_208707.mp3")
def pulse(start, length, cut=False):
    p = SRC[int(start * SR):int((start + 0.66) * SR)]
    p = filt(p, 120, "high")
    body = sosfiltfilt(butter(2, [900, 4500], "band", fs=SR, output="sos"), p)
    p = p + 1.0 * body                                   # the wooden rattle up, so a phone speaker plays it
    n = int(length * SR)
    return p[:n] if cut else fade(p[:n], 0.0, 0.07)
def buzz():
    lv = lambda x: x / np.sqrt(np.mean(x ** 2)) * db(SPEECH - 3)
    b = put(lv(pulse(0.000, 0.45)), 0.0) + put(lv(pulse(0.985, 0.45)), 1.75) + put(lv(pulse(1.985, 0.55, True)), 3.50)
    # full on frame 0 and in the hold, 8 dB down under words
    return b * env([(0, 0), (0.14, 0), (0.20, -8), (0.8, -8), (3.0, 0), (5, 0)])


def bed():                                              # Freesound 565536, CC0, a closed flat's living room, one unlooped stretch
    r = load("src/fs-565536_10869493.mp3", 20.0, TAIL)[:N]; r = filt(filt(r, 140, "high", 4), 6000, "low")
    return r / np.sqrt(np.mean(r ** 2)) * db(SPEECH - 31)
def clock():                                            # LA2 kitchen clock, Commons, PD: single ticks, off screen
    x = load("src/clock-tick.mp3"); y = np.zeros(N)
    for t, s, g in ((0.95, 0.475, 0), (2.95, 0.475, -0.7)):   # once a second; the ones under words and the buzz are left out
        k = fade(filt(filt(x[int(s * SR):int((s + 0.16) * SR)], 350, "high"), 3500, "low"), 0.002, 0.08)
        y += put(k / np.abs(k).max() * db(SPEECH - 7 + g), t)
    return y


def limit(x):                                           # 4x oversampled, 1 ms / 150 ms
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af",
        f"aresample=192000,alimiter=limit={db(CEIL)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}", "-f", "f64le", "-"],
        input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(p, "<f8").reshape(-1, 2)
    return np.vstack([y, np.zeros((max(0, len(x) - len(y)), 2))])[:len(x)]


if __name__ == "__main__":
    os.makedirs("stems", exist_ok=True); rep = {}
    bz, bd, ck = room(buzz(), -20), bed(), room(clock(), -8)
    for k, (name, take, on, cut, bh, gp, ge) in TAKES.items():
        v = voice(take, on, cut, bh, gp, ge)
        w = env([(0, 0), (T_CUT - 0.005, 0), (T_CUT + 0.005, -90), (5, -90)])     # H1: in frame; H2: just out of frame, left
        v1, v2 = room(v * w, -19), room(filt(v * (1 - w), 8000, "low", 1) * db(-0.5), -15)
        st = {"voice": pan(v1, -0.1) + pan(v2, -0.25), "buzz": pan(bz, 0.1), "bed": pan(bd, 0), "clock": pan(ck, 0.35)}
        mix = sum(st.values()); mix[NE:] = 0
        g = TARGET - pl.Meter(SR).integrated_loudness(mix[:NE])
        for _ in range(4):
            out = limit(mix * db(g)); out[NE - 48:NE] *= np.linspace(1, 0, 48)[:, None]; out[NE:] = 0     # dead stop, 1 ms
            g += TARGET - pl.Meter(SR).integrated_loudness(out[:NE])
        sf.write(f"hook-{k}.wav", out, SR, subtype="PCM_24")
        for n, s in st.items(): s = s * db(g); s[NE:] = 0; sf.write(f"stems/{k}-{n}.wav", s, SR, subtype="PCM_24")
        rep[k] = dict(voice=name, take=take, gain_db=round(g, 2), pre_limiter_peak=round(20 * np.log10(np.abs(mix * db(g)).max()), 2))
    json.dump(rep, open("hook-mix.json", "w"), indent=1); print(json.dumps(rep, indent=1))
