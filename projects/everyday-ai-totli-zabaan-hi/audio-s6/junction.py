"""Envelope + f0 around the 'nahi'-'Amma' junction. Usage: junction.py file a b  (prints 10 ms frames: t, dB, f0)."""
import sys, numpy as np, librosa
p, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
x, sr = librosa.load(p, sr=16000, mono=True, offset=a, duration=b - a)
h = 80  # 5 ms hop
rms = librosa.feature.rms(y=x, frame_length=160, hop_length=h, center=True)[0]; db = 20 * np.log10(rms + 1e-9); db -= db.max()
f0, vf, vp = librosa.pyin(x, fmin=90, fmax=700, sr=sr, frame_length=1024, hop_length=h)
n = min(len(db), len(f0))
for i in range(0, n, int(sys.argv[4]) if len(sys.argv) > 4 else 2):
    print(f"{a + i * h / sr:.3f} {db[i]:6.1f} {'' if np.isnan(f0[i]) else int(f0[i])}", end=" | " if (i // (int(sys.argv[4]) if len(sys.argv) > 4 else 2)) % 6 != 5 else "\n")
print()
