"""English Whisper word times on the reference stem clips (offset = clip start in the reel)."""
import sys, json, mlx_whisper
for p, off in [(sys.argv[1], 95.0), (sys.argv[2], 127.0)]:
    tr = mlx_whisper.transcribe(p, language="en", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
    for sg in tr["segments"]:
        ws = sg.get("words", [])
        print(json.dumps({"text": sg["text"].strip(), "s": round(off + ws[0]["start"], 2), "e": round(off + ws[-1]["end"], 2),
                          "words": [(w["word"].strip(), round(off + w["start"], 2), round(off + w["end"], 2)) for w in ws]}))
