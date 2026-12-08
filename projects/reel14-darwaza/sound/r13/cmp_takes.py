"""Compare the r13 candidate takes with the r12 lines: phrases (speech runs), length, F0. Writes sound/r13/takes-cmp.json.
Run from projects/reel14-darwaza."""
import json, os, sys
sys.path.insert(0, "sound/r13")
from f0_lines import f0_stats
from r13lib import *
v12 = rd("sound/r12/stems/voice.wav")
J = {l["line"]: l for l in json.load(open("sound/r12/reel-r12.json"))["lines"]}
OLD = {"s05": ("s5 mummy",), "s08": ("s8 m1", "s8 m2", "s8 m3"), "s09m": ("s9 mummy",), "s09b": ("s9 beta",), "s10": ("s10 mummy-aa-gaya",)}
out = {}
for k, keys in OLD.items():
    a, b = J[keys[0]]["at"] - 0.1, J[keys[-1]]["end"] + 0.1
    seg = v12[int(a * SR):int(b * SR)]
    ph = phrases(seg)
    out[k] = {"old": dict(at=a, phrases=[[round(p + a, 2), round(q + a, 2)] for p, q in ph], speech_s=round(ph[-1][1] - ph[0][0], 2),
                          f0=f0_stats(seg, SR))}
    for c in "abc":
        d = f"{V}beats/r13-{k}-{c}/"
        f = d + ("aged.wav" if k in ("s08", "s09m", "s10") else [n for n in __import__("os").listdir(d) if n.endswith(".wav")][0])
        x = rd(f); ph = phrases(x)
        out[k][c] = dict(file=f, phrases=ph, speech_s=round(ph[-1][1] - ph[0][0], 2), f0=f0_stats(x, SR),
                         heard=json.load(open(d + "heard.json")))
for k, v in out.items():
    print("==", k, "OLD", v["old"]["speech_s"], v["old"]["f0"], v["old"]["phrases"])
    for c in "abc":
        h = v[c]["heard"]; h = h[0] if isinstance(h, list) else h
        print("  ", c, v[c]["speech_s"], v[c]["f0"], v[c]["phrases"])
json.dump(out, open("sound/r13/takes-cmp.json", "w"), indent=1, ensure_ascii=False)
