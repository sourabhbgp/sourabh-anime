"""Scan a source: per-second RMS (dB) line and transient onsets (peak dB, crest). Usage: events_scan.py file.wav [a b]"""
import sys, numpy as np, soundfile as sf
x, sr = sf.read(sys.argv[1], always_2d=True); x = x.mean(1)
a = float(sys.argv[2]) if len(sys.argv) > 2 else 0; b = float(sys.argv[3]) if len(sys.argv) > 3 else len(x) / sr
x = x[int(a * sr):int(b * sr)]
r = [20 * np.log10(np.sqrt((x[i:i + sr] ** 2).mean()) + 1e-9) for i in range(0, len(x) - sr // 2, sr)]
print("rms/s:", " ".join(f"{v:.0f}" for v in r))
h = int(0.01 * sr); e = np.array([np.abs(x[i:i + h]).max() for i in range(0, len(x) - h, h)]); edb = 20 * np.log10(e + 1e-9)
bg = np.array([np.median(edb[max(0, i - 50):i + 1]) for i in range(len(edb))])
on = [i for i in range(1, len(edb)) if edb[i] - bg[i] > 14 and edb[i - 1] - bg[i] < 8]
print("onsets:", " ".join(f"{a + i * 0.01:.2f}({edb[i]:.0f},+{edb[i] - bg[i]:.0f})" for i in on)[:3000])
