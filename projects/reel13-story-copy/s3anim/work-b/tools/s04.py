"""Shot 04, the boy close, head locked (retimed scene 13.1-17.25). FIX ROUND 1 (2026-12-02, QA HALF1-V1 VISUAL #1 #2,
TECH #6 #7); the pre-fix script is work-b/fix1/s04.orig.py.
- ONE face for the whole shot: the wet sad 04a plate (worried brows, wet eyes). The forced smile is drawn on THAT face
  (a small pressed smile, brows still up, eyes wet), so it can never read as a happy grin and there is no face jump
  (the old 04b smiling plate is no longer used).
- Tears that read at phone size: the eye zone of every wet drawing comes from fix1/w2-* (a bright pooled water line
  along both lower lids, big catch lights, wet lashes; no red). Dry -> wet fill 13.2-14.5 as before. One tear gathers
  at the outer end of the picture-left lower lid during the blink before "Sach mein" (open from 16.567 = w2-tear).
- Eyes close after "Koi baat nahi, Mummy" with the mouth FLAT (a swallow: lips press while the eyes are shut), they
  reopen wet and flat, and only then the corners rise (fs-mid, then the forced smile fs-closed).
- Lip sync charted from the stem (S3-voice.wav, 20 ms bands), shapes 1 frame ahead, closed on every m and b:
  L1 K-oi 13.70-13.88, b 13.90, aat 13.96-14.06, t 14.08-14.14, na-hi 14.16-14.28, M 14.30-14.40, u 14.42-14.46,
  mm 14.48-14.56, y 14.58-14.68. L2 A 15.62-15.70, ch 15.72-15.84, ha 15.86-15.96, t 15.98, ha 16.00-16.16.
  L3 S 16.62-16.72, a 16.74-16.80, ch 16.84-16.92, m 16.94-16.98, ei 17.00-17.06, n 17.08.
python s04.py check|build"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from b import *  # noqa

O = WB / "out04"; FX = WB / "fix1"
CB = (220, 760, 620, 1160)
DRY, WET = plate("art/s3/edits/pre-tears/S3-04a"), plate("S3-04a")
EYE = ell(312, 945, 76, 56) | ell(492, 922, 70, 52)            # wider than before: the water lines and the tear
BROW = ell(490, 842, 60, 24) | ell(310, 869, 68, 18)
MA = ell(428, 1061, 60, 32)                                     # the whole plate mouth
RING = box(240, 980, 600, 1140) & ~ndi.binary_dilation(MA | EYE, iterations=6)
RINGE = box(240, 1000, 600, 1140) & ~ndi.binary_dilation(MA, iterations=6)
RINGM = box(240, 760, 600, 1000) & ~ndi.binary_dilation(EYE | BROW, iterations=6)   # mouth edits align on the eyes' surroundings too

T = json.load(open(S3 / "timing-s3.json"))
SH = [s for s in T["shots"] if s["id"] == "04"][0]
T0, T1 = SH["start"], SH["end"]
FILL = (13.2, 14.5)


def tau(t):
    u = min(1, max(0, (t - FILL[0]) / (FILL[1] - FILL[0]))); return u * u * (3 - 2 * u)


def take(path, zone, ring=RING, feather=2.0):
    F, info = crop_edit(WET, path, CB, ring, 10)
    print(f"  {path.name}: {info}")
    return F, zone, feather


def lay(base, *p):
    out = base.copy()
    for F, z, f in p:
        out = blend(out, F, z, f)
    return out


def pick(new, old):
    return new if new.exists() else old


# mouths (on the wet 04a face; mouth zone only)
PM = {"press": take(O / "a-press.png", MA), "press2": take(O / "a-press2.png", MA)}
PM.update({s: take(O / f"a-{s}.png", MA) for s in ("slight", "ee", "o")})
PM["aa"] = take(pick(FX / "a-aa2.png", O / "a-aa.png"), MA)                       # TECH #6: taller open
FS = FX / "fs-closed.png"
if FS.exists():                                                                   # the forced smile set
    PM.update({k: take(FX / f"{k}.png", MA) for k in ("fs-closed", "fs-mid", "fs-slight", "fs-aa", "fs-ee")
               if (FX / f"{k}.png").exists()})
# eyes: open wet (w2-open), tear, half, closed; each falls back to the old drawing while the new one is missing
EO = take(FX / "w2-open.png", EYE, RINGE) if (FX / "w2-open.png").exists() else None
WET2 = lay(WET, EO) if EO else WET
EYES_D = {"half": take(pick(FX / "w2-half.png", O / "a-half.png"), EYE, RINGE),
          "closed": take(pick(FX / "w2-closed.png", O / "a-closed.png"), EYE, RINGE)}
if (FX / "w2-tear.png").exists():
    EYES_D["tear"] = take(FX / "w2-tear.png", EYE, RINGE)
BRW = take(O / "a-brow.png", BROW, RING)
FALLBACK = {"fs-closed": "press2", "fs-ee": "ee", "fs-aa": "aa", "fs-slight": "fs-ee", "fs-mid": None}
for k in ("fs-closed", "fs-ee", "fs-aa", "fs-slight", "fs-mid"):                   # fallbacks while a drawing is missing
    if k not in PM and FALLBACK[k]:
        PM[k] = PM[FALLBACK[k]]
MOUTH_FIX = {"fs-mid": "plate"} if "fs-mid" not in PM else {}

# ---- tracks: (time, value)
EYES = [(T0, "open"), (14.85, "half"), (14.917, "closed"), (15.2, "half"), (15.267, "open"),
        (16.35, "half"), (16.417, "closed"), (16.5, "half"), (16.567, "tear")]
BROWS = [(T0, 0), (13.4, 1)]
MOUTH = [(T0, "plate"), (13.233, "press2"), (13.3, "press"), (13.5, "press2"), (13.567, "plate"),
         # "Koi baat nahi, Mummy."
         (13.667, "o"), (13.8, "ee"), (13.867, "plate"), (13.933, "aa"), (14.067, "slight"), (14.133, "aa"),
         (14.2, "ee"), (14.267, "plate"), (14.4, "o"), (14.467, "plate"), (14.567, "ee"), (14.7, "slight"),
         (14.767, "plate"),
         # eyes shut, mouth flat: the swallow (lips press), then flat as they reopen; the corners rise only after
         (14.983, "press2"), (15.05, "press"), (15.133, "press2"), (15.2, "plate"), (15.333, "fs-mid"),
         (15.4, "fs-closed"),
         # "Achha tha."
         (15.6, "fs-aa"), (15.733, "fs-ee"), (15.833, "fs-aa"), (15.933, "fs-slight"), (16.0, "fs-aa"),
         (16.167, "fs-slight"), (16.233, "fs-closed"),
         # "Sach mein."
         (16.6, "fs-ee"), (16.7, "fs-aa"), (16.8, "fs-ee"), (16.9, "fs-closed"), (16.967, "fs-ee"),
         (17.067, "fs-slight"), (17.133, "fs-closed")]


def at(track, t):
    v = track[0][1]
    for tt, x in track:
        if tt <= t + 1e-6:
            v = x
    return v


ev = sorted({round(t, 3) for tr in (EYES, BROWS, MOUTH) for t, _ in tr if T0 <= t < T1})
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
    e, br, m = at(EYES, t), at(BROWS, t), at(MOUTH, t)
    m = MOUTH_FIX.get(m, m)
    if e == "tear" and "tear" not in EYES_D:
        e = "open"
    q = round(tau(t) / 0.04) * 0.04 if e == "open" else 1.0      # tear level steps of 4%
    name = f"a-t{int(round(q * 100)):03d}-b{br}-{e}-{m}"
    if name not in D:
        A = DRY * (1 - q) + WET2 * q
        parts = ([EYES_D[e]] if e != "open" else []) + ([BRW] if br else []) + ([PM[m]] if m != "plate" else [])
        D[name] = lay(A, *parts)
    if not TL or TL[-1][0] != name:
        TL.append((name, t))

TEAR = ndi.binary_dilation(np.abs(DRY - WET).max(2) > 0, iterations=2)
for n, A in D.items():
    assert_local(WET, A, EYE | BROW | MA | TEAR, n)

if __name__ == "__main__":
    if sys.argv[1] == "check":
        for n, t in TL:
            print(f"{t:7.3f} {n}")
        print(len(TL), "entries", len(D), "drawings")
    else:
        seq = write_shot("04", D, TL); print(len(seq), "entries", len(D), "drawings")
