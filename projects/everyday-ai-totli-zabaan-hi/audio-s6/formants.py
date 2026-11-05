"""Rough LPC formants (median F1 F2 F3 over loud voiced frames). Usage: formants.py file@a:b ..."""
import sys, numpy as np, librosa
for arg in sys.argv[1:]:
    p, sp = arg.split("@"); a, b = map(float, sp.split(":"))
    x, sr = librosa.load(p, sr=16000, mono=True, offset=a, duration=b - a); x = librosa.effects.preemphasis(x)
    fr = librosa.util.frame(x, frame_length=480, hop_length=160).T; e = (fr ** 2).mean(1); F = []
    for f in fr[e > np.percentile(e, 60)]:
        A = librosa.lpc(f * np.hamming(len(f)), order=12); r = [z for z in np.roots(A) if z.imag > 0]
        fq = sorted(np.angle(r) * sr / (2 * np.pi)); bw = [-sr / np.pi * np.log(abs(z)) for z in r]
        fq = [q for q, w in sorted(zip(np.angle(r) * sr / (2 * np.pi), bw)) if 250 < q < 5000 and w < 500]
        if len(fq) >= 3: F.append(fq[:3])
    F = np.median(np.array(F), 0) if F else [0, 0, 0]
    print(f"{p}@{a}:{b} F1 {F[0]:.0f} F2 {F[1]:.0f} F3 {F[2]:.0f} (n {len(F)})")
