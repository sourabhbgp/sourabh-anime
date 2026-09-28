"""Pronunciation gate: Whisper (language hi) on each line of a take vs the script.

Usage: .venv-voice/bin/python check_hi.py lines/parler-rohit   ->  report.json in that folder
"""
import json, re, sys, difflib
from pathlib import Path
import mlx_whisper

d = Path(sys.argv[1])
meta = json.loads((d / "meta.json").read_text())
norm = lambda s: re.sub(r"[^\wऀ-ॿ]+", "", s.lower().replace("chatgpt", "चैटजीपीटी").replace("ai", "एआई"))
bad = 0
for m in meta:
    r = mlx_whisper.transcribe(str(d / f"{m['i']:02d}.wav"), language="hi",
                               path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
    m["heard"] = r["text"].strip()
    m["match"] = round(difflib.SequenceMatcher(None, norm(m["text"]), norm(m["heard"])).ratio(), 2)
    bad += m["match"] < 0.8
    print(m["i"], m["match"], m["sec"], flush=True)
(d / "report.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
print(f"{len(meta) - bad}/{len(meta)} lines match >= 0.8")
