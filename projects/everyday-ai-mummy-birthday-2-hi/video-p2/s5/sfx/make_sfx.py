# Synthesized one-shots for part 2 S5 (our own sounds, no third-party audio). Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s5/sfx/make_sfx.py
# Deterministic: fixed numpy seed. Peaks as S5 needs (gain 1.0 in foley.txt unless noted). All at the edge of hearing.
import numpy as np, wave
from pathlib import Path
SR = 48000
OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(20261009)

def env(n, att, rel):
    e = np.ones(n); a = max(1, int(att * SR)); r = max(1, int(rel * SR))
    e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    e[n - r:] = np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return e

def fft_band(x, lo, hi, order=4):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** (2 * order))
    return np.fft.irfft(X * g, len(x))

def brown(n):
    b = np.cumsum(rng.standard_normal(n)); return b - np.linspace(b[0], b[-1], n)

def pink(n):
    W = np.fft.rfft(rng.standard_normal(n)); fr = np.fft.rfftfreq(n, 1 / SR)
    return np.fft.irfft(W / np.sqrt(np.maximum(fr, 20)), n)

def band_noise(d, lo, hi, order=3):
    n = int(d * SR); return fft_band(rng.standard_normal(n + 9600), lo, hi, order)[4800:4800 + n]

def norm(x): return x / np.max(np.abs(x))
def peak_to(x, dbfs): return norm(x) * 10 ** (dbfs / 20)
def pad(x, pre=0.005, post=0.05): return np.concatenate([np.zeros(int(pre * SR)), x, np.zeros(int(post * SR))])

def save(name, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype("<i2")
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

# scissors: one snip = a short bright shear (band noise 2.5 to 9 kHz, 35 ms, fast decay) + a small metal tick when the
# blades meet (a damped 3.1 kHz ring, 25 ms). Two snips 0.28 s apart (cutting a clean piece of card).
def snip():
    n = int(0.035 * SR); sh = band_noise(0.035, 2500, 9000) * np.exp(-np.linspace(0, 6, n)) * env(n, 0.002, 0.01)
    m = int(0.025 * SR); tt = np.arange(m) / SR; tick = np.sin(2 * np.pi * 3100 * tt) * np.exp(-tt * 260)
    return np.concatenate([norm(sh), 0.6 * norm(tick)])
s = snip(); gap = np.zeros(int(0.28 * SR) - len(s))
save("scissors.wav", pad(peak_to(np.concatenate([s, gap, 0.85 * snip()]), -34)))
# satin ribbon pulled tight: a 0.35 s soft swell of band noise (700 Hz to 4 kHz), then a tiny tighten (a 40 ms bump)
n = int(0.35 * SR); e = np.sin(np.linspace(0, np.pi, n)) ** 1.5
pull = band_noise(0.35, 700, 4000) * e
k = int(0.04 * SR); bump = band_noise(0.04, 500, 2500) * np.hanning(k)
save("ribbon-pull.wav", pad(peak_to(np.concatenate([norm(pull), np.zeros(int(0.05 * SR)), 0.7 * norm(bump)]), -38)))
# the screen tap that opens voice mode: a 6 ms dull glass tick (band noise 1.5 to 5 kHz), no tone
k = int(0.006 * SR); save("screen-tap.wav", pad(peak_to(band_noise(0.006, 1500, 5000) * np.hanning(k), -44)))
print("wrote scissors.wav ribbon-pull.wav screen-tap.wav")

# ---- S5 v2 (2026-10-07): the camera opening, and the felt-tip squeak of the montage
# ui-tick: 8 ms of band noise 3 to 6 kHz under a hanning window, peak -48 dBFS (a phone's tiny camera-on tick)
k = int(0.008 * SR); save("ui-tick.wav", pad(peak_to(band_noise(0.008, 3000, 6000) * np.hanning(k), -48)))
# pen-squeak: 0.18 s of band noise 1.5 to 4 kHz with a slow 6 Hz amplitude wobble (a felt tip dragged on card), -44 dBFS
n = int(0.18 * SR); tt = np.arange(n) / SR
wob = 0.6 + 0.4 * np.sin(2 * np.pi * 6 * tt + 0.7)
save("pen-squeak.wav", pad(peak_to(band_noise(0.18, 1500, 4000) * wob * env(n, 0.02, 0.05), -44)))
print("wrote ui-tick.wav pen-squeak.wav")
