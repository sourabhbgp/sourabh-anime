"""Per word (large-v3 word times from heard.jsonl): voiced share, median pitch, peak loudness (dB vs the take's p95).
Plus a voicing trace per 0.1 s ('#' voiced, '+' half, '.' active unvoiced, ' ' silent) with word starts marked.
Usage: .venv-parler/bin/python perword.py heard.jsonl > perword.txt"""
import json, sys, numpy as np, librosa
for l in open(sys.argv[1]):
    d = json.loads(l); p = d["path"]
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9); act = db > db.max() - 35
    p95 = np.percentile(db[act], 95); per = []
    for w, a, b in d["words"]:
        fa, fb = int(a * sr / hop), max(int(b * sr / hop), int(a * sr / hop) + 2)
        m = act[fa:fb]; v = vf[fa:fb][m] if m.any() else vf[fa:fb]
        ff = f0[fa:fb][vf[fa:fb] & ~np.isnan(f0[fa:fb])]
        per.append(f"{w}[{a:.2f}-{b:.2f}] {round(float(np.mean(v)) * 100)}% {round(float(np.median(ff))) if len(ff) else '-'}Hz {np.max(db[fa:fb]) - p95:+.0f}dB")
    row = ""
    for i in range(0, len(vf), 10):
        a, v = act[i:i + 10].mean(), vf[i:i + 10][act[i:i + 10]].mean() if act[i:i + 10].any() else 0
        row += " " if a < .3 else ("#" if v >= .6 else ("+" if v >= .3 else "."))
    marks = [" "] * len(row)
    for k, (w, a, b) in enumerate(d["words"]):
        marks[min(int(a * 10), len(row) - 1)] = str(k + 1)[-1]
    print(d["file"][:-4]); print("  " + " | ".join(per)); print("  trace |" + row + "|"); print("        |" + "".join(marks) + "|")
