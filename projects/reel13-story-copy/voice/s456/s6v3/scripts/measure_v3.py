"""Scene 6 v3: every take measured against the approved Scene 1 take voice/s1/son.mp3 (take c).
Per file: pYIN pitch 90-450 Hz (median, p10-p90 spread st), voiced share of active frames (active = within 30 dB of
the peak), lowest voiced share of any 0.5 s window, syllables per active second, EBU R128 LUFS, dyn (p95 - p30 dB),
MFCC 1-12 mean of voiced frames, iqr = p25-p75 pitch spread of the modal frames (st), creak = share of voiced
frames under 130 Hz (vocal fry; son.mp3 has 20%), f0_modal = median of voiced frames at 130 Hz and up. Then vs son.mp3: d_pitch st (modal median), d_spread st, d_voiced, d_rate, d_lufs, timbre
(MFCC distance). score = |d_pitch|/1.5 + |d_iqr|/1.5 + |d_creak|/15 + |d_voiced|/15 + |d_rate|/1.5 + |d_lufs|/3 + timbre/yard,
yard = MFCC distance between son.mp3's two halves (same take, different words). Lower = closer to son.mp3.
Usage (from voice/s456): ../../../../.venv-parler/bin/python s6v3/scripts/measure_v3.py > s6v3/measures.jsonl"""
import json, glob, subprocess, re
import numpy as np, librosa
SYL = {"son": 12, "sonA": 7, "sonB": 5, "s6l1": 9, "s6l2": 4, "s6l3": 17}
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
def meas(p, name):
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=90, fmax=450, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9)
    act = db > db.max() - 30
    n = min(len(act), len(vf)); act, vf, f0, db = act[:n], vf[:n], f0[:n], db[:n]
    ok = vf & act & ~np.isnan(f0); v = f0[ok]
    wins = [float(np.mean(vf[i:i + 50][act[i:i + 50]])) for i in range(0, n, 50) if act[i:i + 50].sum() >= 15]
    mf = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, hop_length=hop)[1:13, :n]
    idx = np.where(act)[0]
    return {"file": p.split("voice/")[-1], "f0": round(float(np.median(v))), "spread": round(float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))), 1),
            "iqr": round(float(12 * np.log2(np.percentile(v[v >= 130], 75) / np.percentile(v[v >= 130], 25))), 1) if (v >= 130).sum() > 5 else 0, "creak": round(float(np.mean(v < 130)) * 100),
            "f0_modal": round(float(np.median(v[v >= 130]))) if (v >= 130).any() else 0,
            "voiced": round(float(np.mean(vf[act])) * 100), "min_win": round(min(wins) * 100) if wins else None,
            "rate": round(SYL[name] / (act.sum() * hop / sr), 1), "span": round((idx[-1] - idx[0]) * hop / sr, 2),
            "lufs": lufs(p), "dyn": round(float(np.percentile(db[act], 95) - np.percentile(db[act], 30)), 1),
            "mfcc": [round(float(x), 2) for x in mf[:, ok].mean(axis=1)]}
V = "../"
# son.mp3 halves (yardstick): cut in the longest pause
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V + "s1/son.mp3", "-ar", "16000", "-ac", "1", "s6v3/ref/son.wav"], check=True)
y, sr = librosa.load("s6v3/ref/son.wav", sr=16000)
iv = librosa.effects.split(y, top_db=30); gaps = [(iv[i + 1][0] - iv[i][1], (iv[i + 1][0] + iv[i][1]) // 2) for i in range(len(iv) - 1)]
cut = max(gaps)[1] / sr
for a, b, nm in [(0, cut, "sonA"), (cut, len(y) / sr, "sonB")]:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "s6v3/ref/son.wav", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", f"s6v3/ref/{nm}.wav"], check=True)
ref = meas(V + "s1/son.mp3", "son"); A = meas("s6v3/ref/sonA.wav", "sonA"); B = meas("s6v3/ref/sonB.wav", "sonB")
dist = lambda a, b: float(np.linalg.norm(np.array(a["mfcc"]) - np.array(b["mfcc"])))
yard = dist(A, B)
for r, g in [(ref, "ref"), (A, "ref"), (B, "ref")]:
    r["group"] = g; r["cut"] = round(cut, 2); r["yard"] = round(yard, 1); print(json.dumps(r))
files = [(f, "v3") for f in sorted(glob.glob("s6v3/takes/*.mp3"))]
files += [(f"s6v2/takes/{l}-v2a.mp3", "v2") for l in ("s6l1", "s6l2", "s6l3")]
files += [("takes/s6l1-a.mp3", "v1"), ("takes/s6l2-a.mp3", "v1"), ("takes/s6l3-c.mp3", "v1")]
for f, g in files:
    r = meas(f, f.split("/")[-1].split("-")[0]); r["group"] = g
    r["d_pitch"] = round(12 * np.log2(max(r["f0_modal"], 1) / ref["f0_modal"]), 1); r["d_spread"] = round(r["spread"] - ref["spread"], 1); r["d_iqr"] = round(r["iqr"] - ref["iqr"], 1); r["d_creak"] = r["creak"] - ref["creak"]
    r["d_modal"] = round(12 * np.log2(r["f0_modal"] / ref["f0_modal"]), 1) if r["f0_modal"] else None
    r["d_voiced"] = r["voiced"] - ref["voiced"]; r["d_rate"] = round(r["rate"] - ref["rate"], 1); r["d_lufs"] = round(r["lufs"] - ref["lufs"], 1)
    r["timbre"] = round(dist(r, ref), 1)
    r["score"] = round(abs(r["d_pitch"]) / 1.5 + abs(r["d_iqr"]) / 1.5 + abs(r["d_creak"]) / 15 + abs(r["d_voiced"]) / 15 + abs(r["d_rate"]) / 1.5 + abs(r["d_lufs"]) / 3 + r["timbre"] / yard, 2)
    print(json.dumps(r), flush=True)
