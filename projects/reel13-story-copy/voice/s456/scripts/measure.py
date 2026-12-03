"""Scene 4/6 take measures. Same core as voice/s3/tone-v2/measure.py (pYIN 90-450 Hz; voiced share of active frames,
active = within 30 dB of the peak; lowest voiced share of any 0.5 s window, 0 = whisper or creak; EBU R128 LUFS;
syllables per active second) plus: span = first to last active frame (s); dyn = loudness p95 - p30 of active frames
in dB (stress; S2 bully target 16+); end_st = pitch of the last voiced 0.4 s minus the line median (st); tail_db =
loudness of the last active 0.4 s minus the line's p95 (trail-off); words = Whisper large-v3-turbo (hi) heard vs
expected. Words: words.py (needs .venv-voice). Usage: .venv-parler/bin/python measure.py files... (JSON lines)."""
import json, sys, subprocess, re
import numpy as np, librosa
SYL = {"s4bully": 7, "s4boy": 19, "s6l1": 9, "s6l2": 4, "s6l3": 20, "son": 0, "boy3": 12, "boy4": 4, "bully": 0}
EXP = {"s4bully": ["चल", "देख", "है", "आज", "का"],
       "s4boy": ["लग", "है", "आज", "मम", "ने", "कुछ", "अलग", "तरह", "से", "बना", "है"],
       "s6l1": ["अब", "जल", "हुआ", "नही", "लग"], "s6l2": ["थ", "यू", "मम"],
       "s6l3": ["आप", "दिख", "भी", "नही", "फिर", "भी", "आप", "इतन", "कोशि", "करत", "हो"]}
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=90, fmax=450, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9)
    act = db > db.max() - 30
    idx = np.where(act)[0]; a0, a1 = idx[0], idx[-1]
    ok = vf & act & ~np.isnan(f0); v = f0[ok]
    st = 50; wins = [float(np.mean(vf[i:i + st][act[i:i + st]])) for i in range(0, len(vf), st) if act[i:i + st].sum() >= 15]
    name = p.split("/")[-1].split("-")[0]; actsec = act.sum() * hop / sr
    med = float(np.median(v)) if len(v) else 0
    vi = np.where(ok)[0]; lastv = f0[vi[vi >= vi[-1] - 40]] if len(vi) else []
    tail = db[max(a0, a1 - 40):a1 + 1]
    r = {"file": p.split("/")[-1], "dur": round(len(y) / sr, 2), "span": round((a1 - a0) * hop / sr, 2), "f0": round(med),
         "spread": round(float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))), 1) if len(v) else 0,
         "voiced": round(float(np.mean(vf[act])) * 100), "min_win": round(min(wins) * 100) if wins else None,
         "lufs": lufs(p), "dyn": round(float(np.percentile(db[act], 95) - np.percentile(db[act], 30)), 1),
         "end_st": round(float(12 * np.log2(np.median(lastv) / med)), 1) if len(lastv) and med else None,
         "tail_db": round(float(np.mean(tail) - np.percentile(db[act], 95)), 1),
         "rate": round(SYL[name] / actsec, 1) if SYL.get(name) else None}
    print(json.dumps(r, ensure_ascii=False), flush=True)
