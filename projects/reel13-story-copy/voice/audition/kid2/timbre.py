"""Timbre distance (mean MFCC 1-12 of voiced frames, Euclidean) between takes of the SAME line.
Usage: timbre.py a.mp3 b.mp3 ... -> matrix."""
import sys, numpy as np, librosa
def emb(p):
    y, sr = librosa.load(p, sr=16000, mono=True)
    m = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, hop_length=160)
    rms = librosa.feature.rms(y=y, hop_length=160)[0][: m.shape[1]]
    keep = rms > 0.25 * np.median(rms[rms > 0])
    return m[1:, keep].mean(axis=1)
names = [p.rsplit("/", 1)[-1].replace(".mp3", "") for p in sys.argv[1:]]
E = [emb(p) for p in sys.argv[1:]]
print("".ljust(12) + "".join(n[:9].rjust(10) for n in names))
for n, e in zip(names, E):
    print(n[:12].ljust(12) + "".join(f"{np.linalg.norm(e - f):10.1f}" for f in E))
