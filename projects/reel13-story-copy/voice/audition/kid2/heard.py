"""Whisper large-v3-turbo (mlx), Hindi: what each take says. Usage: .venv-voice/bin/python heard.py files..."""
import json, sys, subprocess
import mlx_whisper
for p in sys.argv[1:]:
    t = mlx_whisper.transcribe(p, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi")["text"].strip()
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
    print(json.dumps({"file": p, "dur": round(dur, 2), "heard": t}, ensure_ascii=False))
