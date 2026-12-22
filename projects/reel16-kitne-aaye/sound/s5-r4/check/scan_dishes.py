"""Which stretch of fs-569388 is heard as dishes, processed as in the mix. scan_dishes.py <length>"""
import sys, subprocess, numpy as np, torch
from scipy.signal import butter, sosfilt
from transformers import ASTFeatureExtractor as F, ASTForAudioClassification as M
torch.set_num_threads(3); n="MIT/ast-finetuned-audioset-10-10-0.4593"; f=F.from_pretrained(n); m=M.from_pretrained(n).eval(); L=float(sys.argv[1]); SR=16000
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","../s5/src/fs-569388.mp3","-t","60","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
b=lambda x,lo,hi:sosfilt(butter(2,hi,"low",fs=SR,output="sos"),sosfilt(butter(2,lo,"high",fs=SR,output="sos"),x)); x=b(x,300,3200); ids={v:int(k) for k,v in m.config.id2label.items()}; W=[]; P=[]
for a in np.arange(0,60-L,.35):
    y=x[int(a*SR):int((a+L)*SR)].copy(); e=np.sqrt(np.convolve(y**2,np.ones(320)/320,"same"))+1e-6; y=y*(e/e.max())**(-.55); y[:480]*=np.linspace(0,1,480); y[-1600:]*=np.linspace(1,0,1600); W.append(a); P.append(np.pad(y/abs(y).max()*.5,(3000,6000)))
R=[]
for i in range(0,len(P),16):
    with torch.no_grad(): R.append(torch.sigmoid(m(**f([p.astype(np.float32) for p in P[i:i+16]],sampling_rate=SR,return_tensors="pt")).logits).numpy())
R=np.concatenate(R); s=R[:,ids["Dishes, pots, and pans"]]+R[:,ids["Cutlery, silverware"]]
for i in (-s).argsort()[:14]:
    y=x[int(W[i]*SR):int((W[i]+L)*SR)]; e=[20*np.log10(np.sqrt(np.mean(y[k:k+800]**2))+1e-9) for k in range(0,len(y)-799,800)]; print("%.2f %.2f"%(W[i],s[i]),"top:",m.config.id2label[int(R[i].argmax())],"| 50 ms:"," ".join("%.0f"%v for v in e))
