"""Word timestamps (Whisper large-v3-turbo, mlx): first word start, last word end, so the spoken span is known
apart from the laugh and the trailing pause. Prints the first two words as escaped unicode (no Devanagari)."""
import json, sys
import mlx_whisper
for p in sys.argv[1:]:
    r = mlx_whisper.transcribe(p, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", word_timestamps=True)
    w = [x for s in r["segments"] for x in s.get("words", [])]
    print(json.dumps({"file": p, "start": round(w[0]["start"], 2), "end": round(w[-1]["end"], 2),
                      "span": round(w[-1]["end"] - w[0]["start"], 2), "n": len(w),
                      "first": [x["word"] for x in w[:2]], "words": [[x["word"], round(x["start"], 2), round(x["end"], 2)] for x in w]}))
