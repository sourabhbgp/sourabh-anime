"""door-creak.mp3: a soft wooden door creak, synthesized (stick-slip pulses into wood resonances).
Run from media/sfx: python make/door_creak.py"""
import sys, subprocess
sys.path.insert(0, "make")
from lib import *
D = 1.10
n = int(SR * D)
tt = np.arange(n) / SR
rate = 48 + 62 * np.sin(np.pi * np.clip(tt / D, 0, 1)) ** 1.5      # pulse rate glides 48 -> 110 -> 48 Hz
ph = np.cumsum(rate / SR)
imp = np.zeros(n, np.float32)
idx = np.nonzero(np.diff(np.floor(ph)) > 0)[0]
r = np.random.default_rng(7)
imp[idx] = (0.6 + 0.4 * r.random(len(idx))).astype(np.float32)
k = np.arange(int(SR * 0.03)) / SR
body = sum(a * np.exp(-k / tau) * np.sin(2 * np.pi * f * k) for f, a, tau in [(430, 1.0, 0.008), (910, 0.7, 0.005), (1550, 0.45, 0.003), (2300, 0.2, 0.002)])
x = np.convolve(imp, body)[:n].astype(np.float32)
x *= (np.minimum(1, tt / 0.08) * np.minimum(1, (D - tt) / 0.25)).astype(np.float32)
x = ff(x, "highpass=f=180,lowpass=f=3200,aecho=0.6:0.4:35:0.25")
x = (x / np.abs(x).max() * 10 ** (-8 / 20)).astype(np.float32)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "192k", "door-creak.mp3"], input=x.tobytes(), check=True)
print("door-creak.mp3", round(len(x) / SR, 2))
