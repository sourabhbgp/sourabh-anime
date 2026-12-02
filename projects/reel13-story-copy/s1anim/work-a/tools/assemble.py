#!/usr/bin/env python3
"""Agent A: write seq.json for shots 01, 03, 06 (fix round 2, v3). The drawings are written by
build01v3.py build (01), build03v3.py build (03, writes its own seq.json too) and build06v3.py (06)."""
import json
from pathlib import Path
W = Path(__file__).resolve().parents[1]; S = W.parent / "shots"; FPS = 30

def seq(shot, entries):
    entries = sorted(entries, key=lambda e: e[1])
    for (a, ta), (b, tb) in zip(entries, entries[1:]):
        assert round((tb - ta) * FPS) >= 2, (shot, a, ta, b, tb)
    for n, _ in entries:
        assert (S / shot / n).exists(), n
    json.dump([{"img": n, "from": round(t, 3)} for n, t in entries], open(S / shot / "seq.json", "w"), indent=1)
    print(shot, len(entries), "entries,", len({n for n, _ in entries}), "drawings")

seq("01", [tuple(e) for e in json.load(open(W / "01/v3/timeline.json"))])
seq("03", [(e["img"], e["from"]) for e in json.load(open(S / "03/seq.json"))])
seq("06", [tuple(e) for e in json.load(open(W / "06/v3/timeline.json"))])
