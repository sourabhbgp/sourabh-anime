"""Laugh check: energy-envelope peaks (bursts) in a span, their rate, level vs the take's speech, and voiced share. Usage: bursts.py file@a:b ..."""
import sys, io, subprocess, numpy as np, soundfile as sf
from scipy import signal
for arg in sys.argv[1:]:
    p, sp = arg.split("@")
    x, sr = sf.read(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "wav", "-"], capture_output=True).stdout))
    env = np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, "same")); edb = 20 * np.log10(env + 1e-9); ref = np.percentile(edb, 95)
    out = []
    for s in sp.split(","):
        a, b = map(float, s.split(":")); e = edb[int(a * sr):int(b * sr)][::80]  # 200 Hz
        pk, _ = signal.find_peaks(e, height=ref - 22, distance=20, prominence=6)
        t = [round(a + i / 200, 2) for i in pk]
        out.append(f"[{a:.2f}-{b:.2f}] bursts {len(pk)} at {t} max {e.max() - ref:+.0f} dB vs speech p95")
    print(p, " ".join(out))
