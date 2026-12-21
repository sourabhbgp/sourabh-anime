"""Mummy's option line read back INSIDE the mixes. readmix.py part parts label=file ..."""
import sys, subprocess, numpy as np, mlx_whisper, collections
from scipy.signal import butter, sosfiltfilt
k, n = int(sys.argv[1]), int(sys.argv[2]); bp = butter(4, [300, 3800], "band", fs=16000, output="sos")
for a in sys.argv[3:][k::n]:
    l, p = a.split("=", 1); X = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)
    for b in ("full", "phone"):
        r = collections.Counter()
        for s, e in ((7.0, 9.35), (7.2, 9.4), (6.6, 9.3), (6.9, 13.1), (5.0, 11.0)):
            x = X[int(s*16000):int(e*16000)]; x = sosfiltfilt(bp, x) if b == "phone" else x
            r[mlx_whisper.transcribe(x.astype(np.float32), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip()] += 1
        print(l, b, dict(r), flush=True)
