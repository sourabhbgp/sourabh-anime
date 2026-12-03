"""Scene 6 sets: every line1+line2+line3 combination; pitch range (st) and loudness range (LU) across the three,
fit in the slots (line 1 <= 3.0 s, line 2 <= 2.7 s, line 3 <= 4.4 s), no word missed by both Whisper models,
no 0.5 s window under 20% voiced (whisper or creak sign; QA to tell which). Usage: python3 sets.py"""
import json, math, itertools
from pathlib import Path
d = Path(__file__).resolve().parents[1]
M = {j["file"]: j for j in map(json.loads, open(d / "measures.jsonl"))}
W = {j["file"]: j for j in map(json.loads, open(d / "words.jsonl"))}
SLOT = {"s6l1": 3.0, "s6l2": 2.7, "s6l3": 4.4}
def ok(f):
    m, w = M[f], W[f]; both = set(map(str, w["turbo"]["missing"])) & set(map(str, w["v3"]["missing"]))
    return m["span"] <= SLOT[f[:4]] and not both and (m["min_win"] or 0) >= 20
T = "abcde"
for combo in itertools.product(T, repeat=3):
    fs = [f"s6l{i+1}-{t}.mp3" for i, t in enumerate(combo)]
    p = [M[f]["f0"] for f in fs]; l = [M[f]["lufs"] for f in fs]
    pr = 12 * math.log2(max(p) / min(p)); lr = max(l) - min(l)
    flags = [f for f in fs if not ok(f)]
    same = len(set(combo)) == 1
    if same or (pr <= 1.5 and lr <= 2.0 and not flags):
        print(json.dumps({"set": "".join(combo), "same_request": same, "f0": p, "pitch_st": round(pr, 1), "lufs": l,
                          "lu": round(lr, 1), "fails": flags}))
