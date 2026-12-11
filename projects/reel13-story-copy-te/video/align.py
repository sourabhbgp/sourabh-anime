#!/usr/bin/env python3
"""Hand-made forced alignment: roman Telugu letters of a phrase onto the voice, 10 ms steps (semi-Markov DP on level,
high-band and mid-band energy). No model download. phones(text) -> [(sound, class)], align(wave, text) -> [(t0, t1, sound)]."""
import re
import numpy as np
SR = 48000
HOP = 480
# order matters: longest first
UNITS = ["aa", "ae", "ai", "au", "ee", "ii", "oo", "uu", "chh", "ch", "th", "dh", "sh", "bh", "kh", "gh", "ph", "jh", "ng",
         "a", "e", "i", "o", "u", "b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]
VOW = {"aa", "ae", "ai", "au", "ee", "ii", "oo", "uu", "a", "e", "i", "o", "u"}
LONG = {"aa", "ae", "ai", "au", "ee", "ii", "oo", "uu"}
NAS = {"m", "n", "ng"}
LIQ = {"l", "r", "v", "w", "y", "h"}
SIB = {"s", "sh", "z", "f", "x"}
UST = {"k", "t", "th", "p", "ph", "kh", "ch", "chh", "q", "c"}
VST = {"b", "d", "g", "j", "bh", "dh", "gh", "jh"}


def phones(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    out = []
    i = 0
    while i < len(w):
        u = next(u for u in UNITS if w.startswith(u, i))
        i += len(u)
        if out and out[-1] == u and u not in VOW:      # doubled consonant: one longer sound
            out[-1] = u
            out.append("~")                            # mark: lengthen
            continue
        out.append(u)
    return out


def units(text):
    """[(sound, mean ms, class)] with an optional pause between words"""
    seq = []
    words = text.split()
    for wi, w in enumerate(words):
        ph = phones(w)
        for k, u in enumerate(ph):
            if u == "~":
                s, d, c, i = seq[-1]
                seq[-1] = (s, d * 1.7, c, i)
                continue
            c = ("V" if u in VOW else "N" if u in NAS else "L" if u in LIQ else "S" if u in SIB else "T" if u in UST else "D")
            d = {"V": 150 if u in LONG else 80, "N": 65, "L": 50, "S": 95, "T": 70, "D": 60}[c]
            if c == "V" and k == len(ph) - 1:
                d *= 1.5 if wi == len(words) - 1 else 1.15
            seq.append((u, d, c, wi))
        if wi < len(words) - 1:
            seq.append(("_", 25, "P", wi))
    return seq


def feats(x):
    n = len(x) // HOP
    win = np.hanning(1440)
    pad = np.pad(x, (720, 1440))
    F = np.stack([pad[i * HOP:i * HOP + 1440] * win for i in range(n)])
    P = np.abs(np.fft.rfft(F, 2048)) ** 2
    fr = np.fft.rfftfreq(2048, 1 / SR)
    tot = P[:, (fr > 80)].sum(1) + 1e-12
    db = 10 * np.log10(tot)
    hi = P[:, (fr > 3500) & (fr < 12000)].sum(1) / tot
    mid = P[:, (fr > 550) & (fr < 3000)].sum(1) / tot
    return db, hi, mid


def align(x, words, rate=None):
    """x: mono voice of one phrase (tight). Returns [(t0, t1, sound, class, word index)] in seconds from x[0]."""
    db, hi, mid = feats(x)
    n = len(db)
    text = " ".join(w for w, _ in words)
    prior = {i: t for i, (w, t) in enumerate(words) if t is not None}
    ref = np.percentile(db, 92)
    L = db - ref                                     # 0 = loud vowel, -40 = silence
    seq = units(text)
    tot = sum(s[1] for s in seq)
    k = n * 10 / tot
    def emit(u, c):
        lv = lambda m, s: -0.5 * ((L - m) / s) ** 2
        if c == "V":
            base = np.where(L > -5, 0, lv(-5, 7))
            op = 1.2 * (mid - 0.45) if u in ("a", "aa", "ae", "ai", "e", "ee", "o", "oo", "au") else -0.8 * (mid - 0.45)
            return base + op - 2.5 * np.clip(hi - 0.25, 0, 1)
        if c == "N":
            return lv(-8, 7) - 1.5 * mid
        if c == "L":
            return lv(-7, 8) - 0.5 * mid - 0.3
        if c == "S":
            return 3.0 * hi + lv(-15, 12) - 0.8
        if c == "T":
            return np.where(L < -18, 0, lv(-18, 9)) + 0.8 * hi
        if c == "D":
            return lv(-14, 9)
        return np.where(L < -25, 0.4, lv(-25, 8))      # pause
    U = len(seq)
    cum = []
    for u, d, c, _ in seq:
        e = np.clip(emit(u, c), -6, 3)
        cum.append(np.concatenate([[0], np.cumsum(e)]))
    INF = -1e18
    best = np.full(n + 1, INF); best[0] = 0
    back = []
    for j, (u, d, c, wi) in enumerate(seq):
        first = c != "P" and (j == 0 or seq[j - 1][3] != wi or seq[j - 1][2] == "P")
        m = max(1.0, d * k / 10)
        dmin = 0 if c == "P" else 2
        dmax = int(min(n, max(m * 3.2, 8))) if c != "P" else n
        new = np.full(n + 1, INF); bk = np.zeros(n + 1, int)
        for t1 in range(n + 1):
            lo = max(0, t1 - dmax)
            t0 = np.arange(lo, t1 - dmin + 1)
            if not len(t0):
                continue
            ln = t1 - t0
            if c == "P":
                cost = -0.02 * ln
            else:
                cost = -3.0 * (np.log(np.maximum(ln, 1) / m)) ** 2
            sc = best[t0] + cum[j][t1] - cum[j][t0] + cost
            if first and wi in prior:                # the word starts near ElevenLabs' own time (0.07 s, soft)
                sc = sc - 1.5 * np.minimum(((t0 / 100 - prior[wi]) / 0.07) ** 2, 9)
            q = sc.argmax()
            new[t1] = sc[q]; bk[t1] = t0[q]
        best = new; back.append(bk)
    t = n
    out = []
    for j in range(U - 1, -1, -1):
        t0 = back[j][t]
        if t > t0:
            out.append((t0 / 100, t / 100, seq[j][0], seq[j][2], seq[j][3]))
        t = t0
    return out[::-1]
