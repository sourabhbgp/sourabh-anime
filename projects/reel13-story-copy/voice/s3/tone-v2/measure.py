"""v2 measures per take: pYIN pitch limited to 90-450 Hz (median, p10-p90 spread in st), voiced share of the active
frames (active = within 30 dB of the peak), the lowest voiced share of any active 0.5 s window (0 = a whispered or
breathy stretch), integrated loudness (LUFS), articulation rate (syllables of the line per active second).
Usage: .venv-parler/bin/python measure.py files... -> JSON lines."""
import json, sys, subprocess, re
import numpy as np, librosa
SYL = {"maa1": 7, "maa2": 26, "maa5": 4, "boy3": 12, "boy4": 4, "son": 0}  # romanized vowel groups per line
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=90, fmax=450, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9)
    act = db > db.max() - 30
    v = f0[vf & act & ~np.isnan(f0)]
    st = 50; wins = [float(np.mean(vf[i:i + st][act[i:i + st]])) for i in range(0, len(vf), st) if act[i:i + st].sum() >= 15]
    name = p.split("/")[-1].split("-")[0]; actsec = act.sum() * hop / sr
    print(json.dumps({"file": p.split("/")[-1], "dur": round(len(y) / sr, 2), "f0": round(float(np.median(v))) if len(v) else 0,
        "spread": round(float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))), 1) if len(v) else 0,
        "voiced": round(float(np.mean(vf[act])) * 100), "min_win": round(min(wins) * 100) if wins else None,
        "lufs": lufs(p), "rate": round(SYL.get(name, 0) / actsec, 1) if SYL.get(name) else None}))
