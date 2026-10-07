# Generates video/compositions/s8.html and video-p2/s8/foley.txt (part 2, S8 SHORT: the kaju katli; STORY v7, silent).
#   python3 video-p2/s8/make_s8.py [--dur | --sync]
# Plan: video-p2/s6s8/STORYBOARD.md "S8 SHORT" (art names as delivered, s6s8/make_art.py PANELS: storyboard C2 'feed'
# = file p2s8-bite, C3 'return' = file p2s8-feed). No lines, no lip flap; foley only; S7's end bed runs on into S9.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "s6s8"))
import scenelib as L

SID, DUR = "s8", 4.00
# v2 (2026-10-07, after REVIEW-1 #2 #7 #8): the four beats from ONE camera (p2s8-two-*): the card, katli and camera now
# match; v1 (the C1/E7 insert + the mixed-camera two-shots) is in SHOTS_V1 below for reference.
SHOTS = [
    ("tk", "p2s8-two-take",  0.00, 1.10, (1.00, 1.04), (900, 1200), (900, 1150), [], .03, "C1': he takes one katli from the plate on the chest"),
    ("fd", "p2s8-two-bite",  1.10, 2.20, (1.00, 1.06), (850, 1000), (850, 1000), [], .03, "C2': the katli to her mouth, the birthday way; a small bite"),
    ("rt", "p2s8-two-feed",  2.20, 3.10, (1.06, 1.09), (650, 900), (650, 900), [], .03, "C3': she puts the rest into HIS mouth"),
    ("lg", "p2s8-two-laugh", 3.10, DUR,  (1.00, 1.03), (850, 1050), (850, 1050), [], .03, "C4': he laughs through it, hand on his mouth; she smiles, looks at the card; hard cut to S9 v2 w1"),
]
SHOTS_V1 = [  # (sid, panel, t0, t1, (s0, s1), centre from, centre to [panel px], layers [(panel, t0, t1)], cool, note)
    ("tk", "p2s8-take",  0.00, 1.10, (1.00, 1.04), (700, 1250), (700, 1250), [("p2s8-take-b", 0.70, 0.70)], .03,
     "C1: he lifts the dome, picks one katli; her hands hold the card at the edge; E7 hard swap 0.70: dome back on, katli up"),
    # REVIEW-1 #8: C3 (p2s8-feed) is a different camera; until its EDIT of C2 exists, C2 is held as ONE shot and the push
    # travels from her mouth toward him (whole panel only). Restore the rt row when p2s8-feed is redrawn as an edit of C2:
    # ("rt", "p2s8-feed",  2.20, 3.10, (1.08, 1.10), (650, 950), (650, 950), [], .03, "C3: she puts the rest into HIS mouth"),
    ("fd", "p2s8-bite",  1.10, 3.10, (1.00, 1.10), (950, 1000), (720, 950), [], .03, "C2 held: the katli to her mouth, a small bite; the push drifts to him"),
    ("lg", "p2s8-laugh", 3.10, DUR,  (1.00, 1.03), (800, 1100), (800, 1100), [], .03, "C4: he laughs through it, hand on his mouth; she smiles, looks at the card; hard cut to S9 v2 w1"),
]
FOLEY = [
    (0.45, "video-p2/s9/sfx/spoon-clink.wav", 0.08, "0 0.15 2500", "his fingers lift a katli off the steel plate (soft touch)"),
]
if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--sync" in sys.argv: L.sync_render(SID, DUR, HERE / "mix.wav", HERE / "render")
    else:
        L.build(SID, DUR, SHOTS, None, "", "S8 0.00 = the end of S7 v6 (pov-grin). Silent.")
        L.write_foley(HERE / "foley.txt", FOLEY, "make_s8.py; S8 scene time")
