"""Shot 44 (S4-04, 15.37-21.43): the boy close, head locked. The bite (hand lifts the piece to his lips, lips open,
close on it, the hand comes back down with a smaller piece), chew (two jaw drawings, irregular), swallow (press), the
04a -> 04b face change INSIDE a blink, "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai." on 04b (calm, small
mouths, m and b closed), the smile grows a touch after the line. python s44.py check|build"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa

import os
O = Path(os.environ.get("B_OUT44", WB / "out44"))
CB = (300, 560, 660, 920)                                   # face crop
HB = (170, 590, 570, 990)                                   # hand + lower face crop
A4, B4 = plate("S4-04a"), plate("S4-04b")
EYE = ell(398, 703, 36, 26) | ell(530, 690, 62, 32)
MZ0 = ell(463, 806, 30, 20) & ~((XX < 446) & (YY > 809))
RING = box(320, 640, 640, 900) & ~ndi.binary_dilation(EYE | MZ0, iterations=6) & (YY > 740)
RINGE = box(330, 600, 640, 760) & ~ndi.binary_dilation(EYE, iterations=6)


def line_below(pts):
    xs, ys = zip(*pts)
    return YY > np.interp(XX, xs, ys)


BELOW = line_below([(0, 735), (392, 740), (447, 803), (495, 842), (560, 880), (941, 880)])
FACE_IN = ~ndi.binary_dilation(BELOW, iterations=5)          # inside the face, 5 px off its outline
HZ = box(170, 700, 560, 990) & ~ndi.binary_dilation(~BELOW, iterations=5)   # hand, piece, forearm: 5 px off the face
MZ = MZ0 & FACE_IN                                           # lower face zone (whole plate mouth), outline kept
HZM = HZ | ell(462, 806, 34, 24)                             # bite drawings: the hand at the lips + the mouth
HRING = box(170, 600, 570, 990) & ~ndi.binary_dilation(HZM | EYE, iterations=8)

sh = shot("44"); T0, T1 = sh["start"], sh["end"]
L1 = 17.74                                                   # line start (timing-s456.json voice[1].start)


def dark_inside(F, zone):
    """open mouths: the pink inside (tongue) becomes dark, as the rules want (dark inside, no tongue)"""
    r, g, b = F[..., 0], F[..., 1], F[..., 2]
    pink = zone & (r > 120) & (g < 120) & (r - g > 60)
    lab, n = ndi.label(pink)
    if n > 1:                                                  # only the mouth opening (largest), not the lip shadow
        sz = ndi.sum(pink, lab, range(1, n + 1)); pink = lab == 1 + int(np.argmax(sz))
    k = ndi.gaussian_filter(pink.astype(np.float32), 0.8)[..., None]
    dark = np.array([70, 28, 24], np.float32)
    return F * (1 - k * .85) + dark * k * .85


def face_edit(ref, name, zone, ring=RING, feather=1.6, dark=False):
    F, info = crop_edit(ref, O / name, CB, ring, 10)
    if dark:
        F = dark_inside(F, zone)
    print(f"  {name}: {info}")
    return F, zone, feather


def hand_edit(name, zone, thr=20):
    F, info = crop_edit(A4, O / name, HB, HRING, 12)
    m = diff_mask(F, A4, zone, thr=thr, grow=5, minsz=60, close=5)
    print(f"  {name}: {info} matte {int(m.sum())}")
    return F, m, 2.0


def lay(base, *p):
    out = base.copy()
    for F, z, f in p:
        out = blend(out, F, z, f)
    return out


PA = {s: face_edit(A4, f"a-{s}.png", MZ) for s in ("chew1", "chew2")}
EA = {s: face_edit(A4, f"a-{s}.png", EYE, RINGE) for s in ("half", "closed")}
PB = {s: face_edit(B4, f"b-{s}.png", MZ, dark=True) for s in ("slight", "aa", "ee") + (("smile2",) if (O / "b-smile2.png").exists() else ())}
EB = {s: face_edit(B4, f"b-{s}.png", EYE, RINGE) for s in ("half", "closed")}
HD = {f"h{i}": hand_edit(f"h{i}.png", HZM if i in (2, 3, 4) else HZ) for i in range(1, 7)}

# ---- tracks (scene clock)
FACE = [(T0, "a"), (17.567, "b")]                            # 04b inside the closed eyes
EYES = [(T0, "open"), (17.433, "half"), (17.5, "closed"), (17.633, "half"), (17.70, "open")]
HAND = [(T0, "h0"), (15.6, "h1"), (15.85, "h2"), (16.1, "h3"), (16.35, "h4"), (16.567, "h5"), (16.8, "h6")]
BEAT_H = {"h0": "piece at the chin", "h1": "lift", "h2": "piece at the lips", "h3": "lips open (bite)",
          "h4": "lips close on it", "h5": "hand down, piece bitten", "h6": "hand back, smaller piece"}
CHEW = [(T0, "plate"), (16.567, "chew1"), (16.70, "chew2"), (16.80, "chew1"), (16.933, "chew2"), (17.067, "chew1"),
        (17.167, "chew2"), (17.267, "chew1")]      # swallow: lips together
# lip chart: (shape, offset from L1); measured on voice-guide.wav (whisper words + envelope), shapes lead 1-2 frames
REL = [("slight", -.04), ("aa", .027), ("slight", .127), ("plate", .193),            # La-g
       ("slight", .327), ("aa", .393), ("slight", .493), ("aa", .56), ("ee", .693),    # ta hai
       ("slight", .827), ("plate", .893),                                                  # pause
       ("aa", 1.177), ("ee", 1.36),                                                        # aaj
       ("plate", 1.493), ("aa", 1.56), ("plate", 1.627), ("ee", 1.693), ("slight", 1.76), ("ee", 1.827),  # Mummy ne
       ("plate", 1.943), ("slight", 2.01), ("ee", 2.077), ("plate", 2.21),                 # kuch
       ("aa", 2.36), ("slight", 2.46), ("aa", 2.527), ("plate", 2.61),                     # alag
       ("aa", 2.677), ("slight", 2.777), ("aa", 2.843), ("ee", 2.91),                      # tarah se
       ("plate", 3.027), ("aa", 3.093), ("slight", 3.16), ("aa", 3.227), ("slight", 3.31),  # bana
       ("aa", 3.377), ("ee", 3.477), ("slight", 3.553), ("smile2", 3.62)]                  # ya hai, smile grows
WORD = {0: "La", 4: "ta", 6: "hai", 11: "aaj", 12: "j", 13: "Mu", 15: "mm", 16: "my", 18: "ne", 19: "kuch", 23: "a",
        25: "lag", 27: "ta", 29: "rah", 30: "se", 31: "b", 32: "ba", 34: "na", 36: "ya", 37: "hai", 39: "end, closed smile"}
MOUTH_B = [(T0, "plate")] + [(round(L1 + o, 3), m) for m, o in REL]
assert MOUTH_B[-1][0] <= T1 - 2 / 30 + 1e-3, MOUTH_B[-1]

ev = sorted({round(t, 3) for tr in (FACE, EYES, HAND, CHEW, MOUTH_B) for t, _ in tr if T0 <= t < T1})
keep = []
for t in ev:
    while keep and t - keep[-1] < 2 / 30 - 1e-3:
        keep.pop()
    keep.append(t)
D, TL = {}, []
for t in keep:
    f, e, h = at(FACE, t), at(EYES, t), at(HAND, t)
    if f == "a":
        m = at(CHEW, t)
        name = f"a-{h}-{e}-{m}"
        if name not in D:
            parts = ([EA[e]] if e != "open" else []) + ([PA[m]] if m != "plate" else []) + ([HD[h]] if h != "h0" else [])
            D[name] = lay(A4, *parts)
    else:
        m = at(MOUTH_B, t)
        if m not in PB and m != "plate":
            m = "plate"                                    # smile2 not drawn: keep the plate's closed smile
        name = f"b-{e}-{m}"
        if name not in D:
            parts = ([EB[e]] if e != "open" else []) + ([PB[m]] if m != "plate" else [])
            Bh = blend(B4, HD["h6"][0], HZ, 2.0)              # the bitten piece carries over onto 04b
            D[name] = lay(Bh, *parts)
    beat = ""
    for tr, lab in ((HAND, None), (EYES, "eyes"), (CHEW, "mouth"), (FACE, "face")):
        for tt, x in tr:
            if abs(tt - t) < 1e-3 and tt > T0:
                beat += (BEAT_H.get(x, x) if lab is None else f"{lab} {x}") + "; "
    for i, (m, o) in enumerate(REL):
        if abs(L1 + o - t) < 1e-3:
            beat += f"L1 rel {o:+.3f} {m}" + (f" ({WORD[i]})" if i in WORD else "") + "; "
    if not TL or TL[-1][0] != name:
        TL.append((name, t, beat.strip("; ") or "start"))

for n, Ar in D.items():
    if n.startswith("a-"):
        assert_local(A4, Ar, EYE | MZ | HZM, n)
    else:
        assert_local(B4, Ar, EYE | MZ | HZ, n)

if __name__ == "__main__":
    if sys.argv[1] == "check":
        for e in TL:
            print(f"{e[1]:7.3f} {e[0]:28s} {e[2]}")
        print(len(TL), "entries", len(D), "drawings")
        strip([B4] + [D[k] for k in D if k.startswith("b-open-")], (400, 760, 530, 850), 4, WB / "chk/c44-mouths.png")
        strip([D[k] for k in ("a-h0-open-plate",) if k in D] + [D[k] for k in D if k.startswith("a-h") and "open-plate" in k],
              (200, 700, 560, 990), 1.5, WB / "chk/c44-hands.png")
    else:
        seq = write_shot("44", D, TL); print(len(seq), "entries", len(D), "drawings")
