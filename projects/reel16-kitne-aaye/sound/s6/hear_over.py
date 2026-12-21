"""Each papa-over take read back, whole and from the question on, full and phone. .venv-voice python hear_over.py"""
import subprocess, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
bp = butter(4, [300, 3800], "band", fs=16000, output="sos"); z=lambda s: np.zeros(int(s*16000),np.float32)
Q={1:2.05,2:2.05,3:2.1,4:2.1,5:2.15,6:2.3,7:2.05,8:2.05}
for i in range(1,9):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"takes/papa-over-{i}.mp3","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32); x=x/abs(x).max()*.5
    for n,y in (("whole",x),("question",x[int(Q[i]*16000):])):
        for b in ("full","phone"):
            q=np.r_[z(.4),y,z(.6)]; q=sosfiltfilt(bp,q) if b=="phone" else q; print(i,n,b,mlx_whisper.transcribe(q.astype(np.float32),language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",condition_on_previous_text=False,temperature=0.0)["text"].strip(),flush=True)
