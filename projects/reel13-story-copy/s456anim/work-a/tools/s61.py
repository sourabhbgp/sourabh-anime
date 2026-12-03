"""Shot 61 (S6-01, 30.5-42.57), Agent A. Head locked on S6-01a: only eyes, brows, mouth and the hand change.
Eyes fill dry->wet under line 1 (blend baked per drawing), brows lift, line 2, lip tremble, squeeze shut (01c), the
face changes to 01d inside the closed eyes, line 3 on 01d with a wet blink + in-breath in the gap, the hand lifts the
bite. Every event is (line, offset from that line's onset) so a re-timed take moves as one number per line.
python s61.py check|build"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from zones import *  # noqa

O = WA / "out"
T = json.load(open(S456 / "timing-s456.json"))
SH = [s for s in T["shots"] if s["id"] == "61"][0]
T0, T1 = SH["start"], SH["end"]
# line onsets on the scene clock (voice-guide.wav). Re-time = change these numbers only.
# approved takes s6l1-v3h, s6l2-v3b, s6l3-v3a placed as voice/s456/s6v3/scripts/join.py (first sound on ref
# 128.42 / 131.44 / 134.18 = scene 32.42 / 35.44 / 38.18); L3b is inside take v3a: L3b = L3a + 2.12.
LINE = {"L1": 32.42, "L2": 35.44, "L3a": 38.18}
LINE["L3b"] = LINE["L3a"] + 2.12
FPS = 30

RINGF = box(300, 690, 620, 1000) & ~ndi.binary_dilation(MZ | UP, iterations=6) & ~box(260, 880, 470, 1040)
RINGM = box(380, 840, 540, 930) & ~ndi.binary_dilation(MZ, iterations=5) & ~box(300, 880, 470, 1040)
EYEZ2 = ell(378, 808, 54, 30) | ell(523, 808, 50, 29)


def take(ref, name, ring):
    F, info = crop_edit(ref, O / f"{name}.png", FB, ring, 10)
    print(f"  {name}: {info}")
    return F


MISSING = []
WETB = (O / "e-b-wet.png").exists() and "--plate-wet" not in sys.argv     # fuller welled tears on 01b (phone read)
if WETB:
    B = blend(B, take(B, "e-b-wet", RINGF), EYEZ2, 2.5)
M = {n: take(A, f"m-{n}", RINGM) for n in ("closed", "slight", "aa", "ee", "o", "press", "press2", "chew1", "chew2")
     if (O / f"m-{n}.png").exists() or MISSING.append(n)}
for n, fb in (("press2", "press"), ("chew2", "closed"), ("chew1", "closed")):
    if n not in M:
        M[n] = M[fb]
EYE = {}
for n, src, z in (("a-half", A, EYEZ2), ("a-closed", A, EYEZ2), ("b-half", B, EYEZ2 | BROWZ), ("d-closed", D, EYEZ2),
                  ("d-half", D, EYEZ2)):
    if (O / f"e-{n}.png").exists():
        EYE[n] = (src, take(src, f"e-{n}", RINGF), z)
    else:
        MISSING.append(n)               # not drawn yet: its events are dropped (the eyes hold the state before)
if MISSING:
    print("  NOT DRAWN YET (events dropped):", MISSING)
HANDS = {}
HRING = (box(250, 1250, 600, 1360) | box(380, 770, 560, 850)) & ~MZ     # tiffin + table, upper face: never move
HLIM = box(0, 860, 560, 1141) | box(0, 1141, 214, 1250)                  # the arm and hand only (not the tiffin)
for n in ("h-mid1", "h-mid2", "h-end"):
    if (O / f"{n}.png").exists():
        F, info = crop_edit(A, O / f"{n}.png", HB, HRING, 12); HANDS[n] = F; print(f"  {n}: {info}")
HZ = np.zeros((H, W), bool)
for F in HANDS.values():
    HZ |= (np.abs(F - A).max(2) > 26) & HLIM
if HANDS:
    HZ = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_dilation(ndi.binary_opening(HZ, iterations=2), iterations=6), iterations=6))
    HZ &= HLIM & ~ndi.binary_dilation(MZ, iterations=2)


def L(line, rel):
    return LINE[line] + rel


def smooth(u):
    u = min(1, max(0, u)); return u * u * (3 - 2 * u)


FILL = (L("L1", .14), L("L1", 1.64))          # 32.60 -> 34.10
# ---- tracks (time, value, beat)
EYES = [(T0, "a", "dry, eyes down, chewing"), (31.30, "a-half", "blink"), (31.37, "a-closed", "blink"),
        (31.47, "a-half", "blink"), (31.53, "a", "blink open")]
BROWS = [(T0, 0, ""), (L("L2", -0.90), 1, "inner brows lift")]                    # 34.54
EYES += [(L("L2", 1.33), "b-half", "eyes squeeze shut (half)"), (L("L2", 1.43), "c", "eyes shut 01c, first tear"),
         (L("L2", 1.73), "d-closed", "face to 01d inside closed eyes"), (L("L2", 2.03), "d-half", "open wet (half)"),
         (L("L2", 2.13), "d", "01d open, crying"),
         (L("L3b", -.51), "d-half", "wet blink"), (L("L3b", -.44), "d-closed", "wet blink"),
         (L("L3b", -.34), "d-half", "wet blink"), (L("L3b", -.27), "d", "wet blink open")]
CHEW = [(T0, "chew1"), (30.60, "chew2"), (30.73, "closed"), (30.83, "chew1"), (30.97, "chew2"), (31.07, "chew1"),
        (31.20, "chew2"), (31.33, "closed"), (31.43, "chew1"), (31.57, "chew2"), (31.67, "chew1"), (31.80, "chew2"),
        (31.93, "closed"), (32.03, "chew1"), (32.17, "closed"), (32.27, "press"), (32.37, "closed")]
MOUTH = [(t, m, "chew" if "chew" in m else ("swallow" if m == "press" else "")) for t, m in CHEW]
CH = {"L1": [("slight", .00, "A (breath)"), ("aa", .14, "Ab"), ("closed", .37, "b"), ("aa", .48, "ja"),
             ("slight", .64, "l"), ("aa", .70, "la"), ("slight", .85, "h"), ("o", .91, "hu"), ("aa", .99, "a"),
             ("slight", 1.06, "n"), ("aa", 1.13, "na"), ("slight", 1.20, "h"), ("ee", 1.27, "hi"), ("slight", 1.33, "l"),
             ("aa", 1.40, "lag"), ("slight", 1.45, "g"), ("aa", 1.58, "ta"), ("slight", 1.75, "ta tail (breath)"),
             ("closed", 1.92, "closed")],
      "L2": [("slight", .00, "Th (breath)"), ("aa", .24, "Thank"), ("slight", .38, "nk"), ("o", .46, "you"),
             ("closed", .58, "M"), ("slight", .65, "u (cracks)"), ("closed", .73, "mm"), ("ee", .78, "my"),
             ("slight", .98, "tail"), ("press", 1.08, "lips press"), ("press2", 1.16, "tremble"),
             ("press", 1.24, "tremble"), ("press2", 1.32, "tremble"), ("press", 1.40, "squeeze"),
             ("closed", 2.13, "crying, closed")],
      "L3a": [("slight", -.02, "A (breath)"), ("aa", .08, "Aap"), ("closed", .28, "p"), ("o", .42, "ko"),
              ("slight", .58, "d"), ("ee", .64, "dikh"), ("slight", .70, "kh"), ("aa", .76, "ta"), ("closed", .83, "bh"),
              ("ee", .90, "bhi"), ("slight", 1.04, "n"), ("aa", 1.12, "na"), ("ee", 1.24, "hi"), ("slight", 1.38, "tail"),
              ("closed", 1.45, "closed")],
      "L3b": [("slight", -.22, "in-breath, lips part"), ("closed", -.08, "ph"), ("ee", .02, "phi"),
              ("slight", .17, "r"), ("closed", .22, "bh"), ("ee", .29, "bhi"), ("aa", .36, "aap"), ("closed", .49, "p"),
              ("ee", .60, "it"), ("slight", .66, "t"), ("ee", .80, "ni"), ("slight", .96, "k"), ("o", 1.02, "ko"),
              ("ee", 1.13, "shish"), ("slight", 1.27, "sh"), ("aa", 1.41, "kar"), ("slight", 1.53, "t"),
              ("ee", 1.60, "ti"), ("o", 1.70, "ho"), ("slight", 1.86, "tail"), ("closed", 1.94, "closed, to the cut")]}
for ln, ch in CH.items():
    MOUTH += [(L(ln, r), m, f"{ln} {b}") for m, r, b in ch]
HAND = [(T0, None, "")] + [(t, n, b) for t, n, b in ((L("L3b", .10), "h-mid1", "hand lifts the bite"),
                                                   (L("L3b", .40), "h-mid2", "hand lifts"), (L("L3b", .70), "h-end", "hand up, held"))
                            if n in HANDS]
EYES = [(t, v, b) for t, v, b in EYES if v in ("a", "c", "d") or v in EYE]
if not all(n in HANDS for n in ("h-mid1", "h-mid2", "h-end")):          # no lift without both in-betweens
    print("  hand lift dropped (in-betweens missing)"); HAND = HAND[:1]


def at(tr, t):
    v = tr[0][1]
    for tt, x, *_ in tr:
        if tt <= t + 1e-6:
            v = x
    return v


def fr(t):
    return int(round(t * FPS))


# every track on frame numbers; an event 1 frame after another (other track) snaps onto it so both changes land
# together and every drawing holds 2 frames or more
TRS = [EYES, BROWS, MOUTH, HAND]
for tr in TRS:                                   # inside one track: quantize, keep 2 frames by pushing later ones on
    tr.sort(key=lambda e: e[0]); last = None
    for i, (t, v, bt) in enumerate(tr):
        f = fr(t)
        if last is not None and f - last < 2:
            print(f"  push {bt or v} {f / FPS:.3f} -> {(last + 2) / FPS:.3f}"); f = last + 2
        tr[i] = (f / FPS, v, bt); last = f
for _ in range(60):                              # across tracks: an event 1 frame after another moves onto it
    fs = {}                                      # (or, if its own track is there, 1 frame later)
    for k, tr in enumerate(TRS):
        for t, *_ in tr:
            fs.setdefault(fr(t), set()).add(k)
    allf = sorted(f for f in fs if fr(T0) <= f < fr(T1))
    moved = False
    for x, y in zip(allf, allf[1:]):
        if y - x == 1:
            for k in fs[y]:
                tgt = x if k not in fs[x] else y + 1
                TRS[k][:] = [((tgt if fr(t) == y else fr(t)) / FPS, v, bt) for t, v, bt in TRS[k]]
            print(f"  snap {y / FPS:.3f}"); moved = True; break
    if not moved:
        break
evs = {}
for tr in TRS:
    for t, _, b in tr:
        if T0 - 1e-6 <= t < T1:
            evs.setdefault(fr(t), []).append(b)
keep = sorted(evs)
for x, y in zip(keep, keep[1:]):
    assert y - x >= 2, (x / FPS, y / FPS, evs[x], evs[y])
for f in range(fr(FILL[0]), fr(FILL[1]) + 1, 2):             # fill ticks where free
    if all(abs(f - k) >= 2 for k in keep):
        keep.append(f); evs[f] = ["tears fill"]
keep.sort()
if keep[0] > fr(T0):
    keep.insert(0, fr(T0)); evs[fr(T0)] = ["start"]

D_, TL = {}, []
for f in keep:
    t = f / FPS + 1e-4
    e, br, m, h = at(EYES, t), at(BROWS, t), at(MOUTH, t), at(HAND, t)
    q = 0.0
    if e in ("a",):
        q = round(smooth((t - FILL[0]) / (FILL[1] - FILL[0])) / 0.05) * 0.05
        up = f"q{int(round(q * 100)):03d}b{br}"
    else:
        up = e
    name = f"{up}-{m}" + (f"-{h}" if h else "")
    if name not in D_:
        X = A.copy()
        if up.startswith("q"):
            if q > 0:
                X = blend(X, A * (1 - q) + B * q, EYEZ, 3)
            if br:
                X = blend(X, B, BROWZ, 3)
        elif e in ("c", "d"):
            X = blend(X, C if e == "c" else D, UP, 3)
        else:
            src, Fe, z = EYE[e]
            X = blend(X, src, UP, 3)
            X = blend(X, Fe, z, 2.5)
        X = blend(X, M[m], MZ, 2.0)
        if h:
            X = blend(X, HANDS[h], HZ, 2.0)
        D_[name] = X
    if not TL or TL[-1][0] != name:
        TL.append((name, f / FPS, "; ".join(evs[f])))

for n, X in D_.items():
    z = UP | MZ | (HZ if "-h-" in n else np.zeros_like(MZ))
    assert_local(A, X, z, n, grow=14)


def write():
    out = S456 / "shots" / "61"; out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.png"):
        old.unlink()
    for n in {n for n, _, _ in TL}:
        save(out / f"{n}.png", D_[n])
    seq = []
    for n, t, b in TL:
        e = {"img": f"{n}.png", "from": round(t, 3), "beat": b}
        if "inner brows lift" in b:
            e["fade"] = 0.1
        ln = [k for k in LINE if b.startswith(k + " ") or f"; {k} " in b]
        if ln:
            e["line"] = ln[0]; e["rel"] = round(t - LINE[ln[0]], 3)
        seq.append(e)
    for a, b in zip(seq, seq[1:]):
        assert b["from"] - a["from"] >= 2 / 30 - 1e-3, (a, b)
    json.dump(seq, open(out / "seq.json", "w"), indent=1)
    return seq


if __name__ == "__main__":
    for n, t, b in TL:
        print(f"{t:7.3f} {n:28s} {b}")
    print(len(TL), "entries", len(D_), "composites")
    if sys.argv[1] == "build":
        write()
