# Synthesized one-shots for part 2 S2 (our own sounds, no third-party audio). Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s2/sfx/make_sfx.py
# Deterministic: fixed numpy seed. Peaks as the storyboard's SOUND LIST asks (they play at gain 1.0 in foley.txt).
import numpy as np, wave
from pathlib import Path
SR = 48000
OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(20261006)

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

def norm(x): return x / np.max(np.abs(x))
def peak_to(x, dbfs): return norm(x) * 10 ** (dbfs / 20)
def pad(x, pre=0.01, post=0.05): return np.concatenate([np.zeros(int(pre * SR)), x, np.zeros(int(post * SR))])

def save(name, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype("<i2")
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

# step-slide: 90 ms brown-noise scuff low-passed 600 Hz plus a 30 ms soft heel tap (low-passed 300 Hz); peak -40 dBFS
# (the second step plays 2 dB softer from foley.txt)
n = int(0.09 * SR); m = int(0.03 * SR)
scuff = fft_band(brown(n + 9600), 0, 600, 4)[4800:4800 + n] * env(n, 0.02, 0.05)
tap = fft_band(brown(m + 9600), 0, 300, 4)[4800:4800 + m] * env(m, 0.002, 0.022)
step = np.zeros(n + m); step[:m] += norm(tap); step[int(0.02 * SR):int(0.02 * SR) + n] += 0.7 * norm(scuff)
save("step-slide.wav", peak_to(pad(step), -40))

# pc-button: 12 ms plastic click (band-passed noise 2 to 6 kHz) plus a 25 ms low thock (180 Hz sine, fast decay); -34 dBFS
c = int(0.012 * SR); k = int(0.025 * SR)
click = fft_band(rng.standard_normal(c + 4800), 2000, 6000, 3)[2400:2400 + c] * np.exp(-np.arange(c) / (0.002 * SR))
tt = np.arange(k) / SR; thock = np.sin(2 * np.pi * 180 * tt) * np.exp(-tt / 0.006)
btn = np.zeros(k + c); btn[:c] += norm(click); btn[int(0.003 * SR):int(0.003 * SR) + k] += 0.8 * norm(thock)
save("pc-button.wav", peak_to(pad(btn, 0.005), -34))

# fan-winddown 2.5 s: pink noise band-passed 400 Hz to 2.5 kHz plus a faint blade tone from 140 Hz, both gliding down
# (pitch to 40 percent, exponential) while the level falls 30 dB; the last 0.6 s a soft tick-tick of the slowing blades.
# A one-shot that ends in quiet, not a bed. Starts at about -36 dBFS.
D = 2.5; N = int(D * SR); tt = np.arange(N) / SR
glide = 0.4 ** (tt / D)                                   # pitch factor 1 -> 0.4
lvl = 10 ** (-30 / 20 * (tt / D) ** 0.8)                  # level falls 30 dB
# noise gliding down: band-pass in short overlapping blocks whose band follows the glide
blk = 2048; hop = 1024; win = np.hanning(blk); air = np.zeros(N + blk); src = pink(N + blk)
for i in range(0, N, hop):
    g = glide[min(i, N - 1)]
    seg = fft_band(src[i:i + blk] * win, 400 * g, 2500 * g, 2); air[i:i + blk] += seg
air = norm(air[:N])
blade = np.sin(2 * np.pi * np.cumsum(140 * glide) / SR) + 0.3 * np.sin(2 * np.pi * np.cumsum(280 * glide) / SR)
fan = (air + 0.18 * blade) * lvl
# slowing blade ticks in the last 0.6 s: intervals growing from 70 to 190 ms
ticks = np.zeros(N); t = D - 0.6; dt = 0.07
while t < D - 0.04:
    i = int(t * SR); L = int(0.006 * SR)
    ticks[i:i + L] += fft_band(rng.standard_normal(L + 2400), 1500, 5000, 2)[1200:1200 + L] * np.exp(-np.arange(L) / (0.0012 * SR))
    t += dt; dt *= 1.35
ticks = norm(ticks) * 10 ** (-24 / 20)                    # soft, around the faded fan level
fan = norm(fan) + ticks
fan *= env(N, 0.03, 0.08)
save("fan-winddown.wav", peak_to(pad(fan, 0.0, 0.02), -36))
print("step-slide.wav, pc-button.wav, fan-winddown.wav")
