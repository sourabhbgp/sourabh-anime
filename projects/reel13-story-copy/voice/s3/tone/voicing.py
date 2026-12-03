"""Voiced share (pYIN) of the active frames per 0.5 s window: 0 = breathy or whispered, 100 = full voice."""
import sys, numpy as np, librosa
for f in sys.argv[1:]:
    y, sr = librosa.load(f, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=80, fmax=900, sr=sr, frame_length=1024, hop_length=hop)
    db = 20*np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0]+1e-9); act = db > db.max()-30
    st = int(0.5*sr/hop)
    print(f, round(len(y)/sr, 2), " ".join(f"{i*0.01:.1f}:{round(float(np.mean(vf[i:i+st][act[i:i+st]]))*100) if act[i:i+st].any() else '-'}" for i in range(0, len(vf), st)))
