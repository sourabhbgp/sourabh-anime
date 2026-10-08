# S8 v2 music: S7 v8 ends on the piano back at READ_P (+3) and the strings at -4 dB; here both rise to the warm level
# (piano PALM_P +7, strings PALM_S +1) over the first 1.5 s and hold. Positions from s6s8/bed.py (S9 v6 continues).
#   python music.py <dur>   (JOIN=1: music-join.wav with 5 ms pre-roll)
import os, sys
sys.path.insert(0, "video-p2/s6s8"); import bed
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 6.00
import subprocess
FADE0, FADE = float(subprocess.run(["python3", "video-p2/s8/make_s8v2.py", "--fade"], capture_output=True, text=True, check=True).stdout), 3.50   # (v2 4.53; tight 3.53: from make_s8v2.py)   # (creator, 2026-10-08) the bed fades out over 3.50 s from his laugh (reel about 135.9) into the quiet:
                           # equal-power, across the S8/S9 join (S9 v7's music.py takes the rest, 0.00 to 2.03)
EASE = {"sad-trio.mp3": [(0.0, 3.0), (1.5, 7.0)] + bed.eqp(FADE0, FADE, 7.0, FADE0, DUR),
        "unraveling.mp3": [(0.0, -4.0), (1.5, 1.0)] + bed.eqp(FADE0, FADE, 1.0, FADE0, DUR)}
J = os.environ.get("JOIN") == "1"
bed.render("s8", DUR, EASE, "video-p2/s8v2/music-join.wav" if J else "video-p2/s8v2/music.wav", join=J)
