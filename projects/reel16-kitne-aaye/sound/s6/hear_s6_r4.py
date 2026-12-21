"""The words in the finished mix, full and phone. .venv-voice python hear_s6_r4.py"""
import subprocess, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
X = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","s6-r4.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32); bp = butter(4, [300, 3800], "band", fs=16000, output="sos")
for s, e in ((0, 10), (0, 6), (2.7, 9.9), (6.3, 10), (6.3, 13.6), (10, 14.4)):
    for b in ("full", "phone"):
        x = X[int(s*16000):int(e*16000)]; x = sosfiltfilt(bp, x) if b == "phone" else x; print(s, e, b, mlx_whisper.transcribe(x.astype(np.float32), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip()[:140])
