# Bridges the rests of the light cue (Touching Moments Two) where they land on a gap, a join or a long stretch of ducked
# speech: a soft sustained wash of the SAME music (the cue through a long, dark reverb, so it holds the chord that was just
# played) is crossfaded in over each window and out again. The wash level is held near TARGET dB RMS by a slow gain rider
# (capped at CAP dB), so a decaying tail does not fade out inside the window. Outside the windows the cue is untouched.
# usage: light_fill.py in.wav out.wav "a-b,a-b@db,..." [TARGET_DB] [CAP_DB]   (times in seconds of in.wav = reel time;
#   "@db" gives that window its own target, else TARGET_DB)
# Run with the repo venv (numpy, scipy): /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python
import subprocess, sys
import numpy as np
from scipy.signal import fftconvolve

src, dst, wins = sys.argv[1], sys.argv[2], sys.argv[3]
TARGET = float(sys.argv[4]) if len(sys.argv) > 4 else -30.0
CAP = float(sys.argv[5]) if len(sys.argv) > 5 else 14.0
SR, RAMP = 48000, 0.45
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
W = [tuple(map(float, w.split("@")[0].split("-"))) for w in wins.split(",") if w]
WT = [float(w.split("@")[1]) if "@" in w else TARGET for w in wins.split(",") if w]
end = int((max(b for _, b in W) + 1.0) * SR)
# reverb: 7 s of decorrelated noise, RT60 about 6 s, low-passed (a soft piano wash, no hiss), no early reflections
rng = np.random.default_rng(7)
n = int(7.0 * SR); t = np.arange(n) / SR
ir = rng.standard_normal((n, 2)) * np.exp(-t / 0.87)[:, None]
ir[: int(0.03 * SR)] *= np.linspace(0, 1, int(0.03 * SR))[:, None]
for _ in range(2):  # two one-pole low-passes at about 3 kHz
    a = np.exp(-2 * np.pi * 3000 / SR)
    from scipy.signal import lfilter
    ir = lfilter([1 - a], [1, -a], ir, axis=0)
ir /= np.sqrt((ir ** 2).sum(axis=0, keepdims=True))
seg = x[:end]
wash = np.stack([fftconvolve(seg[:, c], ir[:, c])[:end] for c in range(2)], axis=1)
# slow rider: 0.2 s RMS of the wash, gain toward TARGET, capped, smoothed over 0.25 s
def smooth(v, sec):
    k = max(1, int(sec * SR)); c = np.cumsum(np.concatenate([[0], v])); out = (c[k:] - c[:-k]) / k
    return np.concatenate([np.full(k - 1, out[0]), out])
ms = smooth((wash ** 2).mean(axis=1), 0.2)
tt = np.arange(end) / SR
tgt = np.full(end, TARGET)
for (a, b), d in zip(W, WT): tgt[(tt >= a - 1) & (tt <= b + 1)] = d
g_db = np.clip(tgt - 10 * np.log10(ms + 1e-12), -40, CAP)
# look ahead: the gain is the lowest needed within +-0.25 s, so a new note's wash is never boosted (no swell on onsets)
from scipy.ndimage import minimum_filter1d
step = SR // 100
g_db = np.repeat(minimum_filter1d(g_db[::step], size=51, mode="nearest"), step)[:len(g_db)]
g_db = np.concatenate([g_db, np.full(len(ms) - len(g_db), g_db[-1])])
g = 10 ** (smooth(g_db, 0.25) / 20)
# window envelope: qsin ramps of RAMP s at both ends
env = np.zeros(end)
for a, b in W:
    up = np.clip((tt - a) / RAMP, 0, 1); dn = np.clip((b - tt) / RAMP, 0, 1)
    env = np.maximum(env, np.sin(np.minimum(up, dn) * np.pi / 2))
y = x.copy()
y[:end] += wash * (g * env)[:, None]
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_f32le", dst],
               input=y.astype(np.float32).tobytes(), check=True)
print("light fill:", list(zip(W, WT)), f"dB RMS targets, cap {CAP} dB")
