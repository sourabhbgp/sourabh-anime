"""Pitch (pYIN) median, p10-p90 spread (semitones), max swing (p5-p95), contour per 0.25 s,
loudness (integrated LUFS, peak-to-median short-term level range) for each take.
Usage: ../../../../../.venv-parler/bin/python measure2.py files... -> JSON lines."""
import json, sys, subprocess, re
import numpy as np, librosa
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", e); LRA = re.findall(r"LRA:\s+(-?[\d.]+) LU", e); pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
    return float(I[-1]), float(LRA[-1]), float(pk[-1])
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000, mono=True)
    hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=80, fmax=900, sr=sr, frame_length=1024, hop_length=hop)
    v = f0[vf & ~np.isnan(f0)]
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0]
    db = 20 * np.log10(rms + 1e-9); act = db[db > db.max() - 40]
    I, LRA, pk = lufs(p)
    # contour: median f0 per 0.25 s window, semitones re overall median
    med = float(np.median(v)) if len(v) else 0
    step = int(0.25 * sr / hop); cont = []
    for i in range(0, len(f0), step):
        w = f0[i:i + step]; w = w[~np.isnan(w)]
        cont.append(round(12 * np.log2(np.median(w) / med), 1) if len(w) and med else None)
    print(json.dumps({"file": p, "dur": round(len(y) / sr, 2), "f0": round(med),
        "spread": round(float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))), 1) if len(v) else 0,
        "swing": round(float(12 * np.log2(np.percentile(v, 95) / np.percentile(v, 5))), 1) if len(v) else 0,
        "f0_max": round(float(np.percentile(v, 95))) if len(v) else 0,
        "lufs": I, "peak": pk, "dyn_db": round(float(np.percentile(act, 95) - np.percentile(act, 30)), 1),
        "voiced_s": round(len(v) * hop / sr, 2), "contour": cont}))
