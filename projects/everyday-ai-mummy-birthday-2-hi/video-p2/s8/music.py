# S8 music: S7's end bed held flat (piano PALM_P +7, strings PALM_S +1 dB, as s7/music.py ends), positions from
# s6s8/bed.py so S9 v3's music.py (which continues at P5END + 1544/30) follows sample-exact. No fades.
#   python music.py <dur>   (JOIN=1: music-join.wav with 5 ms pre-roll)
import os, sys
sys.path.insert(0, "video-p2/s6s8"); import bed
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 4.00
PALM_P, PALM_S = float(os.environ.get("PALM_P", "7.0")), float(os.environ.get("PALM_S", "1.0"))
EASE = {"sad-trio.mp3": [(0.0, PALM_P), (DUR, PALM_P)], "unraveling.mp3": [(0.0, PALM_S), (DUR, PALM_S)]}
J = os.environ.get("JOIN") == "1"
bed.render("s8", DUR, EASE, "video-p2/s8/music-join.wav" if J else "video-p2/s8/music.wav", join=J)
