#!/usr/bin/env python3
"""lev.py <wav> <a> <b>: per-frame (1/30 s) RMS dBFS of frames [a,b)"""
import sys, numpy as np, soundfile as sf
w, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
info = sf.info(w); sr = info.samplerate; spf = sr / 30
x, _ = sf.read(w, start=int(a * spf), stop=int(b * spf), always_2d=True)
x = x.mean(1)
out = []
for i in range(b - a):
    s = x[int(i * spf):int((i + 1) * spf)]
    out.append(20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9))
for i in range(0, len(out), 10):
    print(a + i, " ".join(f"{v:6.1f}" for v in out[i:i + 10]))
