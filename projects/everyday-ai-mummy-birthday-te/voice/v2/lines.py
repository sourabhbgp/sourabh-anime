#!/usr/bin/env python3
"""Cut each candidate line from its take, Whisper it (te) and print prosody. Usage: lines.py id:take:a:b ..."""
import sys, subprocess, os, mlx_whisper
sys.path.insert(0, os.path.dirname(__file__)); from prosody import stats, load
os.makedirs("cuts", exist_ok=True)
for spec in sys.argv[1:]:
    i, tk, a, b = spec.split(":"); o = f"cuts/{i}-{tk}.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"takes/{tk}.mp3", "-af", f"atrim={a}:{b}", o], check=True)
    t = mlx_whisper.transcribe(o, language="te", path_or_hf_repo="mlx-community/whisper-large-v3-turbo-q4")["text"].strip()
    print(f"{i} {tk:5} {stats(load(o))} | {t}")
