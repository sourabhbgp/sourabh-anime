"""Onsets in a clip with level and AST label: python onsets.py file [thr] [max]"""
import sys, subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe, model = ASTFeatureExtractor.from_pretrained(M), ASTForAudioClassification.from_pretrained(M).eval()
SR = 16000
p = sys.argv[1]; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.2; mx = int(sys.argv[3]) if len(sys.argv) > 3 else 15
x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
e = np.convolve(np.abs(x), np.ones(160)/160, "same"); e /= e.max()
ons, last = [], -1e9
for i in np.flatnonzero((e[1:] > thr) & (e[:-1] <= thr)):
    if i - last > 0.25*SR: ons.append(i); last = i
for i in ons[:mx]:
    seg = x[max(0,i-800):i+12000]
    with torch.no_grad(): pr = torch.sigmoid(model(**fe(seg, sampling_rate=SR, return_tensors="pt")).logits[0])
    k = pr.argsort(descending=True)[:3]
    pk = 20*np.log10(np.abs(x[i:i+4000]).max()+1e-9)
    print(f"{i/SR:7.2f}s pk {pk:5.1f}  " + ", ".join(f"{model.config.id2label[int(j)]} {pr[j]:.2f}" for j in k))
