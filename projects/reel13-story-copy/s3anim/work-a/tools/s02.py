"""Shot 02 (Maa turns and offers the bundle, blink, "Le beta, tera tiffin."). python s02.py build
Turn: start -> i1 -> i3 -> i2 -> plate pose (Codex in-place edits of S3-02a posed from one guide sheet, out/02-guide.png),
all inside ONE union matte over her figure (outside it every drawing = the plate). Then the locked 02a head: blink and
mouths (faces.py), closed warm smile in every silence."""
import sys, json, numpy as np
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from a import *
from faces import face, LZ, EZ
P = plate("S3-02a")
TURN = ["02-start", "02-i1", "02-i3", "02-i2"]
ZONE = box(270, 380, 941, 1420)


def union_matte(arrs):
    m = np.zeros((H, W), bool)
    for A in arrs:
        d = (np.abs(A - P).max(2) > 24) & ZONE
        d = ndi.binary_opening(d, iterations=1)
        m |= d
    m = ndi.binary_closing(m, iterations=10); m = ndi.binary_fill_holes(m)
    lab, n = ndi.label(m)
    sz = ndi.sum(m, lab, range(1, n + 1)); m = np.isin(lab, 1 + np.where(sz > 3000)[0])
    return ndi.binary_dilation(m, iterations=6) & ZONE


# Lip chart, by line: (shape, offset from the line's first sound). Line onsets from timing-s3.json voice words.
LINES = {"L1 Le beta, tera tiffin.": (6.84, [
    ("slight", -0.007), ("ee", 0.06), ("closed", 0.36), ("ee", 0.427), ("slight", 0.593), ("aa", 0.66), ("slight", 0.827),
    ("closed", 0.893), ("ee", 1.027), ("slight", 1.227), ("aa", 1.293), ("slight", 1.393), ("ee", 1.493),
    ("slight", 1.56), ("closed", 1.693)])}
# L1 syllables: Le (ee) | b (closed) | -e (ee) | t (slight) -a (aa) | pause (closed) | te (ee) | r (slight) -a (aa) |
# t (slight) -i (ee) | ffin (slight) | closed warm smile to the cut


def build():
    T = {n: align_full(P, load(WA / f"out/{n}.png"), box(0, 0, 941, 380) | box(0, 380, 260, 1672), 16)[0] for n in TURN}
    M = union_matte(T.values())
    np.save(WA / "m02.npy", M)
    D = {}
    for n in TURN:
        D[n] = blend(P, T[n], M, 2.0)
    cl = "02-m-closed"
    D["02-smile"] = face("02", cl)
    D["02-blink-half"] = face("02", cl, "02-e-half")
    D["02-blink-closed"] = face("02", cl, "02-e-closed")
    for s in ("slight", "aa", "ee", "o"):
        D["02-" + s] = face("02", "02-m-" + s)
    TL = [("02-start", 4.23, None), ("02-i1", 4.7, None), ("02-i3", 4.933, None), ("02-i2", 5.167, None),
          ("02-smile", 5.4, None),
          ("02-blink-half", 5.9, None), ("02-blink-closed", 6.0, None), ("02-blink-half", 6.167, None),
          ("02-smile", 6.267, None)]
    for ln, (t0, ch) in LINES.items():
        for s, off in ch:
            TL.append(("02-smile" if s == "closed" else "02-" + s, round(t0 + off, 3), (ln, round(off, 3))))
    # assert: every drawing = the plate outside its regions
    allz = ndi.binary_dilation(M | LZ["02"] | EZ["02"], iterations=9)
    for n, A in D.items():
        assert np.abs(A - P)[~allz].max() <= 1, n
    out = S2 / "shots" / "02"; out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.png"): old.unlink()
    for n, A in D.items(): save(out / f"{n}.png", A)
    seq = []
    for n, t, tag in sorted(TL, key=lambda x: x[1]):
        e = {"img": f"{n}.png", "from": t}
        if tag: e["line"], e["rel"] = tag
        seq.append(e)
    for a_, b_ in zip(seq, seq[1:]):
        assert b_["from"] - a_["from"] >= 2 / 30 - 1e-3, (a_, b_)
    json.dump(seq, open(out / "seq.json", "w"), indent=1)
    print(len(seq), "entries", len(D), "drawings")


if __name__ == "__main__":
    build()
