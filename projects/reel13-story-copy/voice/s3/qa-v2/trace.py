"""Voicing trace: per 0.1 s step, '#' voiced, '.' active but unvoiced (breath/whisper/consonant), ' ' silent; Whisper word
starts marked under it. Usage: trace.py spans.jsonl names..."""
import json, sys, numpy as np, librosa
S = {json.loads(l)["path"].split("/")[-1][:-4]: json.loads(l) for l in open(sys.argv[1])}
for n in sys.argv[2:]:
    d = S[n]; y, sr = librosa.load(d["path"], sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9); act = db > db.max() - 35
    row = ""
    for i in range(0, len(vf), 10):
        a, v = act[i:i + 10].mean(), vf[i:i + 10][act[i:i + 10]].mean() if act[i:i + 10].any() else 0
        row += " " if a < .3 else ("#" if v >= .6 else ("+" if v >= .3 else "."))
    marks = [" "] * len(row)
    for k, (w, a, b) in enumerate(d["words"]):
        j = min(int(a * 10), len(row) - 1); marks[j] = str(k + 1)[-1]
    print(n.ljust(16), row); print(" " * 17 + "".join(marks))
