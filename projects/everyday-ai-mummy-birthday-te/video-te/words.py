"""Word onsets of a beat (Whisper large-v3-turbo word stamps) plus its loudness-envelope speech runs, as JSON.
Never prints Telugu script (his terminal garbles it): words go to the JSON file only; the terminal gets times and lengths.
Usage: .venv-voice/bin/python words.py <beat.wav> <out.json> [--lang te|en]"""
import json, subprocess, sys
import numpy as np
import mlx_whisper

wav, out = sys.argv[1], sys.argv[2]
lang = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "te"
r = mlx_whisper.transcribe(wav, language=lang, word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo-q4")
words = [{"w": w["word"].strip(), "start": round(w["start"], 3), "end": round(w["end"], 3)} for s in r["segments"] for w in s.get("words", [])]
sr = 16000
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, np.float32)
hop = sr // 100
db = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + hop] ** 2)) + 1e-9) for i in range(0, len(a) - hop, hop)])
on = db > db.max() - 35
runs, i = [], 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and (on[j] or (j + 15 < len(on) and on[j:j + 15].any())):  # gaps under 0.15 s join
            j += 1
        runs.append([round(i / 100, 2), round(j / 100, 2)]); i = j
    else:
        i += 1
json.dump({"wav": wav, "text": r["text"].strip(), "words": words, "runs": runs}, open(out, "w"), ensure_ascii=False, indent=1)
print(wav, "words", len(words), [(w["start"], w["end"], len(w["w"])) for w in words])
print("runs", runs)
