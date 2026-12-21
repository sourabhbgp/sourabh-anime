"""metal score of clips: Clang, Dishes, Cowbell, Chink, Ding, plus loudest 0.1 s at equal peak"""
import sys, subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor as F, ASTForAudioClassification as M
n = "MIT/ast-finetuned-audioset-10-10-0.4593"; f = F.from_pretrained(n); m = M.from_pretrained(n).eval(); K = ["Clang", "Dishes, pots, and pans", "Cowbell", "Chink, clink", "Ding", "Drum", "Music", "Smash, crash"]; I = [m.config.label2id[k] for k in K]; R = []
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)
    with torch.no_grad(): z = torch.sigmoid(m(**f(x / abs(x).max() * .5, sampling_rate=16000, return_tensors="pt")).logits)[0]
    R.append((float(z[I[0]] + z[I[1]]), p.split("/")[-1], [round(float(z[i]), 2) for i in I], 20 * np.log10(max(np.sqrt((x[i:i+1600]**2).mean()) for i in range(0, len(x)-1600, 160)))))
print(K)
for r in sorted(R, reverse=True): print(f"{r[1]:32} {r[2]}  0.1 s {r[3]:.1f}")
