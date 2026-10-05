# Synthesized one-shots for part 2 S3 (our own sounds, no third-party audio). Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s3/sfx/make_sfx.py
# Deterministic: fixed numpy seed. Peaks as the storyboard's SOUND LIST asks (they play at gain 1.0 in foley.txt).
# Every sound is small: he is trying not to make one.
import numpy as np, wave
from pathlib import Path
SR = 48000
OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(20261007)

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

# alm-handle: 40 ms dull steel latch click (band-passed noise 1.5 to 5 kHz, 8 ms decay) plus a 0.15 s low steel
# resonance (two damped sines 620 and 1370 Hz) 14 dB under it; peak -36 dBFS
c = int(0.04 * SR); click = band_noise(0.04, 1500, 5000) * np.exp(-np.arange(c) / (0.008 * SR))
r = int(0.15 * SR); tt = np.arange(r) / SR
ring = (np.sin(2 * np.pi * 620 * tt) * np.exp(-tt / 0.05) + 0.6 * np.sin(2 * np.pi * 1370 * tt) * np.exp(-tt / 0.03))
h = np.zeros(r); h[:c] += norm(click); h += norm(ring) * 10 ** (-14 / 20)
save("alm-handle.wav", peak_to(pad(h), -36))

# alm-squeak-cut: the part 1 door_creak recipe (stick-slip pulses into resonances) re-pitched for steel: pulses gliding
# 180 to 260 Hz through resonances at 1.1, 2.4, 3.6 kHz. Only its first 0.12 s, 10 ms fade out: he catches it. -34 dBFS
D = 0.12; n = int(D * SR); tt = np.arange(n) / SR
rate = 180 + 80 * (tt / D)
ph = np.cumsum(rate / SR); imp = np.zeros(n)
idx = np.nonzero(np.diff(np.floor(ph)) > 0)[0]; imp[idx] = 0.6 + 0.4 * rng.random(len(idx))
k = np.arange(int(0.02 * SR)) / SR
body = sum(a * np.exp(-k / tau) * np.sin(2 * np.pi * f * k) for f, a, tau in [(1100, 1.0, 0.006), (2400, 0.6, 0.004), (3600, 0.35, 0.003)])
sq = np.convolve(imp, body)[:n] * np.minimum(1, tt / 0.03)
sq = fft_band(sq, 300, 6000, 2); sq[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))
save("alm-squeak-cut.wav", peak_to(pad(sq), -34))

# torch-click: 10 ms tiny click, band-passed 3 to 7 kHz; peak -40 dBFS
c = int(0.01 * SR); tc = band_noise(0.01, 3000, 7000) * np.exp(-np.arange(c) / (0.0015 * SR))
save("torch-click.wav", peak_to(pad(tc), -40))

# poly-crinkle: 0.25 s of sparse crackle (random 2 ms impulses, 3 to 9 kHz band, density rising then falling); -40 dBFS
D = 0.25; n = int(D * SR); x = np.zeros(n); tt = np.arange(n) / SR
dens = np.sin(np.pi * tt / D) ** 1.5 * 260                 # impulses per second at the middle
L = int(0.002 * SR)
for i in range(0, n - L, 48):                               # 1 ms steps
    if rng.random() < dens[i] / 1000:
        x[i:i + L] += (0.4 + 0.6 * rng.random()) * rng.standard_normal(L) * np.exp(-np.arange(L) / (0.0006 * SR))
x = fft_band(x, 3000, 9000, 3)
save("poly-crinkle.wav", peak_to(pad(x), -40))

# box-slide: 0.4 s of brown plus pink noise, band-passed 250 Hz to 2 kHz, slow attack, falling level; -38 dBFS
n = int(0.4 * SR); tt = np.arange(n) / SR
bs = fft_band(norm(brown(n)) + 0.5 * norm(pink(n)), 250, 2000, 3) * np.minimum(1, tt / 0.12) * np.exp(-np.maximum(0, tt - 0.12) / 0.15)
bs *= env(n, 0.005, 0.05)
save("box-slide.wav", peak_to(pad(bs), -38))

# latch-soft: 15 ms muffled click low-passed 1.2 kHz; peak -48 dBFS ("clicks without a sound")
c = int(0.015 * SR); lt = fft_band(rng.standard_normal(c + 9600), 0, 1200, 4)[4800:4800 + c] * np.exp(-np.arange(c) / (0.004 * SR))
save("latch-soft.wav", peak_to(pad(lt), -48))
print("alm-handle.wav, alm-squeak-cut.wav, torch-click.wav, poly-crinkle.wav, box-slide.wav, latch-soft.wav")
