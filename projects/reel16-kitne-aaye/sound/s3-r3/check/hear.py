import subprocess, sys, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
bp=butter(4,[300,3400],"band",fs=16000,output="sos")
for f,S in ((sys.argv[1],((0,14.2),(1.2,3.2),(4.0,8.4),(8.2,12.0))),(sys.argv[2],((0,10),(4.7,9.8),(6.6,8.35),(10,16.7)))):
    X=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    for a,b in S:
        for ph in (0,1):
            x=X[int(a*16000):int(b*16000)]; x=np.r_[np.zeros(4800),x/abs(x).max()*.5,np.zeros(6400)]; x=sosfiltfilt(bp,x) if ph else x; print(f.split("/")[-1],a,b,"phone" if ph else "full ",mlx_whisper.transcribe(x.astype(np.float32),language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",condition_on_previous_text=False,temperature=0.0)["text"].strip()[:170],flush=True)
