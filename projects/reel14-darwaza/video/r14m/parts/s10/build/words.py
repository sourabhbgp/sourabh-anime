import json, sys, numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import resample_poly
x, sr = sf.read("projects/reel14-darwaza/sound/r14/stems-r14k-voice.wav")
if x.ndim > 1: x = x.mean(1)
T0, T1 = 119.3, 124.5
seg = x[int(T0 * sr):int(T1 * sr)]
y = resample_poly(seg, 16000, sr).astype(np.float32)
r = mlx_whisper.transcribe(y, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", temperature=0.0,
                           word_timestamps=True, condition_on_previous_text=False,
                           initial_prompt="Aur aap ghanti aise mat bajaya kijiye. Mujhe laga woh aa gaya.")
out = []
for s in r["segments"]:
    for w in s.get("words", []):
        out.append({"w": w["word"], "t0": round(T0 + w["start"], 3), "t1": round(T0 + w["end"], 3)})
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=0)
for i, o in enumerate(out):
    print(i, o["t0"], o["t1"], "frames", round(o["t0"] * 30, 1), round(o["t1"] * 30, 1), "ascii" if o["w"].isascii() else "non-ascii", len(o["w"]))
