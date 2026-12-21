"""Clang shapes A/B: writes check/clang-*.wav. bash ../s6/run.sh clang_ab.py"""
import numpy as np, soundfile as sf, subprocess
from scipy.signal import butter, sosfilt
SR = 48000; db = lambda v: 10 ** (np.asarray(v) / 20)
def load(n): return sosfilt(butter(2, 180, "high", fs=SR, output="sos"), np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"src/fs-{n}.mp3","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float))
def tray(n, rate=1., slow=0., d=1.1):
    x = load(n); x = np.interp(np.arange(0, len(x) - 1, rate), np.arange(len(x)), x)[:round(d * SR)]; t = np.arange(len(x)) / SR; y = x / np.sqrt(np.convolve(x ** 2, np.ones(1440) / 1440, "same").max()) * db(np.clip(t - .06, 0, 1) * slow); y[-4800:] *= np.linspace(1, 0, 4800); return y
H = {"few": ((.17, 820062, 1.03, -4), (.31, 820061, 1.05, -9), (.40, 820062, 1.06, -13)), "none": (), "wobble": ((.16, 820062, 1.03, -5), (.28, 820061, 1.05, -10), (.37, 820062, 1.0, -13), (.44, 820061, 1.06, -16), (.50, 820062, 1.05, -19), (.545, 820061, 1.09, -22), (.58, 820062, 1.07, -25))}
for lay in ("61", "62", "61+62"):
    for h in H:
        for sl in (18, 34):
            y = np.zeros(int(1.8 * SR))
            def put(x, t, l): i = round((t + .02) * SR); n = min(len(x), len(y) - i); y[i:i + n] += x[:n] * db(l)
            for k in lay.split("+"): put(tray(int("8200" + k), 1, sl), 0, 0 if k == lay.split("+")[0] else -3)
            for t, n, r, l in H[h]: put(tray(n, r, 12, .7), t, l)
            for dr in (0, 6): p = abs(y).max(); z = np.tanh(y / p * db(dr)) if dr else y / p; sf.write(f"check/clang-{lay}-{h}-{sl}-{dr}.wav", z / abs(z).max() * .83, SR, subtype="PCM_24")
