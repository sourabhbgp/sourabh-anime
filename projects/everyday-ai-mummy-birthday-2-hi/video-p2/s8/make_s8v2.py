# S8 v2 (2026-10-08, card-rethink/PLAN.md option B): the sweets, 6.00 s (was 4.00): the same four one-camera panels at the
# plan's times (section t 15.60 to 21.60). Stems and render host in video-p2/s8v2/ (v1 in s8/ untouched).
#   python3 video-p2/s8/make_s8v2.py [--dur | --sync]  -> video/compositions/s8v2.html (id s8v2), video-p2/s8v2/foley.txt
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; W2 = HERE.parent / "s8v2"
sys.path.insert(0, str(HERE.parent / "s6s8"))
import scenelib as L

SID, DUR = "s8v2", 6.00
SHOTS = [
    ("tk", "p2s8-two-take",  0.00, 1.50, (1.00, 1.04), (900, 1200), (900, 1150), [], .03, "he takes one katli (plate 2 -> 1); the card is hers"),
    ("fd", "p2s8-two-bite",  1.50, 3.00, (1.00, 1.05), (850, 1000), (850, 1000), [], .03, "the katli to her mouth, the birthday way; a small bite"),
    ("rt", "p2s8-two-feed",  3.00, 4.30, (1.05, 1.08), (650, 900), (650, 900), [], .03, "she puts the rest into HIS mouth"),
    ("lg", "p2s8-two-laugh", 4.30, DUR,  (1.00, 1.03), (850, 1050), (850, 1050), [], .03, "he laughs through it; she smiles; hard cut to S9 v6 (the quiet)"),
]
FOLEY = [(0.45, "video-p2/s9/sfx/spoon-clink.wav", 0.08, "0 0.15 2500", "his fingers lift a katli off the steel plate (soft touch)")]
if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--sync" in sys.argv: L.sync_render(SID, DUR, W2 / "mix.wav", W2 / "render")
    else:
        L.build(SID, DUR, SHOTS, None, "", "S8 v2 0.00 = the end of S7 v8 (the hug). Silent, the warm bed.")
        L.write_foley(W2 / "foley.txt", FOLEY, "make_s8v2.py; S8 v2 scene time")
