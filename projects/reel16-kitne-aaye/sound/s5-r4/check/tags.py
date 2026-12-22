import subprocess, numpy as np, torch
from transformers import ASTFeatureExtractor as F, ASTForAudioClassification as M
n="MIT/ast-finetuned-audioset-10-10-0.4593"; f=F.from_pretrained(n); m=M.from_pretrained(n).eval()
for p,s,e in (("stems/fx-washing-up.wav",.5,2.6),("stems/fx-washing-up.wav",5.2,6.5),("stems/fx-thali.wav",2.3,3.8),("stems/fx-rustle.wav",5,5.8),("s5-r4-nomusic.wav",2.3,4.4),("s5-r4-nomusic.wav",4.4,7.6),("s5-r4-nomusic.wav",7.6,10.2)):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)[int(s*16000):int(e*16000)]
    with torch.no_grad(): y=torch.sigmoid(m(**f(x/max(abs(x).max(),1e-6)*.5,sampling_rate=16000,return_tensors="pt")).logits)[0].numpy()
    print(p,s,e,"|",", ".join("%s %.2f"%(m.config.id2label[int(i)],y[i]) for i in (-y).argsort()[:5]),flush=True)
