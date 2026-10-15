# S8 v2 (2026-10-08, card-rethink/PLAN.md option B): the sweets, 6.00 s (was 4.00): the same four one-camera panels at the
# plan's times (section t 15.60 to 21.60). Stems and render host in video-p2/s8v2/ (v1 in s8/ untouched).
#   python3 video-p2/s8/make_s8v2.py [--dur | --sync]  -> video/compositions/s8v2.html (id s8v2), video-p2/s8v2/foley.txt
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; W2 = HERE.parent / "s8v2"
sys.path.insert(0, str(HERE.parent / "s6s8"))
import scenelib as L

# tight (2026-10-08, version four): every beat kept, shorter: tk 1.50 -> 1.10, fd 1.50 -> 1.20, rt 1.30 -> 1.00, lg 1.70 -> 1.30
# (6.00 -> 4.60); the katli touch and the bed's fade (his laugh, 0.23 into lg) follow. S8_TIGHT=0 = v2 draft1.
import os
TIGHT = os.environ.get("S8_TIGHT", "1") == "1"
FILLER = __import__("os").environ.get("FILLER") == "1"   # FILLER-CUT.md #15 (version five): tk 1.10 -> 0.60
D_ = ((0.60 if FILLER else 1.10), 1.20, 1.00, 1.30) if TIGHT else (1.50, 1.50, 1.30, 1.70)
B_ = [0.0]
for _d in D_: B_.append(round(B_[-1] + _d, 2))
SID, DUR = "s8v2", B_[-1]
FADE0 = round(B_[3] + 0.23, 2)   # the bed starts its 3.50 s fade on his laugh (v2 4.53)
SHOTS = [
    ("tk", "p2s8-two-take",  B_[0], B_[1], (1.00, 1.04), (900, 1200), (900, 1150), [], .03, "he takes one katli (plate 2 -> 1); the card is hers"),
    ("fd", "p2s8-two-bite",  B_[1], B_[2], (1.00, 1.05), (850, 1000), (850, 1000), [], .03, "the katli to her mouth, the birthday way; a small bite"),
    ("rt", "p2s8-two-feed",  B_[2], B_[3], (1.05, 1.08), (650, 900), (650, 900), [], .03, "she puts the rest into HIS mouth"),
    ("lg", "p2s8-two-laugh", B_[3], DUR,  (1.00, 1.03), (850, 1050), (850, 1050), [], .03, "he laughs through it; she smiles; hard cut to S9 v6 (the quiet)"),
]
# V3 (2026-10-08, Sourabh): the repeated shy beat goes: S8's laugh shot (lg: his face rub) is dropped, S9's quiet (his head
# scratch) keeps the beat; the bed's 3.50 s fade keeps its place against the scene end (1.07 s before it)
if __import__("os").environ.get("V3") == "1" and FILLER:
    SHOTS = [r for r in SHOTS if r[0] != "lg"]; DUR = SHOTS[-1][3]; FADE0 = round(DUR - 1.07, 2)
FOLEY = [((0.25 if FILLER else 0.35) if TIGHT else 0.45, "video-p2/s9/sfx/spoon-clink.wav", 0.08, "0 0.15 2500", "his fingers lift a katli off the steel plate (soft touch)")]
if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--fade" in sys.argv: print(f"{FADE0:.2f}")
    elif "--sync" in sys.argv: L.sync_render(SID, DUR, W2 / "mix.wav", W2 / "render")
    else:
        L.build(SID, DUR, SHOTS, None, "", "S8 v2 0.00 = the end of S7 v8 (the hug). Silent, the warm bed.")
        L.write_foley(W2 / "foley.txt", FOLEY, "make_s8v2.py; S8 v2 scene time")
