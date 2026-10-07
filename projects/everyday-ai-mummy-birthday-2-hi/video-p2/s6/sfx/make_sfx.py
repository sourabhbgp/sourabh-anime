# Synthesized one-shots for part 2 S6 (our own sounds, no third-party audio, no licence). Run from anywhere:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s6/sfx/make_sfx.py
# Deterministic (fixed seed).
#  dome-scrape.wav  0.30 s: the steel dome's rim sliding over the steel plate edge as his elbow bumps it (band noise
#                   2 to 7 kHz with a rough stick-slip flutter, a faint ring), peak -24 dBFS
#  door-fling.wav   S7 v6 O1: s7/sfx/door-swing.wav sped up 1.6x (tempo) + a short soft wooden stopper thud at 0.12 s
import numpy as np, wave, subprocess
from pathlib import Path
SR = 48000; OUT = Path(__file__).resolve().parent; rng = np.random.default_rng(20261007)
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = (1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 8)) * (1 / np.sqrt(1 + (f / hi) ** 8)); return np.fft.irfft(X * g, len(x))
def save(name, x, peak_db):
    x = x / np.max(np.abs(x)) * 10 ** (peak_db / 20)
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
n = int(0.30 * SR); t = np.arange(n) / SR
flutter = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 38 * t + 3 * np.sin(2 * np.pi * 7 * t)))
env = np.minimum(t / 0.015, 1) * np.exp(-t / 0.12)
ring = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((2310, .25), (3790, .15), (5420, .08))) * np.exp(-t / 0.09)
save("dome-scrape.wav", band(rng.standard_normal(n), 2000, 7000) * flutter * env + 0.02 * ring * env, -24)
# door fling: tempo 1.6 on the S7 swing, then a 60 ms low wooden thud at 0.12 s
sw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT.parents[1] / "s7/sfx/door-swing.wav"), "-af", "atempo=1.6", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
s = np.frombuffer(sw, "<f4").astype(float); L = max(len(s), int(0.45 * SR)); y = np.zeros(L); y[:len(s)] += s
k = int(0.12 * SR); m = int(0.08 * SR); tt = np.arange(m) / SR
thud = (np.sin(2 * np.pi * 140 * tt) * 0.7 + band(rng.standard_normal(m), 150, 900) * 0.5) * np.exp(-tt / 0.018)
y[k:k + m] += thud / np.max(np.abs(thud)) * np.max(np.abs(s)) * 2.2
save("door-fling.wav", y, -32)   # louder than the v5 soft swing (-44): it is flung
print("dome-scrape.wav, door-fling.wav")
# clang-near-s6.wav (2026-10-07, review: the S6 clang 4 LU under the hook's): the hook's approved clang-near.wav with its
# first 60 ms (the strike) 3 dB down, back to unity by 100 ms (a static gain curve, no limiter, so the tone and the ring
# keep their shape). In foley.txt it plays 4 dB louder than before (0.19 -> 0.30): the ring and spin +4 dB, the strike +1 dB,
# so the master limiter (ceiling -2.3 dBFS) still does not touch it.
r = wave.open(str(OUT.parents[2] / "media/sfx/clang/clang-near.wav")); c = np.frombuffer(r.readframes(r.getnframes()), "<i2").astype(float) / 32768
tt = np.arange(len(c)) / SR; STRIKE_DB = -6.0   # v3 (review v3: still 2 LU under the hook): strike -6 dB in the file, played +3 dB louder (0.30 -> 0.42)
gdb = np.interp(tt, [0, 0.06, 0.10, 99], [STRIKE_DB, STRIKE_DB, 0, 0]); c = c * 10 ** (gdb / 20)
with wave.open(str(OUT / "clang-near-s6.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(c, -1, 1) * 32767).astype("<i2").tobytes())
print("clang-near-s6.wav")
