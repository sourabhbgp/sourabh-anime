"""Per span: median f0, p10-p90 and the voiced share (pyin). Usage: voiced.py file@a:b[,a:b] ..."""
import sys, numpy as np, librosa
for arg in sys.argv[1:]:
    p, sp = arg.split("@"); x, sr = librosa.load(p, sr=16000, mono=True); out = []
    for s in sp.split(","):
        a, b = map(float, s.split(":")); seg = x[int(a * sr):int(b * sr)]
        f0, vf, _ = librosa.pyin(seg, fmin=70, fmax=600, sr=sr, frame_length=1024, hop_length=160)
        rms = librosa.feature.rms(y=seg, frame_length=1024, hop_length=160)[0][:len(vf)]; act = rms > rms.max() * 0.1
        f = f0[~np.isnan(f0)]
        out.append(f"[{a:.2f}-{b:.2f} " + ("unv" if len(f) < 6 else f"{np.median(f):.0f}Hz {np.percentile(f,10):.0f}-{np.percentile(f,90):.0f}") + f" voiced {100*(vf&act).sum()/max(1,act.sum()):.0f}%]")
    print(p.split('/')[-1], " ".join(out))
