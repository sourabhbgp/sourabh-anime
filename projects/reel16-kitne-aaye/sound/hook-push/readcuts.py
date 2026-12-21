"""Read back the finished cuts (or in-scene checks), full and phone, two paddings. .venv-voice python readcuts.py files..."""
import sys, subprocess, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
bp = butter(4, [300, 3400], "band", fs=16000, output="sos"); z = lambda s: np.zeros(int(s*16000), np.float32)
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32); x = x/abs(x).max()*.5; out = []
    for y in (np.r_[z(.3), x, z(.4)], np.r_[z(.9), x, z(1)]):
        for q in (0, 1): out.append(mlx_whisper.transcribe((sosfiltfilt(bp, y) if q else y).astype(np.float32), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip())
    print(f.split("/")[-1], " || ".join(out), flush=True)
