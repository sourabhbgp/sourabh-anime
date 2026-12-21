"""Takes read back with word times. ../../../../.venv-voice/bin/python hear.py names... -> takes/<n>.mp3.words.json"""
import sys, json, mlx_whisper
for n in sys.argv[1:]:
    p = f"takes/{n}.mp3"; r = mlx_whisper.transcribe(p, language="hi", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0.0)
    w = [[x["word"].strip(), round(float(x["start"]), 2), round(float(x["end"]), 2)] for s in r["segments"] for x in s["words"]]
    json.dump(w, open(p + ".words.json", "w"), ensure_ascii=False); print(n, " ".join(f"{a}[{b}-{c}]" for a, b, c in w), flush=True)
