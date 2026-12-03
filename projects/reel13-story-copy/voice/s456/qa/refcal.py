"""Calibration on the reference stems: how the reference boy's crying lines (Scene 6) sit against his calm line (Scene 4),
and the reference bully. Segments = refwords.jsonl times minus the clip offset (s4.wav starts 95.0, s6.wav 127.0).
Also re-tracks the Scene 6 line 2 take a with fmax 1000 Hz to see whether its high "Thank" is a real flip. Run from voice/s456."""
import numpy as np, librosa
def m(p, a, b, fmax=500):
    y, sr = librosa.load(p, sr=16000, offset=a, duration=b - a); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=fmax, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9); act = db > db.max() - 35
    v = f0[vf & act & ~np.isnan(f0)]
    return f"f0 {np.median(v):.0f} Hz  spread {12*np.log2(np.percentile(v,90)/np.percentile(v,10)):.1f} st  voiced {100*vf[act].mean():.0f}%  voiced level {np.median(db[vf&act]):.1f} dB"
for lab, p, a, b in [("REF bully 'Let's see today's...'", "ref/s4.wav", 1.82, 3.9), ("REF boy calm S4 'I think mom...'", "ref/s4.wav", 19.04, 22.14),
                     ("REF boy cry L1", "ref/s6.wav", 1.42, 3.32), ("REF boy cry L2", "ref/s6.wav", 4.44, 5.56), ("REF boy cry L3", "ref/s6.wav", 7.18, 11.14)]:
    print(lab.ljust(36), m(p, a, b))
for f in ["s6l2-a", "s6l2-c"]:
    y, sr = librosa.load(f"takes/{f}.mp3", sr=16000)
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=1000, sr=sr, frame_length=2048, hop_length=160)
    print(f, "fmax1000 per 0.05 s:", " ".join(f"{t*.05:.2f}:{np.nanmedian(f0[t*5:t*5+5]):.0f}" for t in range(len(f0)//5) if vf[t*5:t*5+5].any()))
