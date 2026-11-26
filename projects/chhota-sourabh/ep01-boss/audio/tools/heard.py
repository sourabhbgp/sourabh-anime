"""heard.txt for a version: per beat, script line vs what Whisper hears in the beat wav alone,
match ratio, and edge levels (first/last 40 ms, dBFS; quiet = under -45).
Usage: .venv-voice/bin/python heard.py <version dir A|B> <script-hi.txt> <script-roman.txt>"""
import sys, re, json, difflib, unicodedata
import numpy as np, soundfile as sf, mlx_whisper
from pathlib import Path
vd = Path(sys.argv[1]); hi = Path(sys.argv[2]).read_text().splitlines(); ro = Path(sys.argv[3]).read_text().splitlines()
pat = re.compile(r"\[(?:[A-Z]+, )?\w+, \w+\] (.+)")
strip = lambda t: re.sub(r"\[[^\]]*\]\s*", "", t).strip()
lh = [strip(m.group(1)) for l in hi if (m := pat.match(l.strip()))]
lr = [strip(m.group(1)) for l in ro if (m := pat.match(l.strip()))]
bare = lambda t: "".join(c for c in t.lower() if unicodedata.category(c)[0] not in "PSZ")
t = json.load(open(vd / "media/voice/timing.json"))
out = []
for k, b in enumerate(t["beats"]):
    if b["id"].startswith("zz"): continue
    w = vd / "media/voice" / f"{b['id']}.wav"
    x, sr = sf.read(w); n = int(0.04 * sr)
    db = lambda s: 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-9)
    tr = mlx_whisper.transcribe(str(w), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
    got = tr["text"].strip(); r = difflib.SequenceMatcher(None, bare(lh[k]), bare(got)).ratio()
    head, tail = db(x[:n]), db(x[-n:])
    flag = "" if r >= 0.8 and head < -45 and tail < -45 else "  CHECK"
    out.append(f"{b['id']}  ({b.get('speaker')})  match {r:.2f}  edges {head:.0f}/{tail:.0f} dB{flag}\n  script: {lh[k]}\n  roman:  {lr[k]}\n  heard:  {got}\n")
(vd / "heard.txt").write_text("\n".join(out))
print("\n".join(l.splitlines()[0] for l in out))
