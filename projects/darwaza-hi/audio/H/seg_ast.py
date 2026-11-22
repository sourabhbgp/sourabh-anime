"""AST labels on file segments: python seg_ast.py file:start:dur ..."""
import sys, subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe, model = ASTFeatureExtractor.from_pretrained(M), ASTForAudioClassification.from_pretrained(M).eval()
for a in sys.argv[1:]:
    p, s, d = a.rsplit(":", 2)
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",s,"-t",d,"-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)
    x = np.pad(x, (0, max(0, 16000 - len(x))))
    with torch.no_grad(): pr = torch.sigmoid(model(**fe(x, sampling_rate=16000, return_tensors="pt")).logits[0])
    i = pr.argsort(descending=True)[:5]
    print(a.split("/")[-1], "->", ", ".join(f"{model.config.id2label[int(j)]} {pr[j]:.2f}" for j in i))
