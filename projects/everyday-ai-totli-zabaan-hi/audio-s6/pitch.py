"""Median f0 (pyin), p10-p90, and voiced share per span. Usage: pitch.py file@a:b[,a:b] ..."""
import sys, numpy as np, librosa
for arg in sys.argv[1:]:
    p, sp = arg.split("@"); out = []
    x, sr = librosa.load(p, sr=16000, mono=True)
    for s in sp.split(","):
        a, b = map(float, s.split(":")); seg = x[int(a * sr):int(b * sr)]
        f0, vf, _ = librosa.pyin(seg, fmin=90, fmax=800, sr=sr, frame_length=1024, hop_length=160)
        f = f0[~np.isnan(f0)]
        out.append(f"[{a:.2f}-{b:.2f} " + ("unvoiced]" if len(f) < 6 else f"{np.median(f):.0f}Hz p10-90 {np.percentile(f,10):.0f}-{np.percentile(f,90):.0f} span {12*np.log2(np.percentile(f,90)/np.percentile(f,10)):.1f}st]"))
    print(p, " ".join(out))
