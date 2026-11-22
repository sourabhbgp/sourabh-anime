"""Median speaking pitch (autocorrelation, voiced frames only) of audio files, optional [start end] window.
Usage: .venv-voice/bin/python pitch.py file[:start:end] ..."""
import sys, subprocess, numpy as np
SR = 16000
def load(p, a=None, b=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(a), "-to", str(b)] if a is not None else []) + ["-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(float)
for arg in sys.argv[1:]:
    p, *w = arg.split(":"); x = load(p, *(map(float, w) if w else ()))
    fr, hop = 640, 320; f0 = []
    thr = 0.1 * np.abs(x).max()
    for i in range(0, len(x) - fr, hop):
        f = x[i:i + fr]
        if np.sqrt(np.mean(f ** 2)) < thr * 0.3: continue
        ac = np.correlate(f, f, "full")[fr - 1:]; ac /= ac[0] + 1e-12
        lo, hi = SR // 450, SR // 65; lag = np.argmax(ac[lo:hi]) + lo
        if ac[lag] > 0.55: f0.append(SR / lag)
    f0 = np.array(f0)
    print(f"{arg.split('/')[-1]:40s} median {np.median(f0):5.0f} Hz  p10 {np.percentile(f0, 10):4.0f}  p90 {np.percentile(f0, 90):4.0f}  n {len(f0)}")
