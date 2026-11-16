"""Cut the chosen Scene 3 lines out of their takes (picks and why: takes/README.md). Run from audio/S3."""
import subprocess, numpy as np
from pathlib import Path
SR = 48000
def load(p, a, b):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).copy()
def write(p, x):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","pcm_s24le",str(p)],input=x.astype(np.float32).tobytes(),check=True)
CUTS = {  # name: take, from, to, fade in, fade out (s)
    "01-mummy": ("takes/food-2.mp3", 0.00, 1.56, 0.01, 0.10),
    "02-him": ("takes/food-2.mp3", 1.60, 3.30, 0.03, 0.15),
    "03-girl-msg": ("takes/msg-1.mp3", 0.45, 3.70, 0.03, 0.004),   # v2 (option A): "Sun na... main aaj na, soch rahi th-": stopped inside "thi" (3.64 to 3.88): a 4 ms cut (the tap)
    "04-frienda": ("takes/frienda-2.mp3", 0.00, 3.50, 0.01, 0.15),
}
for k, (p, a, b, fi, fo) in CUTS.items():
    x = load(p, a, b)
    ni, no = int(fi*SR), int(fo*SR)
    x[:ni] *= np.linspace(0, 1, ni); x[-no:] *= np.linspace(1, 0, no)
    write(Path("voice") / f"{k}.wav", x)
    e = 20*np.log10(np.sqrt(np.mean(x[:2400]**2))+1e-9), 20*np.log10(np.sqrt(np.mean(x[-2400:]**2))+1e-9)
    print(k, round(len(x)/SR, 2), "s, edge rms dB", [round(v, 1) for v in e])
