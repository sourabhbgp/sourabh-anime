"""AST AudioSet check for unwanted sounds (dog, traffic, vehicle, laugh, whisper) in 4 s windows. Usage: ast_check.py file [a b]"""
import sys, io, subprocess, numpy as np, soundfile as sf, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"; fe = ASTFeatureExtractor.from_pretrained(M); md = ASTForAudioClassification.from_pretrained(M).eval(); L = md.config.label2id
BAD = ["Dog", "Bark", "Yip", "Bow-wow", "Vehicle", "Car", "Traffic noise, roadway noise", "Motorcycle", "Vehicle horn, car horn, honking", "Truck", "Engine", "Laughter", "Whispering", "Rooster, cock-a-doodle-doo", "Crow"]
p = sys.argv[1]; raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "wav", "-"], capture_output=True).stdout
x, _ = sf.read(io.BytesIO(raw)); a = float(sys.argv[2]) if len(sys.argv) > 2 else 0; b = float(sys.argv[3]) if len(sys.argv) > 3 else len(x) / 16000
worst = {}
t = a; W_ = float(sys.argv[5]) if len(sys.argv) > 5 else 4
while t + 1 < b:
    y = x[int(t * 16000):int(min(t + W_, b) * 16000)]; y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .05
    with torch.no_grad(): q = torch.sigmoid(md(**fe(y, sampling_rate=16000, return_tensors="pt")).logits[0]).numpy()
    top = ", ".join(f"{md.config.id2label[i]} {q[i]:.2f}" for i in np.argsort(q)[::-1][:3])
    bad = {k: float(q[L[k]]) for k in BAD if k in L}; kb = max(bad, key=bad.get)
    for k, v in bad.items(): worst[k] = max(worst.get(k, 0), v)
    print(f"[{t:5.1f}-{min(t+4,b):5.1f}] {top} | max bad {kb} {bad[kb]:.2f}"); t += float(sys.argv[4]) if len(sys.argv) > 4 else 2
print("worst:", {k: round(v, 2) for k, v in sorted(worst.items(), key=lambda kv: -kv[1])[:6]})
