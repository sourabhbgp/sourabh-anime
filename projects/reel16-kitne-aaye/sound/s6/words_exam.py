import sys, mlx_whisper
for i in sys.argv[1:]:
    r = mlx_whisper.transcribe(f"takes/{i}.mp3", language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", word_timestamps=True, condition_on_previous_text=False, temperature=0.0)
    print(i, [(w["word"], round(float(w["start"]),2), round(float(w["end"]),2)) for s in r["segments"] for w in s["words"]])
