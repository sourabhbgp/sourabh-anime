"""Scene 3 checks (measurement only): loudness, true peak, short-term max, music over the beds (300 Hz to 4 kHz),
Whisper words on the full mix, the phone simulation and the mono fold-down, AST labels per 2 s window.
Run from the repo root: .venv-voice/bin/python projects/reel13-story-copy/sound/s3/check_s3.py"""
import json, re, subprocess, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
P = Path("projects/reel13-story-copy"); M = P / "media/s3"; SR = 48000
out = {}
def ebur(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
    st = [float(v) for v in re.findall(r"S:\s*(-?[\d.]+)", r)]
    return dict(integrated_lufs=I, true_peak_dbfs=tp, max_short_term_lufs=max(st))
out["S3-mix.wav"] = ebur(M / "S3-mix.wav")
out["S1S2S3-join.wav"] = ebur(P / "media/preview/S1S2S3-join.wav")
mus, _ = sf.read(M / "stems/S3-music.wav", always_2d=True); amb, _ = sf.read(M / "stems/S3-amb.wav", always_2d=True)
sos = butter(4, [300, 4000], "bandpass", fs=SR, output="sos")
bm, ba = sosfilt(sos, mus.mean(1)), sosfilt(sos, amb.mean(1))
out["music_over_beds_db_300_4k_per_s"] = [round(float(10 * np.log10((bm[i:i + SR] ** 2).mean() / ((ba[i:i + SR] ** 2).mean() + 1e-15))), 1)
                                          for i in range(0, len(bm) - SR + 1, SR)]
mix, _ = sf.read(M / "S3-mix.wav", always_2d=True)
out["mono_fold_down_loss_lu"] = None
import mlx_whisper
def words(x, name):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/a.wav", x, SR)
        r = mlx_whisper.transcribe(f"{d}/a.wav", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi",
                                   word_timestamps=False, condition_on_previous_text=False)
    return [(round(s["start"] + 0, 1), round(s["end"], 1), s["text"].strip()) for s in r["segments"]]
def chain(x, c):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", c, f"{d}/o.wav"], check=True)
        y, _ = sf.read(f"{d}/o.wav", always_2d=True)
    return y
phone = chain(mix, "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4")
mono = mix.mean(1, keepdims=True)
def kw_lufs(x):
    from scipy.signal import lfilter
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    y = lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0); return float(-0.691 + 10 * np.log10((y ** 2).mean(0).sum()))
out["mono_fold_down_loss_lu"] = round(kw_lufs(mix) - kw_lufs(np.repeat(mono, 2, 1)), 2)
for name, x in [("full_mix", mix), ("phone_sim", phone), ("mono", mono)]:
    out[f"whisper_{name}"] = words(x, name)
# AST labels per 2 s window of the full mix
import torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
A = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe = ASTFeatureExtractor.from_pretrained(A); model = ASTForAudioClassification.from_pretrained(A).eval()
x16 = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(M / "S3-mix.wav"), "-ac", "1", "-ar", "16000", "-f",
                                    "f32le", "-"], capture_output=True).stdout, np.float32)
amb16 = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(M / "stems/S3-amb.wav"), "-ac", "1", "-ar", "16000",
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
for nm, sig in [("ast_mix", x16), ("ast_beds_only", amb16)]:
    rows = []
    for i in range(0, len(sig) - 16000, 32000):
        with torch.no_grad():
            p = torch.sigmoid(model(**fe(sig[i:i + 32000], sampling_rate=16000, return_tensors="pt")).logits)[0]
        t = torch.topk(p, 4); rows.append(f"{i / 16000:4.0f}s " + ", ".join(f"{model.config.id2label[int(k)]} {float(v):.2f}" for v, k in zip(t.values, t.indices)))
    out[nm] = rows
json.dump(out, open(M / "S3-checks.json", "w"), indent=1, ensure_ascii=False)
for k, v in out.items():
    if isinstance(v, list) and v and isinstance(v[0], str): print(k); [print("  ", r) for r in v]
    else: print(k, v)
