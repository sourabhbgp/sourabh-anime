"""Shot 04, the boy close, head locked (retimed scene, 2026-12-02: 13.1-17.25). Tracks merged into drawings:
tears fill dry -> wet 13.2-14.5 (stepped, baked per drawing so mouths can change during the fill), inner brows lift
13.4, lips press (holding back) 13.23-13.57, "Koi baat nahi, Mummy." on the SAD wet 04a face, eyes close after it
and the face changes to the 04b smile INSIDE the closed eyes, opens smiling, "Achha tha." and "Sach mein." with mouths
inside the smile, one smiling squint-blink between them. Mouth charts = syllables of the old stem shifted by the
measured take shifts (envelope correlation 0.9999). python s04.py check|build"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from b import *  # noqa

O = WB / "out04"
CB = (220, 760, 620, 1160)
DRY, WET, B4 = plate("art/s3/edits/pre-tears/S3-04a"), plate("S3-04a"), plate("S3-04b")
EYE = ell(312, 940, 64, 46) | ell(492, 918, 60, 44)
BROW = ell(490, 842, 60, 24) | ell(310, 869, 68, 18)
MA = ell(428, 1061, 58, 30)                     # 04a lower face: the whole plate mouth
MB = ell(420, 1046, 66, 30)                     # 04b smile
RING = box(240, 960, 600, 1130) & ~ndi.binary_dilation(MA | MB | EYE, iterations=6)
RINGE = box(240, 990, 600, 1130) & ~ndi.binary_dilation(MA | MB, iterations=6)

T = json.load(open(S3 / "timing-s3.json"))
SH = [s for s in T["shots"] if s["id"] == "04"][0]
T0, T1 = SH["start"], SH["end"]
# take shifts (new stem vs the old one the charts were made on), envelope correlation
SH_L1, SH_L23 = -10.183, -9.784
L1, L2, L3 = 23.88 + SH_L1, 25.41 + SH_L23, 26.41 + SH_L23
FILL = (13.2, 14.5)


def tau(t):
    u = min(1, max(0, (t - FILL[0]) / (FILL[1] - FILL[0]))); return u * u * (3 - 2 * u)


def take(ref, edit, zone, ring=RING, feather=2.0):
    F, info = crop_edit(ref, O / edit, CB, ring, 10)
    print(f"  {edit}: {info}")
    return F, zone, feather


def lay(base, *p):
    out = base.copy()
    for F, z, f in p:
        out = blend(out, F, z, f)
    return out


PA = {"press": take(WET, "a-press.png", MA), "press2": take(WET, "a-press2.png", MA),
      "csmile": take(WET, "a-closed-smile.png", MA)}
PA.update({s: take(WET, f"a-{s}.png", MA) for s in ("slight", "aa", "ee", "o")})
EA = {"half": take(WET, "a-half.png", EYE, RINGE), "closed": take(WET, "a-closed.png", EYE, RINGE)}
BRW = take(WET, "a-brow.png", BROW, RING)
PB = {s: take(B4, f"b-{s}.png", MB) for s in ("slight", "aa", "ee", "o")}
EB = {"half": take(B4, "b-half.png", EYE, RINGE), "closed": take(B4, "b-closed.png", EYE, RINGE)}

# ---- tracks: (time, value)
FACE = [(T0, "a"), (15.2, "b")]                                         # 04b inside the closed eyes
EYES = [(T0, "open"), (14.85, "half"), (14.917, "closed"), (15.4, "half"), (15.467, "open"),
        (16.35, "half"), (16.417, "closed"), (16.5, "half"), (16.567, "open")]          # close, open smiling; squint-blink
BROWS = [(T0, 0), (13.4, 1)]
REL_L1 = [("slight", -.013), ("o", .053), ("ee", .153), ("plate", .253), ("aa", .32), ("slight", .42), ("aa", .553),
          ("ee", .653), ("slight", .72), ("plate", .787), ("ee", .92), ("slight", 1.053), ("plate", 1.12)]
REL_L2 = [("aa", .023), ("slight", .123), ("ee", .19), ("aa", .29), ("slight", .39), ("aa", .457), ("slight", .59),
          ("plate", .657)]
REL_L3 = [("ee", .023), ("aa", .157), ("ee", .257), ("plate", .357), ("ee", .423), ("slight", .523), ("plate", .59)]
MOUTH = ([(T0, "plate"), (13.233, "press2"), (13.3, "press"), (13.5, "press2"), (13.567, "plate")] +
         [(round(L1 + o, 3), m) for m, o in REL_L1] + [(15.05, "csmile")] +
         [(round(L2 + o, 3), m) for m, o in REL_L2] + [(round(L3 + o, 3), m) for m, o in REL_L3])


def at(track, t):
    v = track[0][1]
    for tt, x in track:
        if tt <= t + 1e-6:
            v = x
    return v


ev = sorted({round(t, 3) for tr in (FACE, EYES, BROWS, MOUTH) for t, _ in tr if T0 <= t < T1})
keep = []                                       # events closer than 2 frames: the later (newer state) wins
for t in ev:
    while keep and t - keep[-1] < 2 / 30 - 1e-3:
        keep.pop()
    keep.append(t)
for i in range(int((FILL[1] - FILL[0]) * 15) + 1):      # tear-fill ticks only where no event is within 2 frames
    t = round(FILL[0] + i * 2 / 30, 3)
    if all(abs(t - k) >= 2 / 30 - 1e-3 for k in keep):
        keep.append(t)
keep.sort()
if keep[0] > T0:
    keep.insert(0, T0)
D, TL = {}, []
for t in keep:
    f, e, br, m = at(FACE, t), at(EYES, t), at(BROWS, t), at(MOUTH, t)
    if f == "a":
        q = round(tau(t) / 0.04) * 0.04                     # tear level steps of 4%
        if e != "open":
            q = 1.0
        if m == "csmile" and e == "open":
            m = "plate"
        name = f"a-t{int(round(q * 100)):03d}-b{br}-{e}-{m}"
        if name not in D:
            A = DRY * (1 - q) + WET * q
            parts = ([EA[e]] if e != "open" else []) + ([BRW] if br else []) + ([PA[m]] if m != "plate" else [])
            D[name] = lay(A, *parts)
    else:
        if m in ("csmile", "press", "press2"):
            m = "plate"
        name = f"b-{e}-{m}"
        if name not in D:
            parts = ([EB[e]] if e != "open" else []) + ([PB[m]] if m != "plate" else [])
            D[name] = lay(B4, *parts)
    if not TL or TL[-1][0] != name:
        TL.append((name, t))

TEAR = ndi.binary_dilation(np.abs(DRY - WET).max(2) > 0, iterations=2)
for n, A in D.items():
    assert_local(WET if n.startswith("a-") else B4, A, EYE | BROW | MA | MB | TEAR, n)

if __name__ == "__main__":
    if sys.argv[1] == "check":
        for n, t in TL:
            print(f"{t:7.3f} {n}")
        names = [n for n in ("a-t100-b1-open-plate", "a-t100-b1-open-slight", "a-t100-b1-open-aa", "a-t100-b1-open-ee",
                             "a-t100-b1-open-o") if n in D]
        strip([D[n] for n in names], None, (350, 1000, 500, 1100), 2.5, WB / "c04am.png")
    else:
        seq = write_shot("04", D, TL); print(len(seq), "entries", len(D), "drawings")
