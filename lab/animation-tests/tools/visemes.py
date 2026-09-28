"""Mouth cues for a voice line, in Rhubarb's shape set (A-H, X), from two sources.

  eleven : ElevenLabs per-character timings (alignment.json) + a Hindi letter -> mouth table
  rhubarb: Rhubarb Lip Sync JSON (phonetic recognizer)

Both are cleaned the same way (silence closes the mouth, cues shorter than a frame merge) and
written as [{"t": start, "s": shape}] so one player renders either.

Usage: python3 visemes.py <voice-dir> <fps>   (reads line.wav, alignment.json, rhubarb.json)
"""
import json, sys, wave, array, math
from pathlib import Path

d = Path(sys.argv[1])
FPS = int(sys.argv[2]) if len(sys.argv) > 2 else 30

# Devanagari, as code points so no Hindi lands in the terminal.
LABIAL = set(range(0x092A, 0x092F))            # pa pha ba bha ma: lips closed
VA, LA, YA = 0x0935, 0x0932, 0x092F
CONS = set(range(0x0915, 0x093A)) | set(range(0x0958, 0x0960))
MATRA = {0x093E: "D", 0x093F: "B", 0x0940: "B", 0x0941: "F", 0x0942: "F", 0x0943: "B",
         0x0945: "C", 0x0947: "C", 0x0948: "C", 0x0949: "E", 0x094B: "E", 0x094C: "E"}
VOWEL = {0x0905: "C", 0x0906: "D", 0x0907: "B", 0x0908: "B", 0x0909: "F", 0x090A: "F",
         0x090F: "C", 0x0910: "C", 0x0911: "E", 0x0913: "E", 0x0914: "E"}
VIRAMA, NASAL = 0x094D, {0x0901, 0x0902, 0x093C}
LATIN = {**{c: "C" for c in "a"}, **{c: "B" for c in "eiy"}, **{c: "E" for c in "o"},
         **{c: "F" for c in "uw"}, **{c: "A" for c in "mbp"}, **{c: "G" for c in "fv"}, "l": "H"}


def cons_shape(cp):
    if cp in LABIAL:
        return "A"
    if cp == VA:
        return "G"
    if cp == LA:
        return "H"
    return "B"


def eleven_cues():
    al = json.loads((d / "alignment.json").read_text())["alignment"]
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    cues, depth = [], 0
    for i, ch in enumerate(chars):
        if ch == "[":
            depth += 1
        if depth:                                   # audio tag like [teasing]: not spoken
            if ch == "]":
                depth -= 1
            continue
        cp, s, e = ord(ch), st[i], en[i]
        nxt = ord(chars[i + 1]) if i + 1 < len(chars) else 32
        if cp in CONS:
            cues.append((s, cons_shape(cp)))
            # inherent short "a" when no vowel sign, virama or word end follows
            if nxt not in MATRA and nxt != VIRAMA and nxt not in NASAL and nxt in CONS:
                cues.append((s + 0.45 * (e - s), "C"))
        elif cp in MATRA:
            cues.append((s, MATRA[cp]))
        elif cp in VOWEL:
            cues.append((s, VOWEL[cp]))
        elif cp in NASAL or cp == VIRAMA:
            continue
        elif ch.lower() in LATIN:
            cues.append((s, LATIN[ch.lower()]))
        elif ch.isalpha():
            cues.append((s, "B"))
        else:                                       # space, punctuation
            cues.append((s, "X"))
    return cues


def rhubarb_cues():
    return [(m["start"], m["value"]) for m in json.loads((d / "rhubarb.json").read_text())["mouthCues"]]


def loudness():
    """RMS per frame (0..1 of the loudest frame), to close the mouth in silences."""
    w = wave.open(str(d / "line.wav"))
    sr, n = w.getframerate(), w.getnframes()
    a = array.array("h", w.readframes(n))
    hop = sr // FPS
    rms = [math.sqrt(sum(x * x for x in a[i:i + hop]) / max(1, len(a[i:i + hop]))) for i in range(0, len(a), hop)]
    top = max(rms) or 1
    return [r / top for r in rms], n / sr


def clean(cues, loud, dur):
    """Sample to frames, force X when silent, drop one-frame flickers."""
    cues = sorted(cues)
    frames, j, cur = [], 0, "X"
    for f in range(int(dur * FPS) + 1):
        t = f / FPS
        while j < len(cues) and cues[j][0] <= t + 1e-6:
            cur = cues[j][1]
            j += 1
        quiet = f >= len(loud) or loud[f] < 0.06
        frames.append("X" if quiet else ("B" if cur == "X" else cur))
    for f in range(1, len(frames) - 1):             # A B A -> A A A
        if frames[f - 1] == frames[f + 1] != frames[f]:
            frames[f] = frames[f - 1]
    out = []
    for f, s in enumerate(frames):
        if not out or out[-1]["s"] != s:
            out.append({"t": round(f / FPS, 4), "s": s})
    return out


def hybrid(cues, loud, dur):
    """Loudness sets how far the mouth opens; the viseme sets the shape. Held on twos."""
    cues = sorted(cues)
    sm, prev = [], 0.0
    for x in loud:                                  # fast attack, slower release
        prev = x if x > prev else prev * 0.55 + x * 0.45
        sm.append(prev)
    frames, j, cur = [], 0, "X"
    n = int(dur * FPS) + 1
    for f in range(n):
        t = f / FPS
        while j < len(cues) and cues[j][0] <= t + 1e-6:
            cur = cues[j][1]
            j += 1
        L = sm[f] if f < len(sm) else 0
        lvl = 0 if L < 0.08 else 1 if L < 0.22 else 2 if L < 0.42 else 3 if L < 0.65 else 4
        if lvl == 0 or cur == "A":
            s = "A" if lvl else "X"
        elif cur in "EF":
            s = "R" + str(min(3, max(1, lvl - (1 if cur == "F" else 0))))
        else:
            if cur == "D":
                lvl = min(4, lvl + 1)
            if cur in "BG":
                lvl = min(lvl, 2)
            s = "W" + str(lvl)
        frames.append(s)
    for f in range(1, n, 2):                        # on twos: hold each shape two frames
        frames[f] = frames[f - 1]
    out = []
    for f, s in enumerate(frames):
        if not out or out[-1]["s"] != s:
            out.append({"t": round(f / FPS, 4), "s": s})
    return out


loud, dur = loudness()
for name, fn in (("eleven", eleven_cues), ("rhubarb", rhubarb_cues)):
    h = hybrid(fn(), loud, dur)
    (d / f"cues-{name}-hybrid.json").write_text(json.dumps(h))
    print(name + "-hybrid", len(h), "changes")
    cues = clean(fn(), loud, dur)
    (d / f"cues-{name}.json").write_text(json.dumps(cues))
    counts = {}
    for c in cues:
        counts[c["s"]] = counts.get(c["s"], 0) + 1
    print(name, len(cues), "changes", dict(sorted(counts.items())))
