# S7 v6 music (STORY v7): v5's level curves (music.py, STORYBOARD-v4 table) from the hand-over on, shifted -3.50; the new
# opening is SILENT (the clang stopped the bed in S6) until O4: the sad piano re-enters very low at 2.90 (0.6 s sine fade
# in) under her POV of the full plate, holds low, then v5's own rise to the talk level (v5 9.30 to 11.80 -> 5.80 to 8.30).
# The strings come back with v5's rise only. Same files, S1's gains; positions from s6s8/bed.py (so S8 and S9 v3 continue
# sample-exact; the jump at S6 5.50 / S7 0.00 falls in silence).
#   python music_v6.py <dur>   (JOIN=1: music-join-v6.wav with 5 ms pre-roll)
import os, sys
sys.path.insert(0, "video-p2/s6s8"); import bed
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 47.95
SHIFT, V5DUR, OFF = 3.50, 51.45, bed.OFF
TALK_P, TALK_S = float(os.environ.get("TALK_P", "-11.0")), float(os.environ.get("TALK_S", "-13.0"))
IN_P, READ_P, PALM_P, PALM_S = (float(os.environ.get(k, v)) for k, v in (("IN_P", "-5.0"), ("READ_P", "3.0"), ("PALM_P", "7.0"), ("PALM_S", "1.0")))
HOLD_S = float(os.environ.get("HOLD_S", "-17.0"))
LOW_P = float(os.environ.get("LOW_P", "-17.0"))     # the very low re-entry under O4 (6 dB under the talk level)
V5 = {"sad-trio.mp3":   [(9.30, OFF), (11.80, TALK_P), (24.54, TALK_P), (25.04, TALK_P + 1.5), (25.64, TALK_P + 1.5), (26.14, TALK_P),
                         (30.60, TALK_P), (31.60, OFF), (41.55, OFF), (42.15, IN_P), (44.95, READ_P), (46.95, PALM_P), (V5DUR, PALM_P)],
      "unraveling.mp3": [(9.30, OFF), (11.80, TALK_S), (30.60, TALK_S), (31.60, OFF), (38.15, OFF), (38.35, HOLD_S), (39.34, HOLD_S),
                         (39.35, OFF), (44.95, OFF), (46.95, PALM_S), (V5DUR, PALM_S)]}
sh = lambda pts: [(round(t - SHIFT, 2), d) for t, d in pts]
EASE = {"sad-trio.mp3":   [(0.0, OFF), (2.90, OFF), (3.50, LOW_P)] + [(5.80, LOW_P)] + sh(V5["sad-trio.mp3"])[1:],
        "unraveling.mp3": [(0.0, OFF)] + sh(V5["unraveling.mp3"])}
EASE = {k: v + ([(DUR, v[-1][1])] if v[-1][0] < DUR else []) for k, v in EASE.items()}
J = os.environ.get("JOIN") == "1"
bed.render("s7v6", DUR, EASE, "video-p2/s7/music-join-v6.wav" if J else "video-p2/s7/music-v6.wav", join=J)
