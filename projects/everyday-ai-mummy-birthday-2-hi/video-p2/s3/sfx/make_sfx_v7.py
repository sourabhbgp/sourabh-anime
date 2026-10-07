# S3 v7 room-search sounds (synthesized here, our own, no licence): his quick breaths and the mattress corner dropping.
# Peaks are set for mix_silent.sh's S1 foley gain (about +14 dB): final peaks about -31 (breath) and -27 (thump).
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s3/sfx/make_sfx_v7.py
import wave, subprocess, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; SR = 48000; rng = np.random.default_rng(11)
def filt(x, af):
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-f", "f32le", "-"], input=x.astype("<f4").tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").astype(np.float64)
def out(name, x, peak_db):
    x = x * 10 ** (peak_db / 20) / np.abs(x).max()
    with wave.open(str(HERE / name), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x * 32767).astype("<i2").tobytes())
    print(name, f"{len(x) / SR:.2f} s, peak {peak_db} dBFS")
def breath(segs, n):   # segs: (start, length, level, in-breath?) of breathy noise (a voiced-less mouth breath: band 300 to 2.2 kHz)
    y = np.zeros(int(n * SR))
    for t0, d, a, inb in segs:
        k = int(d * SR); tt = np.linspace(0, 1, k)
        env = (np.sin(np.pi * tt ** (0.6 if inb else 0.35)) ** 1.5) * a
        y[int(t0 * SR):int(t0 * SR) + k] += rng.standard_normal(k) * env
    return filt(y, "highpass=f=300:p=2,lowpass=f=2200:p=2,equalizer=f=900:t=q:w=1.2:g=4")
out("breath-hurry.wav", breath([(0.0, 0.16, 0.8, True), (0.20, 0.22, 1.0, False)], 0.5), -45.0)   # quick in, out
out("breath-lost.wav", breath([(0.0, 0.45, 1.0, False)], 0.55), -46.0)                            # one long breath out, lost
t = np.arange(int(0.45 * SR)) / SR                                                               # mattress corner dropped back
th = np.sin(2 * np.pi * (62 + 30 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.07) + 0.35 * filt(rng.standard_normal(len(t)), "lowpass=f=380:p=2") * np.exp(-t / 0.05)
th += 0.15 * filt(rng.standard_normal(len(t)), "bandpass=f=1500:w=1200") * np.exp(-((t - 0.01) / 0.03) ** 2)   # fabric slap
out("mattress-thump.wav", th, -41.0)
