"""Gaps inside each phrase of the narrator stem: lowest 20 ms RMS below the phrase peak, and ms below -30 dB. Usage: phrase_gaps.py stem.wav offset 'a-b,a-b,...' (take seconds)"""
import sys, numpy as np, soundfile as sf
x, sr = sf.read(sys.argv[1]); x = x.mean(1) if x.ndim > 1 else x; off = float(sys.argv[2]); h = int(0.02 * sr)
for sp in sys.argv[3].split(","):
    a, b = [float(v) + off for v in sp.split("-")]; y = x[int(a * sr):int(b * sr)]
    e = 20 * np.log10(np.array([np.sqrt((y[i:i + h] ** 2).mean()) for i in range(0, len(y) - h, h)]) + 1e-9); e -= e.max()
    core = e[3:-3]; print(f"{a:6.2f}-{b:6.2f}: lowest {core.min():6.1f} dB, below -30 dB {int((core < -30).sum() * 20)} ms, longest run below -30 {max([0] + [len(r) for r in ''.join('1' if v < -30 else '0' for v in core).split('0')]) * 20} ms")
