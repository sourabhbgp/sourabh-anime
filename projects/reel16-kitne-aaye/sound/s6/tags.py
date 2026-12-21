"""AST scores of the labels that matter for the wordless takes. .venv-voice/bin/python tags.py file:a:b ..."""
import sys, subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor as F, ASTForAudioClassification as M
n = "MIT/ast-finetuned-audioset-10-10-0.4593"; f = F.from_pretrained(n); m = M.from_pretrained(n).eval(); ids = {v: k for k, v in m.config.id2label.items()}
K = ["Breathing", "Sigh", "Gasp", "Snoring", "Snort", "Crying, sobbing", "Whimper", "Wail, moan", "Groan", "Screaming", "Baby cry, infant cry", "Sniff", "Whispering", "Singing", "Laughter", "Cough", "Speech"]
for a in sys.argv[1:]:
    p, s, e = a.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)[int(float(s)*16000):int(float(e)*16000)]
    with torch.no_grad(): y = torch.sigmoid(m(**f(x/max(abs(x).max(),1e-6)*.5, sampling_rate=16000, return_tensors="pt")).logits)[0]
    print(p.split("/")[-1], s, e, " ".join(f"{k} {y[int(ids[k])]:.2f};" for k in K if y[int(ids[k])] > .015))
