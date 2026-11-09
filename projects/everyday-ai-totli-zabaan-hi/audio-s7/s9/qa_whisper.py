"""Whisper (large-v3-turbo, hi) on a mix from t a to the end, plus phone-speaker and mono versions; and gaps inside phrases on a narrator stem.
Usage: qa_whisper.py mix.wav a [narrator_stem.wav]"""
import sys, json, subprocess, numpy as np, mlx_whisper
mix, a = sys.argv[1], float(sys.argv[2]); SR = 16000
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
for nm, af in [("mix", "pan=mono|c0=0.5*c0+0.5*c1"), ("phone", PH)]:
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", mix, "-af", af, "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()
    r = mlx_whisper.transcribe(y, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0, word_timestamps=True)
    w = [x for s in r["segments"] for x in s["words"]]
    print(nm, r["text"].strip(), "|", round(a + w[0]["start"], 2), "to", round(a + w[-1]["end"], 2))
