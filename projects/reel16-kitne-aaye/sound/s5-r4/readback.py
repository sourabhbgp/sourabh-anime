"""Words read back from the mixes, full and phone band (300 to 3800 Hz, mono). ../../../../.venv-voice/bin/python readback.py"""
import subprocess, numpy as np, mlx_whisper
from scipy.signal import butter, sosfiltfilt
bp = butter(4, [300, 3800], "band", fs=16000, output="sos")
for f, a, b in (("s5-r4.wav", 0, 4.5), ("s5-r4.wav", 0, 1.5), ("s5-r4.wav", 1.45, 2.42), ("s5-r4.wav", 12.6, 18.4), ("s4end-s5-s6.wav", 0, 12), ("s4end-s5-s6.wav", 18, 36.4), ("../s6-r7/s6-r7.wav", .5, 10)):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    for n, y in (("full", x), ("phone", sosfiltfilt(bp, x))):
        y = np.concatenate([np.zeros(6000), y, np.zeros(8000)]).astype(np.float32); print(f, a, b, n, "|", mlx_whisper.transcribe(y, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip(), flush=True)
