"""Maa set check. Request compatibility: mean MFCC distance between two requests' takes of the SAME line (same words,
so the distance is voice/session, not content), averaged over lines 1, 2, 5. Then every combination of passing takes:
pitch range (st), loudness range (LU), line-1 brightness checks, and the worst request distance inside the set."""
import json, itertools, numpy as np
R = {json.loads(l)["file"][:-4]: json.loads(l) for l in open("qa-v2/measures.jsonl") if json.loads(l)["dir"] == "v2"}
reqs = ["scene-a", "scene-b", "maa-a", "maa-b", "maa-c", "maa-d", "maa-e", "maa-f"]
def dist(a, b): return float(np.linalg.norm(np.array(R[a]["mfcc"]) - np.array(R[b]["mfcc"])))
C = {}
print("request distance (same line, mean of lines 1/2/5)\n" + " " * 8 + "".join(r.rjust(8) for r in reqs))
for a in reqs:
    row = []
    for b in reqs:
        C[a, b] = np.mean([dist(f"{l}-{a}", f"{l}-{b}") for l in ("maa1", "maa2", "maa5")]); row.append(f"{C[a,b]:8.1f}")
    print(a.ljust(8) + "".join(row))
P1 = ["scene-a", "scene-b", "maa-c", "maa-d"]; P2 = ["scene-b", "maa-c", "maa-d", "maa-e", "maa-f"]; P5 = ["scene-a", "maa-a", "maa-e", "maa-f"]
out = []
for a, b, c in itertools.product(P1, P2, P5):
    t = [R[f"maa1-{a}"], R[f"maa2-{b}"], R[f"maa5-{c}"]]
    f = [x["f0"] for x in t]; L = [x["lufs"] for x in t]; sp = [x["spread"] for x in t]; ce = [x["centroid"] for x in t]
    pr = 12 * np.log2(max(f) / min(f)); lr = max(L) - min(L)
    bright = []
    if f[0] == max(f): bright.append("L1 highest pitch")
    if sp[0] == max(sp): bright.append("L1 widest spread")
    if L[0] - max(L[1:]) > 1: bright.append("L1 loudest by >1 LU")
    if ce[0] > 1.1 * max(ce[1:]): bright.append("L1 brightest timbre")
    td = max(C[a, b], C[b, c], C[a, c])
    ok = pr <= 1.5 and lr <= 2 and not bright
    out.append((ok, round(pr, 1), round(lr, 1), round(td, 1), a, b, c, f, L, sp, bright))
for o in sorted(out, key=lambda o: (not o[0], o[3] + 2 * o[1])):
    if o[0]: print("PASS", o[1:])
print("failing combos:", sum(not o[0] for o in out), "of", len(out))
