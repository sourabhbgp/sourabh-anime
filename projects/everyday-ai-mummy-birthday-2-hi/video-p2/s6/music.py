# S6 music: S5 v3's bed continued unbroken (s6s8/bed.py positions), from S5's END levels (piano +1, strings -1 dB: no
# step), easing LOW over the first second; it THINS from 4.10 (the hesitation) and STOPS DEAD on the clang (5.50,
# 10 ms declick, as the hook). Silence after; S7 v6 brings it back at its own 2.90.
#   python music.py <dur>   (JOIN=1: 5 ms pre-roll for the S5/S6 crossfade, no end guard -> music-join.wav)
import os, sys
sys.path.insert(0, "video-p2/s6s8"); import bed
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 9.20
import subprocess
CLANG = float(subprocess.run(["python3", "video-p2/s6/make_s6.py", "--clang"], capture_output=True, text=True, check=True).stdout)   # draft11 5.50 (FILLER: 4.10)
_C = round(5.50 - CLANG, 2)   # every cue point moves with the clang
# 2026-10-07 (S5 doctor cue sheet): S6 opens at S5 v3's END level per layer (video-p2/s5/s5-end-v3.json, written by
# s5/music_v3.py: EASE + rider), eases -3 dB over 4.10 s (not -4 dB in 1 s), only -3 dB more to 5.40, then the clang.
import json
_E = json.load(open("video-p2/s5/s5-end-v3.json"))["ease_end_plus_rider_db"]
EASE = {f: [(0.0, e), (round(4.10 - _C, 2), e - 3.0), (round(5.40 - _C, 2), e - 6.0), (DUR, e - 6.0)] for f, e in _E.items()}
_L5 = json.load(open("video-p2/s5/s5-end-v3.json"))["S5_end_level_db"]
RIDER = ([(0.0, _L5), (round(4.10 - _C, 2), _L5 - 3.0), (round(5.40 - _C, 2), _L5 - 6.0), (DUR, _L5 - 6.0)], 1.5, 4.0)   # the doctor's S6 targets as deltas from S5's end
J = os.environ.get("JOIN") == "1"
bed.render("s6", DUR, EASE, "video-p2/s6/music-join.wav" if J else "video-p2/s6/music.wav", join=J, cut=CLANG, rider=RIDER)
