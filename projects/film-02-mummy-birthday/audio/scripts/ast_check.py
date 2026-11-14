#!/usr/bin/env python3
"""AST classifier (MIT/ast-finetuned-audioset-10-10-0.4593) on every new recording as it is cut in cues.py
(reel-sound rule: keep a new SFX only if its top labels match). Writes build/AST.md."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import cues as C
from transformers import pipeline
clf = pipeline("audio-classification", model="MIT/ast-finetuned-audioset-10-10-0.4593", device="cpu")
rows, seen = [], set()
items = [(f, s0, sd, note) for t, f, s0, sd, lvl, ch, note in C.FOLEY] + [(f, s0, min(8.0, t1 - t0), note) for _, f, s0, t0, t1, *_r, note in C.BEDS]
for f, s0, sd, note in items:
    if not ("/freesound/" in f) or (f, s0) in seen:
        continue
    seen.add((f, s0))
    x = decode(f, start=s0 if s0 else None, dur=sd).mean(axis=1)
    x16 = x[::3].astype(np.float32)   # 48k -> 16k
    out = clf({"raw": x16, "sampling_rate": 16000}, top_k=3)
    rows.append(f"| {os.path.basename(f)} @ {s0} | {note[:60]} | " + ", ".join(f"{o['label']} {o['score']:.2f}" for o in out) + " |")
open(os.path.join(AUDIO, "build/AST.md"), "w").write("| file @ start | used for | top 3 labels |\n|---|---|---|\n" + "\n".join(rows) + "\n")
print("\n".join(rows))
