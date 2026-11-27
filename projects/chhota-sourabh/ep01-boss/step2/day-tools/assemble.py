#!/usr/bin/env python3
"""Day agent: build each shot's drawings + seq.json from patches and layer timelines.
Usage: .venv-parler/bin/python assemble.py SHOT [SHOT...]
A shot config (SHOTS below) = plate + layers. A layer = {state: [patch files]} plus a timeline function
t -> state (None / "base" = plate pixels). Frames are sampled at 30 fps over the shot; each new layer combination
becomes one PNG; seq.json gets an entry whenever the picture changes."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import comp

EP = Path(__file__).resolve().parents[2]
WK = EP / "step2/day-work"
OUT = EP / "step2/shots"
T = json.load(open(EP / "audio/timing-A3.json"))
SHOT = {s["id"]: s for s in T["shots"]}
BEAT = {b["id"]: b for b in T["beats"]}
FPS = 30
LF = json.load(open(WK / "lipflap-voiceA.json"))["states"]


def a_time(t):  # A3 time -> A (voice stem) time
    return t if t < 6.2 else t + 1.41


def flap(t):
    f = int(round(a_time(t) * FPS))
    return LF[f] if 0 <= f < len(LF) else 0


def word_at(beat, t, pad=0.06):
    for w in BEAT[beat]["words"]:
        if w["s"] - pad <= t <= w["e"] + pad:
            return w
    return None


def mouth(beat, vowels, t):
    """vowels: list of open shapes per word (aa / o / ee), in word order. Closed outside words."""
    words = BEAT[beat]["words"]
    w = word_at(beat, t)
    st = flap(t)
    if w is None or st == 0:
        return "closed"
    v = vowels[words.index(w)]
    if st == 1:
        return "slight"
    if st == 3 and v != "o":
        return "aa"
    return v


def build(sid, plate, layers, timeline, prefix=None, plates=None):
    s = SHOT[sid]
    d = OUT / sid
    d.mkdir(parents=True, exist_ok=True)
    for old in d.glob("*.png"):
        old.unlink()
    seq, made, last = [], {}, None
    n0, n1 = int(round(s["start"] * FPS)), int(round(s["end"] * FPS))
    for f in range(n0, n1):
        t = f / FPS
        combo = timeline((n0 + 2 * ((f - n0) // 2)) / FPS)  # on twos
        pl = combo.pop("_plate", None)
        key = tuple(sorted((k, v) for k, v in combo.items() if v not in (None, "base")))
        if pl:
            key = (("plate", pl),) + key
        if key not in made:
            name = (prefix or sid) + ("_" + "_".join(f"{k}-{v}" for k, v in key) if key else "_base") + ".png"
            patches, base = [], plate
            for k, v in key:
                if k == "plate":
                    base = plates[v]
                    continue
                patches += layers[k][v]
            comp.frame(str(base), str(d / name), [str(p) for p in patches])
            made[key] = name
        if made[key] != last:
            seq.append({"img": made[key], "from": round(s["start"] if not seq else t, 3)})
            last = made[key]
    json.dump(seq, open(d / "seq.json", "w"), indent=1)
    # check minimum hold of 2 frames
    for a, b in zip(seq, seq[1:]):
        if b["from"] - a["from"] < 2 / FPS - 1e-3:
            print(f"  WARN {sid}: {a['img']} held < 2 frames at {a['from']}")
    print(f"{sid}: {len(made)} drawings, {len(seq)} swaps")
    return seq
