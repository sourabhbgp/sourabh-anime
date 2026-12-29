import sys,numpy as np
sys.argv=[sys.argv[0]]+sys.argv[1:]
import mlx_whisper
from hear import load
from scipy.signal import butter,sosfilt
for a in sys.argv[1:]:
    f,r=a.split("@");s,e=map(float,r.split("-"));x=load(f)[int(s*16000):int(e*16000)];y=sosfilt(butter(4,[450,6500],"band",fs=16000,output="sos"),x)
    y=np.r_[np.zeros(4800),y,np.zeros(8000)].astype(np.float32);print(a,"".join(q["text"] for q in mlx_whisper.transcribe(y,language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",temperature=0.)["segments"]))
