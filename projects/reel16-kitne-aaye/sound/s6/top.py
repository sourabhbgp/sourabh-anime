import sys, subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor as F, ASTForAudioClassification as M
n = "MIT/ast-finetuned-audioset-10-10-0.4593"; f = F.from_pretrained(n); m = M.from_pretrained(n).eval()
for a in sys.argv[1:]:
    p, s, e = a.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)[int(float(s)*16000):int(float(e)*16000)]
    with torch.no_grad(): y = torch.sigmoid(m(**f(x/max(abs(x).max(),1e-6)*.5, sampling_rate=16000, return_tensors="pt")).logits)[0].numpy()
    print(p.split("/")[-1], s, e, " ".join(f"{m.config.id2label[i]} {y[i]*1000:.0f};" for i in (-y).argsort()[:7]))
