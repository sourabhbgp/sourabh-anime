"""Whisper (large-v3-turbo, hi) on each file: words with times, plus silences (-40 dB, 0.12 s). Usage: heard.py f.wav|mp3 ..."""
import sys, re, subprocess, mlx_whisper
from indic_transliteration import sanscript as S
for p in sys.argv[1:]:
    tr = mlx_whisper.transcribe(p, language="hi", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False)
    ws = [(w["word"].strip(), w["start"], w["end"]) for s in tr["segments"] for w in s.get("words", [])]
    sil = re.findall(r"silence_(start|end): ([\d.]+)", subprocess.run(["ffmpeg", "-i", p, "-af", "silencedetect=n=-40dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr)
    print("==", p)
    print("  heard:", " ".join(f"{S.transliterate(w, S.DEVANAGARI, S.ITRANS)}@{a:.2f}-{b:.2f}" for w, a, b in ws))
    print("  sil:", " ".join(f"{k[0]}{float(t):.2f}" for k, t in sil))
