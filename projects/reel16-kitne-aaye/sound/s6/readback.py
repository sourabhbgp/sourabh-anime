"""Each cut line read back 6 ways (full and phone band, three paddings). .venv-voice/bin/python readback.py <part> <parts>"""
import sys, subprocess, numpy as np, mlx_whisper, collections
from scipy.signal import butter, sosfiltfilt
from cutlist import C
k, n = int(sys.argv[1]), int(sys.argv[2]); bp = butter(4, [300, 3800], "band", fs=16000, output="sos")
L = lambda t: (lambda x, c: x[int(c[0]*16000):int(c[1]*16000)])(np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"takes/{t}.mp3","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32), C[t])
def hear(x): return mlx_whisper.transcribe(x.astype(np.float32), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)["text"].strip()
z = lambda s: np.zeros(int(s*16000), np.float32); jobs = [(t, [L(t)]) for t in C]
jobs += [(f"SEQ kisne-1 + mum-{m} + {q}", [L("papa-kisne-1"), z(.3), L(m), z(.4), L(q)]) for m, q in (("mum-khud-1", "papa-khud-1"), ("mum-khud-1", "papa-khud-2"), ("mum-khud-1", "papa-khud-3"), ("mum-khud-3", "papa-khud-3"))]
for name, parts in jobs[k::n]:
    x = np.concatenate(parts); x = x / abs(x).max() * .5; r = {}
    for b in ("full", "phone"):
        y = x if b == "full" else sosfiltfilt(bp, x); r[b] = collections.Counter(hear(np.concatenate([z(p), y, z(q)])) for p, q in ((.1, .3), (.5, .5), (.9, 1.2)))
    print(name, "| full:", dict(r["full"]), "| phone:", dict(r["phone"]), flush=True)
