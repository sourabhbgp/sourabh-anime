"""Every set of one take per line (v3 takes that pass words and are not all-creak). Set score = sum of the three line
scores (measure_v3.py, closeness to son.mp3) + pitch range across lines (st, line 2 by its first third, "Thank")
+ LU range / 2 + 2 per line over its slot (3.0 / 2.7 / 4.4 s) + 1 for each extra request mixed in + word penalty (wpen).
Writes s6v3/sets.jsonl (best first). Run from voice/s456."""
import json, itertools, numpy as np
M = {json.loads(l)["file"].split("/")[-1][:-4]: json.loads(l) for l in open("s6v3/measures.jsonl") if json.loads(l)["group"] == "v3"}
T = {json.loads(l)["file"][:-4]: json.loads(l)["thirds"] for l in open("s6v3/thirds.jsonl")}
W = {json.loads(l)["file"][:-4]: json.loads(l) for l in open("s6v3/words.jsonl")}
import numpy as np
SLOT = {"s6l1": 3.0, "s6l2": 2.7, "s6l3": 4.4}
ok = lambda k: M[k]["creak"] < 60
# words: 0 if large-v3 hears every word (turbo hallucinates on 1 s clips: "jhaal jhaal" on line 2), +1 if only large-v3
# misses nothing but turbo misses a word on lines 1/3, +3 if large-v3 misses a word
def wpen(k):
    if W[k]["v3"]["missing"]: return 3
    return 1 if W[k]["turbo"]["missing"] and not k.startswith("s6l2") else 0
out = []
L = {l: [k for k in M if k.startswith(l) and ok(k)] for l in SLOT}
for a, b, c in itertools.product(L["s6l1"], L["s6l2"], L["s6l3"]):
    p = [M[a]["f0_modal"], T[b][0], M[c]["f0_modal"]]; lu = [M[k]["lufs"] for k in (a, b, c)]
    rng = 12 * np.log2(max(p) / min(p)); over = sum(M[k]["span"] > SLOT[k[:4]] for k in (a, b, c))
    reqs = len({(k.split("-")[1] if k.split("-")[1] == "v3a" else k) for k in (a, b, c)})
    s = sum(M[k]["score"] for k in (a, b, c)) + rng + (max(lu) - min(lu)) / 2 + 2 * over + (reqs - 1) + sum(wpen(k) for k in (a, b, c))
    out.append({"set": [a, b, c], "pitch": p, "range_st": round(rng, 1), "lufs": lu, "lu_range": round(max(lu) - min(lu), 1),
                "over_slot": over, "requests": reqs, "word_pen": sum(wpen(k) for k in (a, b, c)), "score": round(s, 2)})
out.sort(key=lambda r: r["score"])
with open("s6v3/sets.jsonl", "w") as f:
    for r in out: f.write(json.dumps(r) + "\n")
print("passing:", L); [print(r) for r in out[:8]]
