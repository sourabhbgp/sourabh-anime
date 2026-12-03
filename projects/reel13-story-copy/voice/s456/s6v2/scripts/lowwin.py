"""Where the 0.5 s windows under 20% voiced sit (s), per take, and per-third pitch. Usage: .venv-parler/bin/python lowwin.py files..."""
import sys, json, numpy as np, librosa
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=90, fmax=450, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9); act = db > db.max() - 30
    low = [round(i * hop / sr, 1) for i in range(0, len(vf), 50) if act[i:i + 50].sum() >= 15 and np.mean(vf[i:i + 50][act[i:i + 50]]) < 0.2]
    v = np.where(vf & act & ~np.isnan(f0))[0]; th = np.array_split(v, 3) if len(v) >= 3 else []
    print(json.dumps({"file": p.split("/")[-1], "low_at": low, "f0_thirds": [round(float(np.median(f0[t]))) for t in th]}))
