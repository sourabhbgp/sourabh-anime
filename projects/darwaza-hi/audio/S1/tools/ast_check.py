"""AudioSet labels (AST) for each file, optionally per window: python ast_check.py [--win 1.5] files..."""
import sys, subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe, model = ASTFeatureExtractor.from_pretrained(M), ASTForAudioClassification.from_pretrained(M).eval()
args = sys.argv[1:]; win = None
if args[0] == "--win": win = float(args[1]); args = args[2:]
def load(p):
    raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
def top(x, k=4):
    with torch.no_grad():
        pr = torch.sigmoid(model(**fe(x, sampling_rate=16000, return_tensors="pt")).logits[0])
    i = pr.argsort(descending=True)[:k]
    return ", ".join(f"{model.config.id2label[int(j)]} {pr[j]:.2f}" for j in i)
for p in args:
    x = load(p)
    if win:
        n = int(win*16000)
        for s in range(0, len(x), n):
            seg = x[s:s+n]
            if np.sqrt(np.mean(seg**2)) > 0.003: print(f"{p} {s/16000:5.1f}s: {top(seg)}")
    else: print(f"{p}: {top(x)}")
