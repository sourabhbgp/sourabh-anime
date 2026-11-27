"""Build one shot's drawings + seq.json from tracks of patches.

A track is a step function: [(t, patchname or None), ...]. At any time each track contributes its current patch;
the drawing = plate + the active patches (tracks in order, later on top). Drawings are composed once per unique
combination, named d01.png, d02.png ... in first-use order; seq.json lists changes only, each held >= 2 frames.
Lip sync: lips(words, map) turns measured word times + the voice-stem flap states into a mouth track."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import comp  # noqa: E402

EP = HERE.parent.parent
FPS = 30
T = json.load(open(EP / "audio/timing-A3.json"))
FLAP = json.load(open(HERE / "flap.json"))["states"]


def shot(sid):
    return next(s for s in T["shots"] if s["id"] == sid)


def words(beat_id):
    return next(b for b in T["beats"] if b["id"] == beat_id)["words"]


def lips(ws, m, o_words=(), lead=1, open_cap=None):
    """ws: word list; m: {'closed','slight','open','wide','o'} -> patch name (None = plate mouth).
    o_words: indexes of words whose open shapes are the round 'o'. Returns a track."""
    tr = []
    spans = []
    for i, w in enumerate(ws):
        spans.append((round(w["s"] * FPS) - lead, round(w["e"] * FPS) - lead, i))
    f0, f1 = spans[0][0] - 2, spans[-1][1] + 2
    for f in range(f0, f1 + 1):
        key = "closed"
        for a, b, i in spans:
            if a <= f < b:
                st = FLAP[f + lead - 1] if 0 <= f + lead - 1 < len(FLAP) else 0
                st = max(st, 1)  # inside a word the lips are never shut
                if open_cap is not None:
                    st = min(st, open_cap)
                key = {1: "slight", 2: "open", 3: "wide"}[st]
                if i in o_words and st >= 2:
                    key = "o"
        tr.append((f / FPS, m.get(key, m.get("open"))))
    return tr


def build(sid, plate, tracks, pdir):
    s = shot(sid)
    a, b = round(s["start"] * FPS), round(s["end"] * FPS)
    out = EP / "step2/shots" / sid
    combos, seq = {}, []
    for old in out.glob("d[0-9][0-9].png"):
        old.unlink()
    for f in range(a, b):
        t = max(f / FPS, s["start"])
        act = []
        for tr in tracks:
            cur = None
            for tt, p in tr:
                if tt <= t + 0.5 / FPS:
                    cur = p
            if cur:
                act += cur if isinstance(cur, list) else [cur]
        key = tuple(act)
        if not seq or seq[-1][1] != key:
            seq.append([f, key])
    # holds of 1 frame: merge into the previous drawing
    clean = []
    for i, (f, key) in enumerate(seq):
        nxt = seq[i + 1][0] if i + 1 < len(seq) else b
        if clean and nxt - f < 2:
            continue
        if clean and clean[-1][1] == key:
            continue
        clean.append([f, key])
    clean[0][0] = a
    entries = []
    for f, key in clean:
        if key not in combos:
            name = f"d{len(combos) + 1:02d}.png"
            combos[key] = name
            comp.compose(plate, [Path(pdir) / f"{p}.png" for p in key], out / name)
        entries.append({"img": combos[key], "from": round(max(f / FPS, s["start"]), 4)})
    entries[0]["from"] = s["start"]
    json.dump(entries, open(out / "seq.json", "w"), indent=1)
    legend = {v: list(k) or ["plate"] for k, v in combos.items()}
    json.dump(legend, open(out / "drawings.json", "w"), indent=1)
    print(sid, len(entries), "entries", len(combos), "drawings")
    return entries, legend
