"""r14f: Whisper (large-v3-turbo, hi) on the new s9 line window of reel-r14f.wav (flight clock), mono and phone
(300-3400 Hz band + noise -30 dBFS, 3 seeds), as sound/r13/whisper_ab.py; the old line in reel-r13-flight.wav too."""
import json
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import butter, sosfilt, resample_poly
SR = 48000
def bp(x): return sosfilt(butter(4, [300, 3400], "band", fs=SR, output="sos"), x)
def asr(x):
    r = mlx_whisper.transcribe(resample_poly(x, 1, 3).astype(np.float32), path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                               language="hi", temperature=0.0, condition_on_previous_text=False)
    return r["text"].strip()
out = {}
for tag, f in (("r14f", "sound/r14/reel-r14f.wav"), ("r13_old", "sound/r13/reel-r13-flight.wav")):
    m = sf.read(f, always_2d=True)[0].mean(1)[int(98.15 * SR):int(100.80 * SR)]
    ph = bp(m); res = {"mono": asr(m)}
    for s in range(3):
        n = np.random.default_rng(s).normal(0, 1, len(ph)); n = bp(n) / np.sqrt(np.mean(bp(n) ** 2)) * 10 ** (-30 / 20)
        res[f"phone_seed{s}"] = asr(ph + n)
    out[tag] = res
json.dump(out, open("sound/r14/whisper-r14f.json", "w"), ensure_ascii=False, indent=1)
print("ok")
