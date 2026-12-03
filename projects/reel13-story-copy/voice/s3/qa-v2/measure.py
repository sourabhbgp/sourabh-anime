"""Independent QA measures for Scene 3 takes (written by the QA worker, not the recorder).
Per file: speech span (first to last frame within 35 dB of the peak), pYIN pitch 75-500 Hz (median, p10-p90 spread in
semitones, first-third vs last-third median in st), voiced share of active frames, mean pYIN voiced probability, every
active 0.5 s window's voiced share (min, and count under 20%), spectral centroid of voiced frames (brightness),
EBU R128 integrated loudness, syllables per active second, AST AudioSet scores (whole file max over 1 s windows) for
whisper / breathing / sigh / crying / laughter / child speech, MFCC 1-12 mean of voiced frames (timbre).
Usage: .venv-parler/bin/python measure.py files... > out.jsonl"""
import json, sys, subprocess, re
import numpy as np, librosa, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
SYL = {"maa1": 7, "maa2": 26, "maa5": 4, "boy3": 12, "boy4": 4}
M = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe, model = ASTFeatureExtractor.from_pretrained(M), ASTForAudioClassification.from_pretrained(M).eval()
lab = model.config.label2id
CUES = {"whisper": "Whispering", "breathing": "Breathing", "sigh": "Sigh", "crying": "Crying, sobbing",
        "whimper": "Whimper", "laughter": "Laughter", "giggle": "Giggle", "child": "Child speech, kid speaking",
        "female": "Female speech, woman speaking", "speech": "Speech"}
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
def ast(y):
    out = {k: 0.0 for k in CUES}; n = 16000
    segs = [y[s:s + n] for s in range(0, max(len(y) - n // 2, 1), n // 2)] or [y]
    for seg in segs:
        if np.sqrt(np.mean(seg ** 2)) < 0.003: continue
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
    good = vf & act & ~np.isnan(f0); v = f0[good]
    third = len(v) // 3
    wins = [float(np.mean(vf[i:i + 50][act[i:i + 50]])) for i in range(0, len(vf), 50) if act[i:i + 50].sum() >= 15]
    cent = librosa.feature.spectral_centroid(y=y, sr=sr, n_fft=1024, hop_length=hop)[0][: len(vf)]
    mf = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, n_fft=1024, hop_length=hop)[:, : len(vf)]
    name = p.split("/")[-1].split("-")[0]; actsec = act.sum() * hop / sr
    d = {"file": p.split("/")[-1], "dir": __import__("os").path.abspath(p).split("/")[-2], "dur": round(len(y) / sr, 2), "span": round(span, 2),
         "f0": round(float(np.median(v))) if len(v) else 0,
         "spread": round(float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))), 1) if len(v) > 5 else 0,
         "slope": round(float(12 * np.log2(np.median(v[-third:]) / np.median(v[:third]))), 1) if third > 3 else 0,
         "voiced": round(float(np.mean(vf[act])) * 100), "vprob": round(float(np.nanmean(vp[act])) * 100),
         "min_win": round(min(wins) * 100) if wins else None, "low_wins": sum(w < 0.2 for w in wins),
         "centroid": round(float(np.median(cent[good]))) if good.any() else 0, "lufs": lufs(p),
         "rate": round(SYL[name] / actsec, 1) if name in SYL else None,
         "mfcc": [round(float(x), 2) for x in mf[1:, good].mean(axis=1)] if good.any() else [], "ast": ast(y)}
    print(json.dumps(d), flush=True)
