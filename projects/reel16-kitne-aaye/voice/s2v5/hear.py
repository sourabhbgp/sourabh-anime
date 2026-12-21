"""Transcribe takes with word times: .venv-voice/bin/python hear.py <files...> -> <file>.words.json"""
import sys, json, mlx_whisper
for p in sys.argv[1:]:
    r = mlx_whisper.transcribe(p, language="hi", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False)
    w = [[x["word"].strip(), round(float(x["start"]), 2), round(float(x["end"]), 2)] for s in r["segments"] for x in s["words"]]
    json.dump(w, open(p + ".words.json", "w"), ensure_ascii=False); print(p.split("/")[-1], " ".join(f"{a}[{b}-{c}]" for a, b, c in w))
