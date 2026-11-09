#!/usr/bin/env python3
"""S4-L2 = S4-L1 (cues-S4L1.json, built by build_cues_S4L1.py) with one change for the new, smaller cry close (creator 2026-11-09):
the sob at 26.0 is now the smallest sob take (sob-4, 0.29 s) at -20 instead of sob-2 at -13, a catch of breath, not a sob.
Run: .venv-voice/bin/python .../build_cues_S4L2.py && .venv-voice/bin/python .../mix_s4l.py cues-S4L2.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, "cues-S4L1.json")))
for h in c["hits"]:
    if h["id"] == "sob1": h.update(file="media/voice/s4/picks/mummy-s4-sob-4.wav", level=-20, what="a small catch of breath as she breaks (soft, not a sob)")
c["version"] = "S4-L2"; c["_note"] = "Built by audio-s4-light/build_cues_S4L2.py from cues-S4L1.json; never edit by hand."
json.dump(c, open(os.path.join(HERE, "cues-S4L2.json"), "w"), indent=1)
