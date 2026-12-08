"""Helpers shared by cut_s8.py and make_s8.py (copied from voice/s7/make_s7.py)."""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = "../"
HK, S4 = "../../sound/hook/src/", "../../sound/s4/src/"
VENV_PY = "../../../../.venv-voice/bin/python"
FPS = 30
def load(f, s=0.0, d=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(s)] + (["-t", str(d)] if d else []) + \
          ["-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
def save(f, x):
    import soundfile as sf; sf.write(f, x.astype(np.float32), SR, subtype="PCM_24")
def db(g): return 10 ** (g / 20)
def rms(x): return np.sqrt(np.mean(x ** 2)) + 1e-12
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def fade(x, i=0.01, o=0.04):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2; x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def env20(x):
    h = int(0.01 * SR); n = len(x) // h
    return np.array([20 * np.log10(rms(x[i * h:(i + 1) * h])) for i in range(n)])
def bounds(x, thr=-45):
    e = env20(x); on = np.where(e > thr)[0]; return on[0] * 0.01, (on[-1] + 1) * 0.01
def phrases(x, thr=-40, min_gap=0.15):
    e = env20(x) > thr; runs = []; i = 0; n = len(e)
    while i < n:
        if e[i]:
            j = i
            while j < n and e[j]: j += 1
            if runs and i * 0.01 - runs[-1][1] < min_gap: runs[-1][1] = j * 0.01
            else: runs.append([i * 0.01, j * 0.01])
            i = j
        else: i += 1
    return [[round(a, 2), round(b, 2)] for a, b in runs if b - a > 0.05]
def f0(x):
    h, w = int(0.01 * SR), int(0.04 * SR); out = []
    for i in range(0, len(x) - w, h):
        fr = x[i:i + w] - x[i:i + w].mean()
        if rms(fr) < 0.01: out.append(np.nan); continue
        ac = np.correlate(fr, fr, "full")[w - 1:]; lo, hi = SR // 600, SR // 70
        k = lo + np.argmax(ac[lo:hi]); out.append(SR / k if ac[k] / ac[0] > 0.5 else np.nan)
    return np.array(out)
def measure(m):
    PH = phrases(m); F = f0(m); q4 = len(F) // 4
    return dict(phrases_s=PH, f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
                voiced_share=round(float(np.mean(~np.isnan(F))), 2),
                f0_first_q=int(np.nanmedian(F[:q4])), f0_last_q=int(np.nanmedian(F[-q4:])))

