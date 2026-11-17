"""The friends' mouth charts on the S3 clock (24 fps frames) from their DRY voices as placed (envelopes.py).
Rules: anime flap on twos (each state held 2 frames), the mouth one frame ahead of the sound, closed in silence,
never fully open more than 4 frames running; A's laugh pulses on the laugh's own loudness peaks (about 5 to 6 a
second), the biggest on the burst 31.47, smaller on the second laugh, then settling to a grin.
Writes states.json: {face: {"first_frame": f0, "states": [...]}} (outside a chart: the face's rest state, see REST).
Run: .venv-parler/bin/python make_states.py
"""
import json
from pathlib import Path

import numpy as np

import envelopes

HERE = Path(__file__).resolve().parent
FPS = 24
REST = {"B08": 0, "A08": 0, "B06": 0, "A06": 0, "B12": 0}   # B: closed; A08: grin; A06: his drawn closed smile


def local_max(db, i, w=3):
    return db[max(0, i - w):i + w + 1].max()


def twos(st):
    out, i = [], 0
    while i < len(st):
        out += [st[i]] * 2
        i += 2
    return out[:len(st)]


def cap_open(st, top, max_run=4, down=1):
    run = 0
    for i in range(len(st)):
        run = run + 1 if st[i] >= top else 0
        if run > max_run:
            st[i] = down
            if i + 1 < len(st):
                st[i + 1] = down
            run = 0
    return st


def lead(st, rest):
    return st[1:] + [rest]


def flap(db, f0, f1, n, thr=-34.0):
    st = []
    for i in range(f0, f1):
        x = db[i]
        if x < thr:
            st.append(0)
            continue
        rel = x - local_max(db, i)
        if n == 2:
            st.append(1 if rel > -6.0 else 0)
        else:
            st.append(1 if rel < -9 else (2 if (rel < -3.5 or x < -24) else 3))
    st = twos(st)
    st = cap_open(st, 1 if n == 2 else 2, 4, 0 if n == 2 else 1)
    return lead(st, 0)


def laugh(db, f0, f1, burst=31.47):
    """A on S3-08: 0 grin, 1 small, 2 mid, 3 his drawn laugh."""
    on = [i for i in range(f0, f1) if db[i] > -40]
    first, last = on[0], on[-1]
    fb = round(burst * FPS)
    gap = [i for i in range(fb, last) if db[i] < -45]        # the breath between the two laughs
    second = gap[-1] + 1 if gap else last + 1
    quiet = set()                                              # silences of 6+ frames inside the laugh
    i = first
    while i <= last:
        if db[i] < -45:
            j = i
            while j <= last and db[j] < -45:
                j += 1
            if j - i >= 6:
                quiet.update(range(i, j))
            i = j
        else:
            i += 1
    st = []
    for i in range(f0, f1):
        x = db[i]
        if i < first:
            st.append(0)
        elif i < fb:                                           # the chuckle before the burst
            st.append(1)
        elif i <= last:
            big = i < second
            if i in quiet:
                st.append(1 if (i - 1 not in quiet or i - 2 not in quiet) else 0)   # ease into the breath
            elif x < -45:
                st.append(1)
            elif x >= local_max(db, i, 2) - 3.0:
                st.append(3 if big else 2)
            else:
                st.append(1 if (x < -30 or not big) else 2)
        else:                                                  # settling: one small, then the grin
            st.append(1 if i <= last + 3 else 0)
    st = twos(st)
    return lead(st, 0)


def main():
    L = envelopes.levels()
    f = lambda t: round(t * FPS)   # noqa: E731
    charts = {
        # S3-06 (visible 19.25 to 22.77): B tells from 19.9; A answers once with his giggle 21.7
        "B06": (f(19.25), f(22.80), flap(L["B"], f(19.25), f(22.80), 2)),
        "A06": (f(19.25), f(22.80), flap(L["A"], f(19.25), f(22.80), 2, thr=-36.0)),
        # S3-08a/b (visible 28.75 to 34.45): B's story to 31.0, A's laugh 31.25 to 33.3, the burst 31.47
        "B08": (f(28.75), f(34.45), flap(L["B"], f(28.75), f(34.45), 4)),
        "A08": (f(28.75), f(34.45), laugh(L["A"], f(28.75), f(34.45))),
        # S3-12 (visible 41.25 to the end 45.6): B talks from 42.0
        "B12": (f(41.25), f(45.60), flap(L["B"], f(41.25), f(45.60), 2)),
    }
    out = {}
    for k, (f0, f1, st) in charts.items():
        out[k] = dict(first_frame=f0, states=[int(v) for v in st])
        print(k, " ".join(f"{(f0 + i) / FPS:.2f}:{v}" for i, v in enumerate(st) if i == 0 or v != st[i - 1]))
    (HERE / "states.json").write_text(json.dumps(dict(fps=FPS, rest=REST, note="scene frame = first_frame + index",
                                                      charts=out)))


if __name__ == "__main__":
    main()
