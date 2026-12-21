"""Each papa-exam take read back: line alone and behind the scene's three lines, full and phone. .venv-voice python hear_exam.py n"""
import sys, subprocess, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
E = {1: (.05, 2.70), 2: (.10, 2.90), 3: (.26, 3.30), 4: (.31, 3.10), 5: (3.72, 6.38), 6: (2.48, 5.32)}; bp = butter(4, [300, 3800], "band", fs=16000, output="sos")
L = lambda f, a, b: np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"takes/{f}.mp3","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)[int(a*16000):int(b*16000)]
z = lambda s: np.zeros(int(s*16000), np.float32); pre = [L("papa-kisne-3", 1, 2.46), z(.3), L("mum-khud-3", 2.6, 4.2), z(.3), L("papa-khud-3", 2.12, 2.66), z(1.6)]
for i in map(int, sys.argv[1:]):
    x = L(f"papa-exam-{i}", *E[i]); x = x / abs(x).max() * .5
    for n, y in (("alone", np.r_[z(.3), x, z(.4)]), ("alone2", np.r_[z(.9), x, z(1)]), ("scene", np.concatenate(pre + [x, z(.6)]))):
        for b in ("full", "phone"):
            q = sosfiltfilt(bp, y) if b == "phone" else y; print(i, n, b, mlx_whisper.transcribe(q.astype(np.float32), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip(), flush=True)
