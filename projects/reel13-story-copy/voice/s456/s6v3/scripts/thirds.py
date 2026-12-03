"""Median pitch of the first, middle and last third of voiced (modal, 130 Hz+) frames per take."""
import sys, json, numpy as np, librosa
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000)
    f0, vf, _ = librosa.pyin(y, fmin=90, fmax=450, sr=sr, frame_length=1024, hop_length=160)
    v = f0[vf & ~np.isnan(f0)]; v = v[v >= 130]
    t = np.array_split(v, 3) if len(v) >= 3 else [v, v, v]
    print(json.dumps({"file": p.split("/")[-1], "thirds": [round(float(np.median(x))) if len(x) else 0 for x in t]}))
