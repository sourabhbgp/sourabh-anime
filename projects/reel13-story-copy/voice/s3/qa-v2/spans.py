"""Word times (whisper-large-v3, padded 0.4 s, times shifted back) for each take -> JSON lines. Usage: spans.py out files..."""
import json, sys, subprocess, tempfile, os
import mlx_whisper
out = open(sys.argv[1], "w")
for p in sys.argv[2:]:
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", "adelay=400:all=1,apad=pad_dur=0.4", "-ar", "16000", "-ac", "1", tmp], check=True)
    tr = mlx_whisper.transcribe(tmp, language="hi", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", temperature=0.0)
    ws = [[w["word"].strip(), round(max(0, w["start"] - .4), 2), round(max(0, w["end"] - .4), 2)] for sg in tr["segments"] for w in sg.get("words", [])]
    os.unlink(tmp); out.write(json.dumps({"path": p, "words": ws}, ensure_ascii=False) + "\n"); out.flush()
