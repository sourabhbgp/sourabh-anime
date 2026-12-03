"""Per word: voiced share (pYIN 75-500) and median pitch, plus the lowest voiced share of any 0.25 s active window.
Romanized word labels are positional (the line's words), Whisper only gives the times. Usage: perword.py spans.jsonl"""
import json, sys, numpy as np, librosa
L = {"maa1": "le beta tera tiffin", "maa2": "maaf karna beta kal bhi jal gaya tha na meri aankhein ab theek se dikhta nahi",
     "boy3": "koi baat nahi mummy achha tha sach mein", "boy4": "thank you mummy", "son": "?", "maa5": "thank you beta"}
for l in open(sys.argv[1]):
    d = json.loads(l); p = d["path"]; key = p.split("/")[-1].split("-")[0]; names = L[key].split()
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9); act = db > db.max() - 35
    w25 = [float(np.mean(vf[i:i + 25][act[i:i + 25]])) for i in range(0, len(vf), 12) if act[i:i + 25].sum() >= 18]
    words = d["words"]; per = []
    for i, (w, a, b) in enumerate(words):
        fa, fb = int(a * sr / hop), max(int(b * sr / hop), int(a * sr / hop) + 2)
        m = act[fa:fb]; v = vf[fa:fb][m] if m.any() else vf[fa:fb]
        ff = f0[fa:fb][vf[fa:fb] & ~np.isnan(f0[fa:fb])]
        per.append(f"{names[i] if len(words) == len(names) else '?' + str(i)}:{round(float(np.mean(v)) * 100)}%/{round(float(np.median(ff))) if len(ff) else '-'}")
    print(("./"+p).split("/")[-2][:2], p.split("/")[-1][:-4].ljust(16), "min0.25s", round(min(w25) * 100) if w25 else None, "|", " ".join(per))
