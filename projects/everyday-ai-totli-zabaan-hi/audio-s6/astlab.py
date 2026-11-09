"""AST AudioSet top labels per span (+ chosen classes). Usage: ast.py file@a:b[,a:b] ..."""
import sys, numpy as np, torch, subprocess, io, soundfile as sf
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"; fe = ASTFeatureExtractor.from_pretrained(M); md = ASTForAudioClassification.from_pretrained(M).eval()
L = md.config.label2id; KEEP = ["Laughter", "Giggle", "Baby laughter", "Chuckle, chortle", "Child speech, kid speaking", "Babbling", "Female speech, woman speaking"]
for arg in sys.argv[1:]:
    p, sp = arg.split("@")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "wav", "-"], capture_output=True).stdout
    x, _ = sf.read(io.BytesIO(raw)); res = []
    for s in sp.split(","):
        a, b = map(float, s.split(":")); y = x[int(a * 16000):int(b * 16000)]; y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .05
        with torch.no_grad(): q = torch.sigmoid(md(**fe(y, sampling_rate=16000, return_tensors="pt")).logits[0]).numpy()
        top = ", ".join(f"{md.config.id2label[i]} {q[i]:.2f}" for i in np.argsort(q)[::-1][:3])
        keep = " ".join(f"{k.split(',')[0][:6]}={q[L[k]]:.2f}" for k in KEEP if k in L)
        res.append(f"  [{a:.2f}-{b:.2f}] {top} | {keep}")
    print(p); print("\n".join(res))
