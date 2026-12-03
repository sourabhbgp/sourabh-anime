"""Independent QA measures for Scenes 4 and 6 takes (QA worker, method of voice/s3/qa-v2/measure.py).
Per file: speech span, pYIN pitch 75-500 Hz (median, p10-p90 spread st, first vs last third st), voiced share of
active frames, every active 0.5 s window's voiced share (min, count under 20%), centroid, EBU R128 loudness,
syllables per active second, STRESS (frame loudness p95 - p30 over active frames, dB), END (pitch of the last voiced
0.4 s vs median, st), TAIL (loudness of the last 0.4 s of activity vs the p95, dB), AST cue maxima over 1 s windows,
MFCC 1-12 mean of voiced frames. Usage: .venv-parler/bin/python measure.py files... > measures.jsonl"""
import json, sys, subprocess, re, os
import numpy as np, librosa, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
SYL = {"s4bully": 6, "bully": 0, "s4boy": 17, "s6l1": 9, "s6l2": 4, "s6l3": 17, "boy3": 12, "boy4": 4}
M = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe, model = ASTFeatureExtractor.from_pretrained(M), ASTForAudioClassification.from_pretrained(M).eval()
lab = model.config.label2id
CUES = {"whisper": "Whispering", "breathing": "Breathing", "sigh": "Sigh", "crying": "Crying, sobbing",
        "whimper": "Whimper", "laughter": "Laughter", "giggle": "Giggle", "snicker": "Snicker", "child": "Child speech, kid speaking",
        "speech": "Speech"}
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
def ast(y):
    out = {k: 0.0 for k in CUES}; n = 16000
    segs = [y[s:s + n] for s in range(0, max(len(y) - n // 2, 1), n // 2)] or [y]
    for seg in segs:
        if np.sqrt(np.mean(seg ** 2)) < 0.003: continue
        if len(seg) < 4000: seg = np.pad(seg, (0, 4000 - len(seg)))
        with torch.no_grad():
            pr = torch.sigmoid(model(**fe(seg, sampling_rate=16000, return_tensors="pt")).logits[0])
        for k, l in CUES.items(): out[k] = max(out[k], round(float(pr[lab[l]]), 2))
    return out
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, vp = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9)
    act = db > db.max() - 35
    idx = np.where(act)[0]; span = (idx[-1] - idx[0]) * hop / sr if len(idx) else 0
    good = vf & act & ~np.isnan(f0); v = f0[good]; gi = np.where(good)[0]
    third = len(v) // 3
    wins = [float(np.mean(vf[i:i + 50][act[i:i + 50]])) for i in range(0, len(vf), 50) if act[i:i + 50].sum() >= 15]
    cent = librosa.feature.spectral_centroid(y=y, sr=sr, n_fft=1024, hop_length=hop)[0][: len(vf)]
    mf = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, n_fft=1024, hop_length=hop)[:, : len(vf)]
    base = os.path.basename(p); name = base.split("-")[0]; actsec = act.sum() * hop / sr
    da = db[act]; p95 = np.percentile(da, 95)
    endv = f0[gi[gi >= gi[-1] - 40]] if len(gi) else []
    d = {"file": base, "dir": os.path.abspath(p).split("/")[-2], "dur": round(len(y) / sr, 2), "span": round(span, 2),
         "start": round(idx[0] * hop / sr, 2) if len(idx) else 0,
         "f0": round(float(np.median(v))) if len(v) else 0,
         "spread": round(float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))), 1) if len(v) > 5 else 0,
         "slope": round(float(12 * np.log2(np.median(v[-third:]) / np.median(v[:third]))), 1) if third > 3 else 0,
         "voiced": round(float(np.mean(vf[act])) * 100), "vprob": round(float(np.nanmean(vp[act])) * 100),
         "min_win": round(min(wins) * 100) if wins else None, "low_wins": sum(w < 0.2 for w in wins),
         "centroid": round(float(np.median(cent[good]))) if good.any() else 0, "lufs": lufs(p),
         "rate": round(SYL[name] / actsec, 1) if SYL.get(name) else None,
         "stress": round(float(p95 - np.percentile(da, 30)), 1),
         "end_st": round(float(12 * np.log2(np.median(endv) / np.median(v))), 1) if len(endv) else None,
         "tail_db": round(float(np.mean(db[idx[-1] - 39: idx[-1] + 1]) - p95), 1) if len(idx) > 40 else None,
         "mfcc": [round(float(x), 2) for x in mf[1:, good].mean(axis=1)] if good.any() else [], "ast": ast(y)}
    print(json.dumps(d), flush=True)
