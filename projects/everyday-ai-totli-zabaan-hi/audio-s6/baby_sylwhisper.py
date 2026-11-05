"""Whisper (hi, no prompt) on each syllable of <f>.syl.json, padded 0.3 s; adds 'heard' to the JSON. Usage: baby_sylwhisper.py f.wav"""
import sys, json, subprocess, numpy as np, mlx_whisper
from indic_transliteration import sanscript as S
p = sys.argv[1]; J = p.rsplit(".", 1)[0] + ".syl.json"; syl = json.load(open(J)); SR = 16000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
for d in syl:
    y = x[int((d["s"] - 0.03) * SR):int((d["e"] + 0.03) * SR)]; y = np.concatenate([np.zeros(4800), y / (np.abs(y).max() + 1e-9) * 0.5, np.zeros(4800)]).astype(np.float32)
    r = mlx_whisper.transcribe(y, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0)
    d["heard"] = S.transliterate(r["text"].strip(), S.DEVANAGARI, S.ITRANS)[:30]
json.dump(syl, open(J, "w"), indent=0)
