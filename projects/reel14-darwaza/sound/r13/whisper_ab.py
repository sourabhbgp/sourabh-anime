"""r12 vs r13 on whole phrases (Whisper large-v3-turbo, hi): mix mono and phone + noise (-30 dBFS, 3 seeds).
Run from the repo root. Writes sound/r13/whisper-ab.json."""
import json
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import butter, sosfilt, resample_poly
SR = 48000; M = "mlx-community/whisper-large-v3-turbo"
R = "projects/reel14-darwaza/sound/"
mix = {v: sf.read(R + f"{v}/reel-{v}.wav")[0].mean(1) for v in ("r12", "r13")}
def bp(x): return sosfilt(butter(4, [300, 3400], "band", fs=SR, output="sos"), x)
def asr(x):
    y = resample_poly(x, 1, 3).astype(np.float32); y = y / (np.abs(y).max() + 1e-9) * 0.9
    return mlx_whisper.transcribe(y, path_or_hf_repo=M, language="hi", temperature=0.0, condition_on_previous_text=False)["text"].strip()
W0 = {"s3 L4a+L4b (cab leaving)": (31.9, 36.7), "s3 L1": (18.3, 21.1), "s7 Beta...?": (75.1, 76.4),
     "s8 Suno + Mera Beta nahi dikha + m3": (85.2, 89.6), "s8 boy": (89.6, 91.6), "s9 two minute": (94.3, 96.7),
     "s10 itna sa": (134.9, 139.5), "s5 Haan haan": (57.3, 62.5), "s9 Beta! School ki chhutti": (96.7, 99.5),
     "s10 Aa gaya": (117.1, 120.1)}
import sys
W = {k: v for k, v in W0.items() if len(sys.argv) < 2 or any(a in k for a in sys.argv[1:])}
out = {}
for k, (a, b) in W.items():
    out[k] = {}
    for v in ("r12", "r13"):
        m = mix[v][int(a * SR):int(b * SR)]; ph = bp(m); res = {"mono": asr(m)}
        for s in range(3):
            n = np.random.default_rng(s).normal(0, 1, len(ph)); n = bp(n) / np.sqrt(np.mean(bp(n) ** 2)) * 10 ** (-30 / 20)
            res[f"pn{s}"] = asr(ph + n)
        out[k][v] = res
    print("==", k); [print("  ", v, " | ".join(out[k][v].values())) for v in ("r12", "r13")]
if len(W) == len(W0):
    json.dump(out, open(R + "r13/whisper-ab.json", "w"), indent=1, ensure_ascii=False)
