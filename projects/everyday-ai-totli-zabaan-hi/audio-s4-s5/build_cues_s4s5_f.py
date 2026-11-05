#!/usr/bin/env python3
"""Scenes 4 and 5, cue files v8, v9, v10 for the music-F versions (board/MUSIC-F-BRIEF.md, 2026-11-06). Cues v7 untouched except the music:
"score" is replaced by "score_f" (mix_s4s5.py): In This Moment runs on from C17 at the join, a 3 s equal-power crossfade into the new track
after 49.90, then the new track to the end of the film (112.90), partly ridden (`ride`, 3 s window) to one drawn level (dB against A).
Louder than E5 by design: A-11 in gaps, about 10 dB under each line, A-7 on the smile and the dim room, music through Scene 5,
held down to A-21 under his phone's club track (99.5 to 103.33) so the party still reads, back up after the cut.
Run after build_cues_s4s5_e5.py: build_cues_s4s5_f.py, then mix_s4s5.py cues-S4S5v8.json (v9, v10), then final_film.py S4S5v8 F1 (F2, F3)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
LEVEL = [[49.9, -16], [53.5, -12], [58.5, -11], [59.5, -14], [63.2, -14], [64.2, -11], [68.6, -11], [69.2, -12], [72.8, -12],
         [73.4, -12.5], [75.6, -12.5], [76.8, -11], [79.2, -11], [79.7, -13], [81.4, -13], [82.0, -13], [83.6, -13], [87.1, -13],
         [87.6, -16], [92.0, -16], [93.0, -11], [94.0, -8], [95.0, -7], [98.3, -7], [100.2, -21], [103.3, -21],
         [104.0, -12], [105.4, -12], [105.9, -14], [106.6, -14], [107.6, -10], [111.0, -9]]
V = {"S4S5v8": [dict(file="music/tracks/main-echoes.m4a", pos=186.0, xf=[51.0, 54.0]), dict(file="music/tracks/main-echoes.m4a", pos=337.0, xf=[100.0, 103.0])],
     "S4S5v9": [dict(file="music/v4/tracks/km-wounded.mp3", pos=54.0, xf=[51.0, 54.0]), dict(file="music/v4/tracks/km-wounded.mp3", pos=181.0, xf=[100.0, 103.0])],
     "S4S5v10": [dict(file="music/v3/tracks/wc-grieg-aases-death-musopen.ogg", pos=71.0, xf=[51.0, 54.0])]}
OVR = {"S4S5v10": {87.6: -17.5, 92.0: -17.5}}   # Grieg is denser under the word: 1.5 dB more room for it on the phone
for v, segs in V.items():
    c = json.load(open(os.path.join(HERE, "cues-S4S5v7.json"))); c["version"] = v; del c["score"]
    c["score_f"] = dict(segments=segs, seg_ref=-15, ride=0.75, win=3.0, gmax=12, ride_in=3.0, level=[[t, OVR.get(v, {}).get(t, d)] for t, d in LEVEL], fade_from=109.9, fade_db=-30, out=c["t1"])
    c["qa"]["score_windows"] = dict(open=[52.0, 58.5], clicks=[59.8, 63.1], gap=[65.0, 68.0], call=[73.6, 75.46], empty=[76.0, 79.0], swallow=[79.8, 81.3], cry=[83.9, 87.04], word=[87.74, 92.1],
                                    stop=[92.1, 94.0], smile=[94.0, 95.7], dim=[96.0, 99.0], club=[99.6, 103.2], hold=[103.9, 105.8], after_fall=[107.0, 110.0], end=[110.0, 111.5])
    json.dump(c, open(os.path.join(HERE, f"cues-{v}.json"), "w"), indent=1); print(v)
