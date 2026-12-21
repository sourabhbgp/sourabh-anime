"""AST labels: .venv-voice/bin/python ast.py file[:start:end] ..."""
import sys,subprocess,numpy as np,torch
from transformers import ASTFeatureExtractor as F, ASTForAudioClassification as M
n="MIT/ast-finetuned-audioset-10-10-0.4593"; f=F.from_pretrained(n); m=M.from_pretrained(n).eval()
for a in sys.argv[1:]:
    p,*r=a.split(":"); x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    if r: x=x[int(float(r[0])*16000):int(float(r[1])*16000)]
    with torch.no_grad(): s=torch.sigmoid(m(**f(x/max(abs(x).max(),1e-6)*.5,sampling_rate=16000,return_tensors="pt")).logits)[0]
    t=s.topk(5); print(a," ".join(f"{m.config.id2label[int(i)]} {v:.2f};" for v,i in zip(t.values,t.indices)))
