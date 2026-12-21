"""Each take read back: alone and padded, full and phone band. .venv-voice python readback.py names..."""
import sys, subprocess, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
from lines import *
bp = butter(4, [300, 3400], "band", fs=16000, output="sos"); z = lambda s: np.zeros(int(s*16000), np.float32)
for n in sys.argv[1:]:
    f, a, b = spec(n); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)[int(a*16000):int(b*16000)]; x = x/abs(x).max()*.5; out = []
    for l, y in (("a", np.r_[z(.3), x, z(.4)]), ("b", np.r_[z(.9), x, z(1)])):
        for q in ("full", "phone"): out.append(mlx_whisper.transcribe((sosfiltfilt(bp, y) if q == "phone" else y).astype(np.float32), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip())
    print(n, " || ".join(out), flush=True)
