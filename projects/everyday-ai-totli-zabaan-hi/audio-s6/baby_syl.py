"""Whisper (hi, babble prompt) on 3 s windows (hop 1.5 s) of a recording; prints the syllables heard, ITRANS. Usage: baby_syl.py f.wav [a b]"""
import sys, subprocess, numpy as np, mlx_whisper
from indic_transliteration import sanscript as S
p = sys.argv[1]; a0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0; b0 = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
for t in np.arange(a0, min(b0, len(x) / 16000 - 1), 1.5):
    y = x[int(t * 16000):int((t + 3) * 16000)]
    if np.sqrt((y ** 2).mean()) < 0.003: continue
    r = mlx_whisper.transcribe(y / (np.abs(y).max() + 1e-9) * 0.5, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", initial_prompt="बा बा, बै बै, दा दा, आ, अ", condition_on_previous_text=False, temperature=0)
    print(f"{t:6.1f} {S.transliterate(r['text'].strip(), S.DEVANAGARI, S.ITRANS)[:90]}")
