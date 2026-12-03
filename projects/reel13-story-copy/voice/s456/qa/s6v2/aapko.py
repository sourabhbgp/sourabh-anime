"""Line 3 start ("Aapko"): frame classes and pitch per 50 ms over the first 1.2 s of sound, to tell a real high start
from a pYIN octave error. Run from voice/s456 with .venv-parler."""
import numpy as np, librosa, sys
for n in sys.argv[1:]:
    y, sr = librosa.load(f"s6v2/takes/{n}.mp3", sr=16000); hop = 160
    f0, vf, vp = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9); act = db > db.max() - 35
    s = int(np.where(act)[0][0]); e = min(s + 120, len(f0))
    print(n, f"from {s/100:.2f}s pitch per 50 ms:", [round(float(np.nanmedian(f0[k:k+5]))) if np.any(vf[k:k+5]) else "-" for k in range(s, e, 5)])
    print("   level dB vs peak:", [round(float(db[k:k+5].mean() - db.max())) for k in range(s, e, 5)])
