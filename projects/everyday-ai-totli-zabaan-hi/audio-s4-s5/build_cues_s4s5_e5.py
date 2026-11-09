#!/usr/bin/env python3
"""Scenes 4 and 5, cue file v7 for film-E5 (2026-11-05): cues v6 untouched except the music, which now runs through all of Scene 4. Sound sheet: board/SOUND-S4-S5.md, section E5.
One continuous score: In This Moment runs on from C17 (A), 3 s crossfade at 56.5 into the same track at 2:30.9 (B, chosen for little repeat of the used part), 3 s crossfade at 77.5 into She Moved Mountains 2:38 (C, the same bars as E1 from 81.90 on).
`level` = the drawn level in dB against A, the mix rides the music to it. Run after build_cues_s4s5_v6.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, "cues-S4S5v6.json"))); c["version"] = "S4S5v7"; S5 = c["s5"]
c["score"] = dict(xf1=[56.5, 59.5], b_track=150.9, xf2=[77.5, 80.5], c_file="music/v3/tracks/sb-she-moved-mountains.mp3", c_track=158.0, out=S5 + 0.5, fade_from=97.8, ride_in=3.0, win=2.0,
  level=[[49.9, -15], [55.4, -24], [59.0, -28], [63.2, -28], [64.6, -25], [68.3, -25], [69.0, -29], [72.9, -30], [73.5, -32], [75.5, -32], [76.8, -28], [80.5, -27], [81.9, -25], [84.6, -19], [85.6, -19], [86.4, -24], [87.4, -35],
         [93.9, -35], [95.4, -25], [95.7, -25], [97.0, -30], [98.5, -33]])
c["qa"]["score_windows"] = dict(call=[73.6, 75.46], gap=[65.0, 68.0], clicks=[59.8, 63.1], cry=[83.9, 87.04], word=[87.74, 92.1], stop=[92.1, 94.0], smile=[94.8, 95.7], dim=[96.5, 98.8])
json.dump(c, open(os.path.join(HERE, "cues-S4S5v7.json"), "w"), indent=1); print(c["version"])
