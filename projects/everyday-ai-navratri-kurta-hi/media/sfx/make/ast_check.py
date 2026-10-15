"""AST AudioSet classifier check for SFX files (reel-sound rule): top labels per file or per segment.
Usage: .venv-voice/bin/python ast_check.py <file> [start end] ...   (several files allowed; start/end in seconds apply to all)"""
import subprocess, sys
import numpy as np, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe = ASTFeatureExtractor.from_pretrained(M); model = ASTForAudioClassification.from_pretrained(M).eval()
args = sys.argv[1:]; seg = None
if len(args) >= 3 and all(a.replace('.', '').isdigit() for a in args[-2:]): seg = (float(args[-2]), float(args[-1])); args = args[:-2]
for f in args:
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(seg[0]), "-t", str(seg[1] - seg[0])] if seg else []) + ["-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, "<f4")
    with torch.no_grad():
        p = torch.sigmoid(model(**fe(x, sampling_rate=16000, return_tensors="pt")).logits[0])
    top = torch.topk(p, 5)
    print(f.split("/")[-1], seg or "", " | ".join(f"{model.config.id2label[i.item()]} {v:.2f}" for v, i in zip(top.values, top.indices)))
