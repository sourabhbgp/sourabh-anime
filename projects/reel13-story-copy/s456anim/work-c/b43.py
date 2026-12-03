"""Shot 43 (Agent C): two-shot, base = S4-03a. Bully: smirk drops (flat, pressed + brows lowered), sits back up and
turns away (2 GIF-method in-betweens, the tiffin stack slid whole with his hands, 03a size kept), B3 = 03b's pose on
the 03a base, one sulky blink. Boy: pinch and lift (2 drawings), one blink. python b43.py"""
import sys, json
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-c")
from cw import *
from b3 import PA, put_box, skin
B3 = load(WC / "p/B3.png"); B3M = np.load(WC / "p/B3mask.npy")
R = lambda n: WC / "raw" / f"{n}.png"
LZ3 = ell(540, 878, 40, 24)                         # bully lower face 03a
EZ3 = ell(520, 815, 70, 32)                         # bully brows + eyes 03a (pressed: brows lowered)
EZ3B = ell(700, 735, 62, 26)                        # bully eyes 03b (on B3)
YZ3 = ell(268, 822, 36, 24) | ell(340, 818, 36, 24)  # boy eyes 43
HZ3 = boxm(130, 870, 330, 1010)                     # boy pinch hand
SZ = boxm(400, 560, 941, 1050)                      # bully sit-back zone
BULLY = [("plate", 10.3), ("flat", 11.2), ("press", 12.3), ("ib1", 13.0), ("ib2", 13.167), ("B3", 13.333),
         ("B3half", 14.567), ("B3closed", 14.633), ("B3half", 14.733), ("B3", 14.833)]
BOY_H = [("d1", 10.3), ("d2", 10.9), (None, 11.3)]
BOY_E = [(None, 10.3), ("half", 11.967), ("closed", 12.033), ("half", 12.133), (None, 12.2)]
IB_DX = {"ib1": 0, "ib2": -24}

_c = {}
def ed(base, bk, name, key):
    if (bk, name) not in _c:
        _c[(bk, name)], info = uncrop_any(base, R(name), key, {"bf3": LZ3 | EZ3, "bf3b": EZ3B, "by3": YZ3,
                                                                  "bh3": HZ3, "sit": SZ}[key])
        print(name, info)
    return _c[(bk, name)]


def sitback(n):
    E = ed(PA, "PA", f"sit-{n}", "sit")
    m = diffm(PA, E, SZ, thr=22, grow=8, close=8, minsz=400)
    m = ndi.binary_fill_holes(m)
    A = blend(PA, E, m, 2.5)
    A, BM = put_box(A, IB_DX[n], E, boxm(600, 880, 941, 1030))
    return A, m | BM


def draw(b, h, e):
    allow = np.zeros((H, W), bool)
    if b == "plate": A = PA.copy()
    elif b == "flat": A = blend(PA, ed(PA, "PA", "bf3-m-flat", "bf3"), LZ3, 2.0); allow |= LZ3
    elif b == "press":
        E = ed(PA, "PA", "bf3-m-press", "bf3"); A = blend(blend(PA, E, LZ3, 2.0), E, EZ3, 2.0); allow |= LZ3 | EZ3
    elif b in IB_DX and not have(f"sit-{b}"): A = B3.copy(); allow |= B3M; print("MISSING", b)
    elif b in IB_DX: A, m = sitback(b); allow |= m
    else:
        A = B3.copy(); allow |= B3M
        eb = b[2:]
        if eb == "closed" and not have("bf3b-e-closed"): eb = "half"
        if b != "B3" and have("bf3b-e-" + eb): A = blend(A, ed(B3, "B3", "bf3b-e-" + eb, "bf3b"), EZ3B, 2.0); allow |= EZ3B
    if h and not have(f"bh3-{h}"): h = None
    if h:
        E = ed(PA, "PA", f"bh3-{h}", "bh3"); m = diffm(PA, E, HZ3, thr=18, grow=5, close=5, minsz=150)
        A = blend(A, E, m, 2.0); allow |= m
    if e and not have(f"by3-e-{e}"): e = None
    if e:
        A = blend(A, ed(PA, "PA", f"by3-e-{e}", "by3"), YZ3, 2.0); allow |= YZ3
    return A, allow


def at(tr, t):
    cur = tr[0]
    for x in tr:
        if x[1] <= t + 1e-6: cur = x
    return cur[0]


def build():
    times = sorted({t for _, t in BULLY} | {t for _, t in BOY_H} | {t for _, t in BOY_E})
    D, seq = {}, []
    for t in times:
        b, h, e = at(BULLY, t), at(BOY_H, t), at(BOY_E, t)
        name = f"43-{b}-{h or 'p'}-{e or 'o'}"
        if name not in D:
            A, allow = draw(b, h, e)
            bad = (np.abs(A - PA).max(2) > 1) & ~ndi.binary_dilation(allow, iterations=10)
            assert not bad.any(), (name, int(bad.sum()))
            D[name] = A
        beat = [f"bully {x}" for x, tt in BULLY if abs(tt - t) < 2e-3] + [f"boy hand {x or 'plate'}" for x, tt in BOY_H if abs(tt - t) < 2e-3] \
            + [f"boy eyes {x or 'open'}" for x, tt in BOY_E if abs(tt - t) < 2e-3 and t > 10.3]
        if seq and seq[-1]["img"] == name + ".png": continue
        seq.append({"img": name + ".png", "from": t, "beat": "; ".join(beat)})
    for a_, b_ in zip(seq, seq[1:]):
        assert b_["from"] - a_["from"] >= 2 / 30 - 1e-3, (a_, b_)
    out = P / "s456anim/shots/43"; out.mkdir(parents=True, exist_ok=True)
    for o in out.glob("*.png"): o.unlink()
    for n, A in D.items(): save(out / f"{n}.png", A)
    json.dump(seq, open(out / "seq.json", "w"), indent=1)
    print(len(D), "drawings", len(seq), "entries")


if __name__ == "__main__":
    build()
