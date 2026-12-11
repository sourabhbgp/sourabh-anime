#!/usr/bin/env python3
"""Mouth charts from the Telugu voice: one shape per frame. C closed, S slight, E, A open, O round (a shape a shot's
drawings lack falls back). Alignment = align.py per phrase; picture runs LEAD s ahead of the sound.
  chart.py            writes video/charts.json and video/phones.json; hand edits in video/edits.json win."""
import json, subprocess
import numpy as np
import te, align
from shots import SETS
from lines import LINES, LEAD

VOICE = te.TE / "audio/te-voice.wav"
SR = 48000


def load():
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(VOICE), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32)


def env(x, hop=480, win=1440):
    n = len(x) // hop
    c = np.concatenate([[0], np.cumsum(x.astype(np.float64) ** 2)])
    a = np.clip(np.arange(n) * hop + hop // 2 - win // 2, 0, len(x)); b = np.clip(a + win, 0, len(x))
    return 10 * np.log10((c[b] - c[a]) / np.maximum(b - a, 1) + 1e-12)     # dB, 10 ms


OPEN = {"aa": "A", "a": "a", "ai": "A", "ae": "A", "au": "A", "e": "E", "ee": "E", "i": "E", "ii": "E",
        "o": "O", "oo": "O", "u": "O", "uu": "O"}
LIPS = {"m", "b", "p", "bh", "ph"}


def shape_of(snd, cls, lv):
    """lv = mean level of the sound in dB against the line's loud level"""
    if cls == "P":
        return "C"
    if snd in LIPS:
        return "C"
    if cls == "V":
        o = OPEN[snd]
        if o == "a":
            return "A" if lv > -7 else "E"
        if o == "A":
            return "A" if lv > -16 else "S"
        return o if lv > -20 else "S"
    if snd in ("v", "w", "f"):
        return "S"
    return "S"


def fallback(fc, s):
    if s in fc:
        return s
    return {"O": "E", "E": "S", "A": "S", "S": "E", "B": "A", "N": "E"}.get(s, "C")


def runs(fr):
    out = []
    for f in sorted(fr):
        if out and fr[f] == out[-1][2] and out[-1][1] == f:
            out[-1][1] = f + 1
        else:
            out.append([f, f + 1, fr[f]])
    return out


RANK = {"C": 0, "S": 1, "O": 2, "E": 2, "A": 3}


SMALL = {"s4-61"}                 # the crying mouths stay small: A only on long or loud aa
NEAR = {("A", "E"): .25, ("E", "A"): .25, ("E", "S"): .35, ("S", "E"): .35, ("O", "S"): .25, ("S", "O"): .25, ("O", "E"): .15}


def weight(shot, snd, cls, lv, dur):
    """(shape, weight) this sound asks for"""
    if cls == "P":
        return ("C", 1.0) if dur >= 0.10 else ("S", 0.8)
    if snd in LIPS:
        return "C", 2.6
    if cls == "V":
        o = OPEN[snd]
        if o == "a":
            o = "A" if lv > (-4 if shot in SMALL else -6) else "E"
            if dur >= 0.13 and shot not in SMALL and lv > -10:
                o = "A"
        if o == "A" and lv < -17:
            o = "E"
        if snd in ("u", "uu") and shot == "s3-03":
            o = "E"                         # her round mouth is as wide as her aa: only for o
        if lv < -22:
            o = "S"
        return o, 1.25
    return "S", 1.5


def viterbi(sc, shapes, mn=2):
    """per-frame scores -> shapes, every run at least mn frames"""
    n = len(sc)
    best = [{(s, 1): (sc[0][s], None) for s in shapes}]
    for f in range(1, n):
        cur = {}
        for (s, r), (v, _) in best[-1].items():
            k = (s, min(r + 1, mn))
            w = v + sc[f][s]
            if k not in cur or w > cur[k][0]:
                cur[k] = (w, (s, r))
            if r >= mn:
                for q in shapes:
                    if q != s:
                        w = v + sc[f][q] - 0.12
                        if (q, 1) not in cur or w > cur[(q, 1)][0]:
                            cur[(q, 1)] = (w, (s, r))
        best.append(cur)
    k = max((k for k in best[-1] if k[1] >= mn), key=lambda k: best[-1][k][0])
    out = []
    for f in range(n - 1, -1, -1):
        out.append(k[0])
        k = best[f][k][1]
    return out[::-1]


def main():
    x = load()
    ed = json.load(open(te.VIDEO / "edits.json")) if (te.VIDEO / "edits.json").exists() else {}
    e = env(x)
    charts, ph = {}, {}
    for ln in LINES:
        shot = ln["shot"]
        ch = charts.setdefault(shot, {})
        ph[ln["id"]] = []
        evs = []
        loud = max(np.percentile(e[int(a * 100):int(b * 100)], 92) for a, b, _ in ln["ph"])
        for a, b, words in ln["ph"]:
            evs += [(a + t0, a + t1, s, c) for t0, t1, s, c, w in align.align(x[int(a * SR):int(b * SR)], words)]
        ph[ln["id"]] = [(round(p, 3), round(q, 3), s) for p, q, s, c in evs]
        f0, f1 = ln["region"]
        shapes = "CSEAO"
        sc = []
        for f in range(f0, f1):
            t0, t1 = f / 30 + LEAD, (f + 1) / 30 + LEAD
            w = dict.fromkeys(shapes, 0.0)
            used = 0.0
            for p, q, s, c in evs:
                ov = (min(q, t1) - max(p, t0)) * 30
                if ov <= 0:
                    continue
                lv = e[int(p * 100):max(int(q * 100), int(p * 100) + 1)].mean() - loud
                sh, k = weight(shot, s, c, lv, q - p)
                w[sh] += ov * k; used += ov
                for (u, v), g in NEAR.items():
                    if u == sh:
                        w[v] += ov * k * g
            w["C"] += max(0.0, 1 - used) * 1.5               # outside every sound
            lvl = e[int(t0 * 100):int(t1 * 100) + 1].max() - loud
            if lvl < -32:
                w["C"] += 3
            sc.append(w)
        for f, s in zip(range(f0, f1), viterbi(sc, shapes)):
            ch[f] = s
        # a vowel held over 5 frames eases: its end falls one step (a voice fades inside a long vowel)
        rs = runs({f: ch[f] for f in range(f0, f1)})
        for p, q, s in rs:
            if s in "AEO" and q - p > 5:
                for f in range(p + (q - p + 1) // 2 + 1, q):
                    ch[f] = {"A": "E", "E": "S", "O": "S"}[s]
        for f in range(f0, f1):
            fc = next((z for z in SETS[shot] if z["f"][0] <= f < z["f"][1]), None)
            if fc is None:
                del ch[f]
            else:
                ch[f] = fallback(fc, ch[f])
    for shot, d in ed.items():
        for span, s in d.items():
            p, q = (span.split("-") + [span])[:2] if "-" in span else (span, span)
            for f in range(int(p), int(q) + 1):
                if s is None or s == "posted":
                    charts[shot].pop(f, None)
                else:
                    charts[shot][f] = s
    json.dump({k: {str(f): v[f] for f in sorted(v)} for k, v in charts.items()}, open(te.VIDEO / "charts.json", "w"), indent=0)
    json.dump(ph, open(te.VIDEO / "phones.json", "w"))
    for k, v in charts.items():
        print(k, " ".join(f"{p}{'-' + str(q - 1) if q - p > 1 else ''}{s}" for p, q, s in runs(v)))


if __name__ == "__main__":
    main()
