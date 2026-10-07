# Synthesized one-shots for part 2 S4 (our own sounds, no third-party audio). Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s4/sfx/make_sfx.py
# Deterministic: fixed numpy seed. Peaks as S4's SOUND LIST asks (gain 1.0 in foley.txt unless noted). All at the edge of hearing.
import numpy as np, wave
from pathlib import Path
SR = 48000
OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(20261008)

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


# string-slide: 0.35 s soft brown noise band-passed 800 Hz to 3 kHz, a gentle swell then fall (cotton through a knot); -42
n = int(0.35 * SR); tt = np.arange(n) / SR
ss = fft_band(norm(brown(n)) + 0.3 * rng.standard_normal(n) * 0.02, 800, 3000, 3) * np.sin(np.pi * tt / 0.35) ** 1.5
save("string-slide.wav", peak_to(pad(ss), -42))

# clay-tick: 20 ms dull tick (noise 400 Hz to 2 kHz) plus a 60 ms low body (220 Hz sine, fast decay); -44
c = int(0.02 * SR); tk = band_noise(0.02, 400, 2000) * np.exp(-np.arange(c) / (0.004 * SR))
b = int(0.06 * SR); tb = np.arange(b) / SR; body = np.sin(2 * np.pi * 220 * tb) * np.exp(-tb / 0.012)
ct = np.zeros(b); ct[:c] += norm(tk); ct += 0.5 * norm(body)
save("clay-tick.wav", peak_to(pad(ct), -44))

# cap-pull: 25 ms dry plastic pop (noise 1.5 to 5 kHz, no tone); -42
c = int(0.025 * SR); cp = band_noise(0.025, 1500, 5000) * np.exp(-np.arange(c) / (0.005 * SR)) * np.minimum(1, np.arange(c) / (0.002 * SR))
save("cap-pull.wav", peak_to(pad(cp), -42))

# glue-twist: 0.2 s fine plastic ratchet, eight 2 ms clicks (3 to 8 kHz); -44
n = int(0.2 * SR); gt = np.zeros(n); L = int(0.002 * SR)
for k in range(8):
    i = int((0.012 + k * 0.023 + rng.uniform(-0.003, 0.003)) * SR)
    gt[i:i + L] += (0.6 + 0.4 * rng.random()) * rng.standard_normal(L) * np.exp(-np.arange(L) / (0.0005 * SR))
save("glue-twist.wav", peak_to(pad(fft_band(gt, 3000, 8000, 3)), -44))

# glue-snap: 15 ms dry crack (noise 2 to 7 kHz, very fast decay) plus a 40 ms crumbly tail of sparse impulses; -36
c = int(0.015 * SR); cr = band_noise(0.015, 2000, 7000) * np.exp(-np.arange(c) / (0.0025 * SR))
t2 = int(0.04 * SR); tail = np.zeros(t2); L = int(0.0015 * SR)
for i in range(0, t2 - L, 48):
    if rng.random() < 0.10: tail[i:i + L] += rng.uniform(0.15, 0.4) * rng.standard_normal(L) * np.exp(-np.arange(L) / (0.0004 * SR))
gs = np.concatenate([norm(cr), fft_band(tail, 2000, 7000, 3)])
save("glue-snap.wav", peak_to(pad(gs), -36))

# switch-click: 8 ms tiny mechanical click (3 to 7 kHz) plus a 4 ms second click 30 ms later; -42
c = int(0.008 * SR); k1 = band_noise(0.008, 3000, 7000) * np.exp(-np.arange(c) / (0.0012 * SR))
c2 = int(0.004 * SR); k2 = band_noise(0.004, 3000, 7000) * np.exp(-np.arange(c2) / (0.0008 * SR))
sw = np.zeros(int(0.04 * SR)); sw[:c] += norm(k1); j = int(0.03 * SR); sw[j:j + c2] += 0.55 * norm(k2)
save("switch-click.wav", peak_to(pad(sw), -42))
print("string-slide, clay-tick, cap-pull, glue-twist, glue-snap, switch-click")

# v5 shutter (her little compact camera, S4 shot 7): two 6 ms mechanical clicks 40 ms apart (band 2 to 6 kHz) plus a
# 25 ms soft motor whirr after them (a 900 Hz buzz in noise, band 1 to 4 kHz); peak -36. Appended last so the shared
# rng leaves the earlier sounds unchanged.
c = int(0.006 * SR)
k1 = band_noise(0.006, 2000, 6000) * np.exp(-np.arange(c) / (0.0011 * SR))
k2 = band_noise(0.006, 2000, 6000) * np.exp(-np.arange(c) / (0.0011 * SR))
n = int(0.11 * SR); sh = np.zeros(n); sh[:c] += norm(k1); j = int(0.04 * SR); sh[j:j + c] += 0.8 * norm(k2)
w = int(0.025 * SR); tw = np.arange(w) / SR
whirr = fft_band(rng.standard_normal(w) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 900 * tw))), 1000, 4000, 3) * np.sin(np.pi * tw / 0.025)
j2 = int(0.052 * SR); sh[j2:j2 + w] += 0.22 * norm(whirr)
save("shutter.wav", peak_to(pad(sh), -36))
print("shutter")
