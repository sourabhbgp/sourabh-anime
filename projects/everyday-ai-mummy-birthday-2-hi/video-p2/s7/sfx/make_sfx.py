# Synthesized one-shots for part 2 S7 (our own sounds, no third-party audio). Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s7/sfx/make_sfx.py
# Deterministic: fixed numpy seed. Peaks as S7's SOUND LIST asks (gain 1.0 in foley.txt). The house is asleep: all at the
# edge of hearing, no creak, no jingle.
import numpy as np, wave
from pathlib import Path
SR = 48000
OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(20261006)

def fft_band(x, lo, hi, order=4):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** (2 * order))
    return np.fft.irfft(X * g, len(x))

def brown(n):
    b = np.cumsum(rng.standard_normal(n)); return b - np.linspace(b[0], b[-1], n)

def norm(x): return x / np.max(np.abs(x))
def peak_to(x, dbfs): return norm(x) * 10 ** (dbfs / 20)
def pad(x, pre=0.005, post=0.05): return np.concatenate([np.zeros(int(pre * SR)), x, np.zeros(int(post * SR))])

def save(name, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype("<i2")
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

# door-swing: 0.5 s of very soft low air as the door swings in (brown noise low-passed 500 Hz, a swell and fall); -44
n = int(0.5 * SR); tt = np.arange(n) / SR
ds = fft_band(norm(brown(n + 9600))[4800:4800 + n], 40, 500, 3) * np.sin(np.pi * tt / 0.5) ** 2
save("door-swing.wav", peak_to(pad(ds), -44))

# bangle: one faint touch, two thin glass-metal ticks 25 ms apart (band-passed 3 to 8 kHz noise plus two soft high
# partials), 80 ms decay each, the second a little softer; -44
def tick(f1, f2):
    m = int(0.08 * SR); t = np.arange(m) / SR; e = np.exp(-t / 0.018)
    nz = fft_band(rng.standard_normal(m + 4800), 3000, 8000, 3)[2400:2400 + m] * np.exp(-t / 0.004)
    return norm(nz) * 0.6 + (0.35 * np.sin(2 * np.pi * f1 * t) + 0.25 * np.sin(2 * np.pi * f2 * t)) * e
m = int(0.08 * SR); j = int(0.025 * SR); bg = np.zeros(j + m)
bg[:m] += tick(4720, 6390); bg[j:j + m] += 0.7 * tick(5180, 7010)
save("bangle.wav", peak_to(pad(bg), -44))
print("door-swing, bangle")

# knock-body (v3, review-2 issue 8): the wooden body under each knuckle tap: a 170 Hz sine (3 ms attack, 150 ms
# exponential decay) with brown noise low-passed 400 Hz under it, then a very short small-room tail (two quiet reflections
# at 18 and 31 ms, -14 dB). Peak -20 dBFS; foley.txt sets it about 10 dB under the tap's peak.
m = int(0.40 * SR); t = np.arange(m) / SR
env = np.minimum(t / 0.003, 1) * np.exp(-t / 0.150 * 3)
body = np.sin(2 * np.pi * 170 * t) * env
nz = fft_band(norm(brown(m + 9600))[4800:4800 + m], 30, 400, 3) * np.minimum(t / 0.003, 1) * np.exp(-t / 0.06)
kb = body + 0.35 * norm(nz)
r = 10 ** (-14 / 20); out = kb.copy()
for d in (0.018, 0.031):
    k = int(d * SR); out[k:] += r * kb[:-k]
save("knock-body.wav", peak_to(pad(out, pre=0.0018), -20))   # its onset on the tap's (knock.mp3 starts 2.4 ms in)
print("knock-body")
