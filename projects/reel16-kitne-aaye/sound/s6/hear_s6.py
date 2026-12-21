"""Read the lines back in the mix, full and phone. hear_s6.py file"""
import sys, subprocess, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
X = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32); bp = butter(4, [300, 3800], "band", fs=16000, output="sos")
for s, e in ((0, 9.2), (0, 5.2), (5.6, 9.2), (9.2, 14.4), (11.2, 18.8), (14.4, 18.8), (18.9, 28.1)):
    for b in ("full", "phone"):
        x = X[int(s*16000):int(e*16000)]; x = sosfiltfilt(bp, x) if b == "phone" else x; print(s, e, b, mlx_whisper.transcribe(x.astype(np.float32), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip()[:120])
