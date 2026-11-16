"""Word times in the voice-message takes (romanized roughly for the terminal), plus AST label of the first second."""
import mlx_whisper, json
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
for k in (1, 2, 3):
    r = mlx_whisper.transcribe(f"msg-{k}.mp3", language="hi", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
    ws = [(round(w["start"], 2), round(w["end"], 2), transliterate(w["word"].strip(), sanscript.DEVANAGARI, sanscript.ITRANS)) for s in r["segments"] for w in s["words"]]
    print(k, ws)
