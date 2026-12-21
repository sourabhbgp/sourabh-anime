"""Words of the crying takes: whole file, full and phone, 2 paddings each. readmum.py file ..."""
import sys, subprocess, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
bp = butter(4, [300, 3800], "band", fs=16000, output="sos"); z = lambda s: np.zeros(int(s*16000), np.float32)
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32); x = x/abs(x).max()*.5; r = []
    for y in (x, sosfiltfilt(bp, x)):
        for q in (.2, .8): r.append(mlx_whisper.transcribe(np.concatenate([z(q), y, z(q)]).astype(np.float32), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip()[:90])
    print(p.split("/")[-1], " || ".join(r), flush=True)
