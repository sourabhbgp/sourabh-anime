"""Median pitch (pYIN), p10-p90 spread in semitones, and median F1-F3 (LPC) of voiced frames.
Usage: .venv-parler/bin/python measure.py a.mp3 [b.mp3 ...]  -> one JSON line per file.
Formants from short lines are rough: compare voices on the same line only."""
import json, sys
import numpy as np, librosa

def formants(y, sr, voiced_idx, hop):
    out = []
    n = int(0.03 * sr)
    win = np.hamming(n)
    for i in voiced_idx:
        s = i * hop
        fr = y[s:s + n]
        if len(fr) < n or np.max(np.abs(fr)) < 1e-3:
            continue
        fr = np.append(fr[0], fr[1:] - 0.97 * fr[:-1]) * win
        try:
            a = librosa.lpc(fr, order=14)
        except Exception:
            continue
        r = [x for x in np.roots(a) if np.imag(x) > 0]
        f = sorted((np.angle(x) * sr / (2 * np.pi), -0.5 * sr / np.pi * np.log(abs(x))) for x in r)
        f = [fr_ for fr_, bw in f if fr_ > 200 and bw < 500]
        if len(f) >= 3:
            out.append(f[:3])
    return np.median(np.array(out), axis=0) if out else [0, 0, 0]

for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=12000, mono=True)
    hop = 120
    f0, vf, _ = librosa.pyin(y, fmin=80, fmax=800, sr=sr, frame_length=1024, hop_length=hop)
    v = f0[vf & ~np.isnan(f0)]
    vidx = np.where(vf)[0]
    F = formants(y, sr, vidx, hop)
    med = float(np.median(v)) if len(v) else 0
    spread = float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))) if len(v) else 0
    print(json.dumps({"file": p, "f0": round(med), "spread": round(spread, 1),
                      "F1": round(F[0]), "F2": round(F[1]), "F3": round(F[2]), "voiced_s": round(len(v) * hop / sr, 2)}))
