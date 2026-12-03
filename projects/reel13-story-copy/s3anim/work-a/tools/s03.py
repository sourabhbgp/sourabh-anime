"""Shot 03 (close on Maa, head locked): lip sync on 03a then 03b, the shame eye-close with the face change INSIDE the
closed eyes, one slow blink, the fingers tighten on the pallu in each long gap. python s03.py build
Three tracks (mouth, eyes, hands) merged into drawings; each line's mouth chart is stored as offsets from the line's
first sound, so a re-timed line moves as one block (seq entries carry "line" and "rel")."""
import sys, json, numpy as np
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from a import *
from faces import face, LZ, EZ, edit
PA, PB = plate("S3-03a"), plate("S3-03b")
HZ = box(200, 1150, 800, 1672)

LINES = {  # line: (face, onset s, [(mouth, offset)])  mouths: closed slight aa ee o; "plate" = the plate's own mouth
    "L2 Maaf karna beta...": ("a", 8.79, [("aa", -0.023), ("slight", 0.31), ("aa", 0.443), ("slight", 0.643), ("aa", 0.71),
                                           ("closed", 0.843), ("ee", 0.91), ("aa", 1.01), ("slight", 1.11), ("closed", 1.177)]),
    "L3 kal bhi jal gaya tha na?": ("a", 10.17, [("aa", -0.003), ("closed", 0.197), ("ee", 0.263), ("slight", 0.363),
                                                ("aa", 0.43), ("slight", 0.563), ("aa", 0.63), ("slight", 0.763),
                                                ("plate", 0.897), ("slight", 1.13), ("closed", 1.197)]),
    "L4 Meri aankhein...": ("b", 14.2, [("ee", 0.0), ("plate", 0.133), ("aa", 0.2), ("plate", 0.4), ("ee", 0.567),
                                        ("plate", 0.8), ("closed", 0.867)]),
    "L5 ab theek se dikhta nahi.": ("b", 16.07, [("aa", -0.003), ("closed", 0.13), ("ee", 0.197), ("plate", 0.363),
                                                 ("ee", 0.43), ("plate", 0.497), ("ee", 0.563), ("plate", 0.697),
                                                 ("aa", 0.763), ("plate", 0.997), ("ee", 1.063), ("plate", 1.23),
                                                 ("closed", 1.297)]),
}
# syllables: L2 Maa(aa) f(slight) kar(aa) r-n(slight) na(aa) b(closed) be(ee) ta(aa) tail(slight) | closed
#            L3 kal(aa) bh(closed) -i(ee) j(slight) -al(aa) g(slight) -aya(aa) th(slight) na?(plate open "o") | closed
#            L4 Me(ee) ri(slight) aan(aa) kh(slight) -hein(ee) | closed
#            L5 ab(aa) b-th(closed) -eek(ee) k-s(slight) e(ee) d(slight) -ikh(ee) kh(slight) ta-na(aa) h(slight) -i(ee) | closed
FACE_AT = 13.633                      # 03a -> 03b, inside the closed eyes
EYES = [(None, 8.6), ("half", 13.4), ("closed", 13.5), ("closed", 13.633), ("low", 13.8), (None, 13.9),
        ("low", 15.3), ("closed", 15.4), ("low", 15.6), (None, 15.7)]
HANDS = [(None, 8.6), ("mid", 11.6), (None, 12.3), ("mid", 15.2), (None, 15.833)]


def track_mouth():
    ev = [("closed", 8.6, None), ("closed", 13.633, None)]
    for ln, (f, t0, ch) in LINES.items():
        for m, off in ch:
            ev.append((m, round(t0 + off, 3), (ln, off)))
    return sorted(ev, key=lambda e: e[1])


def at(ev, t):
    cur = ev[0]
    for e in ev:
        if e[1] <= t + 1e-6:
            cur = e
    return cur


def build():
    MID, _ = align_full(PA, load(WA / "out/03-hands-mid.png"), box(0, 0, 941, 500) | box(0, 0, 150, 1672), 12)
    HM = diff_mask(PA, MID, HZ, thr=20, grow=6, minsz=200, close=6)
    assert np.abs(PA - PB)[HZ].max() < 3          # 03a and 03b share the hands
    mt = track_mouth()
    times = sorted({e[1] for e in mt} | {t for _, t in EYES} | {t for _, t in HANDS})
    D, seq = {}, []
    for t in times:
        fc = "a" if t < FACE_AT - 1e-6 else "b"
        m, _, tag = at(mt, t)
        ey = [e for e, tt in EYES if tt <= t + 1e-6][-1]
        hd = [h for h, tt in HANDS if tt <= t + 1e-6][-1]
        fid = "03" + fc
        if ey == "low" and fc == "a": ey = "half"
        name = f"03{fc}-{m}-{ey or 'open'}-{hd or 'plate'}"
        if name not in D:
            mouth = None if m == "plate" else f"{fid}-m-{m}"
            if fc == "a" and m == "o": mouth = None
            if fc == "b" and m == "slight": mouth = None
            A = face(fid, mouth, f"{fid}-e-{ey}" if ey else None)
            if hd: A = blend(A, MID, HM, 2.0)
            D[name] = A
        e = {"img": name + ".png", "from": t}
        if tag and abs(tag[1] - (t - LINES[tag[0]][1])) < 2e-3:
            e["line"], e["rel"] = tag[0], tag[1]
        if seq and seq[-1]["img"] == e["img"]:
            continue
        seq.append(e)
    allz = ndi.binary_dilation(LZ["03a"] | EZ["03a"] | HM, iterations=9)
    for n, A in D.items():
        assert np.abs(A - (PA if n.startswith("03a") else PB))[~allz].max() <= 1, n
    for a_, b_ in zip(seq, seq[1:]):
        assert b_["from"] - a_["from"] >= 2 / 30 - 1e-3, (a_, b_)
    out = S2 / "shots" / "03"; out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.png"): old.unlink()
    for n, A in D.items(): save(out / f"{n}.png", A)
    json.dump(seq, open(out / "seq.json", "w"), indent=1)
    np.save(WA / "hm03.npy", HM)
    print(len(seq), "entries", len(D), "drawings")


if __name__ == "__main__":
    build()
