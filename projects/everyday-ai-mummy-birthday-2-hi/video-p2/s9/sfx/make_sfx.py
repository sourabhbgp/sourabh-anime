# One-shots for part 2 S9 (STORYBOARD v2 SOUND LIST). Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s9/sfx/make_sfx.py
# Deterministic (fixed seed). Peaks as the sound list asks; foley.txt plays them at gain 1.0.
#  - spoon-clink.wav: the spoon lifted off the steel plate: Kenney CC0 impactPlate_light_001 (fridge-dinner v2's
#    plate-clink.mp3), first 0.15 s, +4 semitones, high-passed 1 kHz, peak -36 dBFS (small and real).
#  - knee.wav: the knee on the tile: a 70 ms 85 Hz sine thump (exponential decay) plus a 20 ms low-passed 500 Hz noise
#    tick, peak -30 dBFS (a little big, comic, but a real knee). Our own.
import subprocess, wave
import numpy as np
from pathlib import Path
SR = 48000
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
rng = np.random.default_rng(20261007)

def fft_band(x, lo, hi, order=4):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** (2 * order))
    return np.fft.irfft(X * g, len(x))

def peak_to(x, dbfs): return x / np.max(np.abs(x)) * 10 ** (dbfs / 20)
def pad(x, pre=0.002, post=0.05): return np.concatenate([np.zeros(int(pre * SR)), x, np.zeros(int(post * SR))])
def save(name, x):
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())

# spoon-clink: pitch up 4 semitones by resampling (shorter too, as a lighter spoon would be)
src = ROOT.parent / "everyday-ai-fridge-dinner-v2-hi/media/sfx/plate-clink.mp3"
k = 2 ** (4 / 12)
r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-t", "0.15", "-af",
                    f"aresample={SR},asetrate={SR * k:.0f},aresample={SR},highpass=f=1000:p=2,afade=t=out:st=0.08:d=0.03",
                    "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
c = np.frombuffer(r.stdout, "<f4").astype(np.float64)
save("spoon-clink.wav", peak_to(pad(c), -36))

# knee: the thump and the tick
m = int(0.20 * SR); t = np.arange(m) / SR
th = np.sin(2 * np.pi * 85 * t) * np.minimum(t / 0.002, 1) * np.exp(-t / 0.070 * 3)
nz = fft_band(rng.standard_normal(m + 4800), 0, 500, 3)[2400:2400 + m] * np.exp(-t / 0.020 * 3)
kn = th + 0.6 * nz / np.max(np.abs(nz))
save("knee.wav", peak_to(pad(kn), -30))
print("spoon-clink, knee")
