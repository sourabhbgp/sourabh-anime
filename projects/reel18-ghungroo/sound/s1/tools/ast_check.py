"""AST top labels for file@start+dur."""
import sys,subprocess,numpy as np
from transformers import pipeline
c=pipeline("audio-classification",model="MIT/ast-finetuned-audioset-10-10-0.4593",device="cpu")
for a in sys.argv[1:]:
    f,s,d=a.split("@")[0],*a.split("@")[1].split("+")
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",s,"-t",d,"-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    x=x/(abs(x).max()+1e-9)*.5
    print(a,", ".join(f"{o['label']} {o['score']:.2f}" for o in c({"raw":x,"sampling_rate":16000},top_k=4)))
