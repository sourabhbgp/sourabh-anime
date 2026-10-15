# Synthesized steel dome-lid clang for part 2 (hook S1 v13 and S6). One source, two renders.
# Run: /private/tmp/claude-501/venv/bin/python make_clang.py   (numpy + scipy). Deterministic seed.
import numpy as np, wave, shutil, subprocess
from pathlib import Path
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
HERE = Path(__file__).resolve().parent
P2 = HERE.parents[2]
rng = np.random.default_rng(20261007)

def lp(x, fc, o=4): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def save(name, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype('<i2')
    with wave.open(str(HERE / name), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

N = int(2.4 * SR); t = np.arange(N) / SR
# steel bowl-ish inharmonic modes (Hz, relative amp, T60 s)
MODES = [(870, 1.0, 0.9), (1960, 0.9, 0.7), (3140, 0.8, 0.55), (4650, 0.6, 0.4), (6420, 0.5, 0.3),
         (8300, 0.35, 0.22), (10800, 0.2, 0.15), (13500, 0.1, 0.1)]
def ping(t0, amp, detune=1.0, decay=1.0, bright=1.0):
    y = np.zeros(N); i0 = int(t0 * SR)
    tt = t[:N - i0]
    for f, a, t60 in MODES:
        f2 = f * detune * (1 + 0.004 * rng.standard_normal())
        env = np.exp(-6.9 * tt / (t60 * decay))
        y[i0:] += a * (bright if f > 3000 else 1.0) * env * np.sin(2 * np.pi * f2 * tt + rng.uniform(0, 6.28))
    # short contact click
    k = int(0.004 * SR); c = rng.standard_normal(k) * np.exp(-np.arange(k) / (0.0008 * SR))
    y[i0:i0 + k] += amp * 0 + c * 0.8 * bright
    return y * amp

x = ping(0.0, 1.0)                       # main strike
x += hp(rng.standard_normal(N) * np.exp(-t / 0.012), 2500) * 0.35   # sharp metallic crack
# bounce: lid hops once and lands (a second, softer, lower-pitched clang)
x += ping(0.115, 0.45, detune=0.97, decay=0.6)
x += ping(0.205, 0.22, detune=0.95, decay=0.5)
# spin / wobble on its rim: pings that come ever faster, quieter, rate accelerating as it settles
tk, gap, a = 0.30, 0.150, 0.34
while gap > 0.0045 and tk < 1.55:
    x += ping(tk, a, detune=1.0 + 0.02 * rng.standard_normal(), decay=0.25, bright=0.4)
    tk += gap; gap *= 0.90; a *= 0.93
# ringing body tail (the metal keeps singing under the wobble), slow beat from two close modes
tail = (np.sin(2 * np.pi * 872 * t) + np.sin(2 * np.pi * 879 * t)) * np.exp(-t / 0.42) * 0.12
x += tail * (t > 0.05)
# whole-sound wobble tremolo that speeds up (spin)
ph = 2 * np.pi * np.cumsum(6 + 38 * np.clip((t - 0.3) / 1.2, 0, 1) ** 2) / SR
trem = 1 - 0.28 * (0.5 + 0.5 * np.sin(ph)) * np.clip((t - 0.25) / 0.3, 0, 1)
x *= trem
# settle: final flat "tsssk" rattle then stop (done by the chattering pings), fade the last 60 ms
LEN = 1.7; n = int(LEN * SR); x = x[:n]
x *= np.minimum(1, (LEN - t[:n]) / 0.12) ** 1.5
# tile-room: very short bright reflection (hard tiles, small hall)
ir = np.zeros(int(0.18 * SR)); ir[0] = 1
for d, g in ((0.011, 0.35), (0.019, 0.25), (0.031, 0.18), (0.047, 0.1)): ir[int(d * SR)] += g
ir += hp(rng.standard_normal(len(ir)), 1500) * np.exp(-np.arange(len(ir)) / (0.05 * SR)) * 0.04
x = fftconvolve(x, ir)[:n]
near = hp(x, 90, 2)

def norm_peak(y, db): return y / np.max(np.abs(y)) * 10 ** (db / 20)
near = norm_peak(near, -2.0)
near = np.concatenate([near, np.zeros(int(0.05 * SR))])
save('clang-near.wav', near)

# through a shut door, from the bedroom: door cuts highs, keeps low thud/ring, a hall reflection, -6 dB
d = lp(near, 5000, 2)
d = lp(d, 3200, 2) * 0.8 + 0.2 * d                       # gentle slope, keeps some bite
d = hp(d, 120, 2)
hall = np.zeros(int(0.45 * SR)); hall[0] = 1
for dd, g in ((0.060, 0.30), (0.093, 0.22), (0.142, 0.15), (0.21, 0.09)): hall[int(dd * SR)] += g
hall += lp(rng.standard_normal(len(hall)), 2500) * np.exp(-np.arange(len(hall)) / (0.11 * SR)) * 0.05
dd_ = fftconvolve(d, hall)[:len(d) + int(0.25 * SR)]
dd_ = dd_ / np.max(np.abs(dd_))
# level: peak exactly 6 dB under the near peak
dd_ *= np.max(np.abs(near)) * 10 ** (-6 / 20)
save('clang-through-door.wav', dd_)

# --- helper sounds ---
# spoon tink: reuse S9 spoon-clink, muffled (low-pass 2 kHz), roughly 14 dB under the crash
src = P2 / 'video-p2/s9/sfx/spoon-clink.wav'
with wave.open(str(src)) as w:
    s = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768
tink = lp(s, 2000, 4); tink = norm_peak(tink, -2.0 - 14.0)
tink = np.concatenate([tink, np.zeros(int(0.05 * SR))])
save('spoon-tink-muffled.wav', tink)

# chappal footsteps inside (2, quick) : soft flat slap + heel tick, low-passed; room-door muffled
def step(amp):
    k = int(0.12 * SR); tt = np.arange(k) / SR
    slap = lp(rng.standard_normal(k), 1800, 2) * np.exp(-tt / 0.012)
    thud = np.sin(2 * np.pi * 110 * tt) * np.exp(-tt / 0.03) * 0.8
    return (slap * 0.7 + thud) * amp
fs_ = np.zeros(int(0.5 * SR))
for t0, a_ in ((0.0, 1.0), (0.18, 0.85)):
    s_ = step(a_); i = int(t0 * SR); fs_[i:i + len(s_)] += s_
fs_ = norm_peak(fs_, -22.0)
save('footsteps-chappal-2.wav', fs_)
shutil.copy(P2 / 'video-p2/s3/sfx/latch-soft.wav', HERE / 'latch-soft.wav')
shutil.copy(P2 / 'video-p2/s2/sfx/step-slide.wav', HERE / 'step-slide.wav')
