"""Crying against laughter, sigh, gasp: score x1000 and rank among 527 AST labels. cryrank.py file:a:b ..."""
import sys, subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor as F, ASTForAudioClassification as M
n = "MIT/ast-finetuned-audioset-10-10-0.4593"; f = F.from_pretrained(n); m = M.from_pretrained(n).eval(); ids = {v: int(k) for k, v in m.config.id2label.items()}
K = ["Crying, sobbing", "Whimper", "Wail, moan", "Groan", "Laughter", "Giggle", "Belly laugh", "Chuckle, chortle", "Sigh", "Gasp", "Breathing", "Cough","Snoring","Rustle","Snort","Wheeze", "Speech"]; K = [k for k in K if k in ids]
for a in sys.argv[1:]:
    p, s, e = a.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)[int(float(s)*16000):int(float(e)*16000)]
    with torch.no_grad(): y = torch.sigmoid(m(**f(x/max(abs(x).max(),1e-6)*.5, sampling_rate=16000, return_tensors="pt")).logits)[0].numpy()
    r = (-y).argsort().argsort() + 1; print(p.split("/")[-1], s, e, "|", " ".join(f"{k.split(',')[0]} {y[ids[k]]*1000:.0f}(#{r[ids[k]]})" for k in K))
