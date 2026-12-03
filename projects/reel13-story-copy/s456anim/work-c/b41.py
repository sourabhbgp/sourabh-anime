"""Shot 41 (Agent C): two-shot, base = S4-01b (01b and 01c are identical outside the boy's hands and lid).
Bully: 01a's talking face pasted on the 01b head (p/Fa.png), lip sync "Chal, dekhte hain aaj ka...", face change to
01b inside a blink, a smug slow blink. Boy (head locked on 01b): calm look (e0) with a blink, eyes drop to the plate's
worried look (mid drawing), fingers walk to the lid rim, tighten, the lid cracks (= 01c's own hands and lid).
python b41.py [check|build]"""
import sys, json
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-c")
from cw import *
PB, PC = load(FR("01b")), load(FR("01c"))
FA = load(WC / "p/Fa.png")
FAM = np.asarray(Image.open(WC / "p/Fa-face.png"))[..., 3] > 0           # where Fa differs from 01b (face patch)
R = lambda n: WC / "raw" / f"{n}.png"
# zones (plate px)
LZ = ell(612, 797, 44, 27)                          # bully lower face (covers the whole 01a grin)
EZA = ell(557, 763, 24, 17) | ell(616, 745, 32, 20)  # bully eyes on the 01a face
EZB = ell(556, 770, 22, 15) | ell(612, 748, 30, 18)  # bully eyes on the 01b face
BZ = ell(262, 790, 40, 32) | ell(345, 788, 40, 32)  # boy eyes + brows (01b head)
HZ = boxm(130, 900, 490, 1110)                      # boy hands + lid
L1 = 0.84                                           # line onset (scene clock): "Chal, dekhte hain aaj ka..."
LIPS = [("slight", -0.04), ("aa", 0.027), ("slight", 0.293), ("closed", 0.46),          # Cha-l | pause
        ("slight", 0.693), ("ee", 0.76), ("slight", 0.86), ("ee", 0.927), ("slight", 1.06),  # d-e-kh-te
        ("aa", 1.16), ("ee", 1.393), ("slight", 1.493), ("closed", 1.593),              # hai-n | pause
        ("aa", 2.0), ("slight", 2.393), ("closed", 2.493), ("aa", 2.56), ("slight", 2.727),  # aaaj | k a (small)
        ("closed", 2.96)]
SYL = "Ch, -a-, -l, pause, d, -e, kh, -te, t, hai, -n, n, pause, aaaj (drawn out), j, k, -a (small), tail, closed"
BULLY_EYES = [("a", None, 0.0), ("a", "half", 4.167), ("a", "closed", 4.233), ("b", "closed", 4.30), ("b", None, 4.367),
              ("b", "half", 6.267), ("b", "closed", 6.333), ("b", "half", 6.467), ("b", None, 6.567)]
BOY_EYES = [("e0", 0.0), ("e0h", 2.167), ("e0c", 2.233), ("e0h", 2.333), ("e0", 2.433), ("mid", 4.733), (None, 4.833)]
HANDS = [(None, 0.0), ("ib2", 4.9), ("edge", 5.4), ("tight", 7.3), ("crack", 7.4), ("c", 7.5)]

_c = {}
EXCL = {"bf": EZA | EZB, "by": BZ, "bh": HZ}
def ed(base_key, name, key):
    k = (base_key, name)
    if k not in _c:
        base = {"PB": PB, "FA": FA}[base_key]
        _c[k], info = uncrop_any(base, R(name), key, EXCL[key])
        print(name, info)
    return _c[k]


def hands(h):
    if h is None: return None, None
    if h != "c" and not have(f"bh-{h}"):
        print("MISSING", h); return None, None
    if h == "c":
        m = diffm(PB, PC, HZ, thr=12, grow=6, close=5)
        return PC, m
    E = ed("PB", f"bh-{h}", "bh")
    return E, diffm(PB, E, HZ, thr=18, grow=5, close=5, minsz=150)


def draw(bf, bm, be, ye, h):
    if bf == "a":
        A = blend(PB, FA, FAM, 1.5)
        A = blend(A, ed("FA", f"bfa-m-{bm}", "bf"), LZ, 2.0)
        if be and not have(f"bfa-e-{be}"): be = {"half": "closed"}.get(be) if have("bfa-e-closed") else None
        if be: A = blend(A, ed("FA", f"bfa-e-{be}", "bf"), EZA, 2.0)
    else:
        A = PB.copy()
        if be and not have(f"bfb-e-{be}"): be = None
        if be: A = blend(A, ed("PB", f"bfb-e-{be}", "bf"), EZB, 2.0)
    if ye:
        src = {"e0": "by-e0", "e0h": "by-e0h", "e0c": "by-e0c", "mid": "by-mid"}[ye]
        if not have(src): src = "by-e0"
        A = blend(A, ed("PB", src, "by"), BZ, 2.0)
    E, m = hands(h)
    if E is not None: A = blend(A, E, m, 2.0)
    return A


def at(track, t, i):
    cur = track[0]
    for e in track:
        if e[i] <= t + 1e-6: cur = e
    return cur


def build():
    mouth = [("closed", 0.0, None)] + [(m, round(L1 + o, 3), o) for m, o in LIPS]
    times = sorted({e[1] for e in mouth} | {e[2] for e in BULLY_EYES} | {e[1] for e in BOY_EYES} | {e[1] for e in HANDS})
    D, seq = {}, []
    allowed = ndi.binary_dilation(FAM | LZ | EZA | EZB | BZ | HZ, iterations=10)
    for t in times:
        m, _, rel = at(mouth, t, 1)
        bf, be, _ = at(BULLY_EYES, t, 2)
        if bf == "b": m = "plate"
        ye = at(BOY_EYES, t, 1)[0]
        h = at(HANDS, t, 1)[0]
        name = f"41-{bf}{m}-{be or 'o'}-{ye or 'p'}-{h or 'p'}"
        if name not in D:
            D[name] = draw(bf, m, be, ye, h)
            bad = (np.abs(D[name] - PB).max(2) > 1) & ~allowed
            assert not bad.any(), (name, int(bad.sum()))
        beat = []
        if rel is not None and abs(t - (L1 + rel)) < 2e-3: beat.append(f"L1 {m} rel {rel:+.3f}")
        for e in BULLY_EYES:
            if abs(e[2] - t) < 2e-3 and t > 0: beat.append(f"bully face {e[0]} eyes {e[1] or 'open'}")
        for e in BOY_EYES:
            if abs(e[1] - t) < 2e-3 and t > 0: beat.append(f"boy eyes {e[0] or 'plate'}")
        for e in HANDS:
            if abs(e[1] - t) < 2e-3 and t > 0: beat.append(f"hands {e[0]}")
        if seq and seq[-1]["img"] == name + ".png": continue
        ent = {"img": name + ".png", "from": t, "beat": "; ".join(beat) or "start"}
        if rel is not None and abs(t - (L1 + rel)) < 2e-3: ent["line"], ent["rel"] = "L1 bully", rel
        seq.append(ent)
    for a_, b_ in zip(seq, seq[1:]):
        assert b_["from"] - a_["from"] >= 2 / 30 - 1e-3, (a_, b_)
    out = P / "s456anim/shots/41"; out.mkdir(parents=True, exist_ok=True)
    for o in out.glob("*.png"): o.unlink()
    for n, A in D.items(): save(out / f"{n}.png", A)
    json.dump(seq, open(out / "seq.json", "w"), indent=1)
    print(len(D), "drawings", len(seq), "entries")


if __name__ == "__main__":
    build()
