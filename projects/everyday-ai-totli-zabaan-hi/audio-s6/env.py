"""Envelope in dB (20 ms RMS) every 40 ms over a span. Usage: env.py file a b"""
import sys, io, subprocess, numpy as np, soundfile as sf
p, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
x, sr = sf.read(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "wav", "-"], capture_output=True).stdout))
print(" ".join(f"{t:.2f}:{20*np.log10(np.sqrt((x[int(t*sr):int(t*sr)+320]**2).mean())+1e-9):.0f}" for t in np.arange(a, b, 0.04)))
