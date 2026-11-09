#!/usr/bin/env python3
"""S4-L3 = S4-L2 (cues-S4L2.json, built by build_cues_S4L2.py) with three sound-QA fixes (render/new1-qa/SOUND-QA.md #5, #6, #8, 2026-11-09):
 #5 the fingertip tick moves 5.90 -> 6.05 (film-NEW1 34.45): on the glass starting to tip (picture f 1033/1034), not 4 to 5 frames before.
 #6 the steel "tablet from the bowl" tick at 22.15 is dropped (no bowl or pick-up on screen); the sleeve lift stays.
 #8 Wounded 3 dB lower under "Be...ta" (S4 t 26.8 to 34.9): level knots -3 dB there, the -15 knot moved 34.6 -> 34.9 so the
    swell starts after her last voiced run (34.84); the swell knots from 35.6 on are unchanged. Makeup stays fixed at 3.6 dB.
Creator 2026-11-09: "Wounded" starts slowly from the bed struggle shot (STR, 15.7), not at the swallow. The track at the L2 alignment
has two deep rests there (track 49 and 53.5 to 55.7: music would fall 10 to 15 dB under the room bed), so the lead-in is a separate
"music_early" stretch (track 39.05 to 47.3, sustained, mixed by mix_s4l3.py): in over 3 s from 15.7 to about 4 dB over the room, ducked
under her "Be.. be.." call, very low (2 dB less) in the silence after it, rising under the swallow, and handing over at 23.85 to the main
line (L2 alignment, unchanged) on its phrase entry at track 55.75. Note: the lead-in bars are also heard in Scene 6.
Run: .venv-voice/bin/python .../build_cues_S4L3.py && .venv-voice/bin/python .../mix_s4l3.py cues-S4L3.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, "cues-S4L2.json")))
for h in c["hits"]:
    if h["id"] == "tick": h["t"] = 6.05; h["what"] += " (on the glass starting to tip)"
c["hits"] = [h for h in c["hits"] if h["id"] != "tablet"]
lv = {round(t, 2): d for t, d in c["music"]["level"]}
assert lv[26.8] == -19 and lv[34.6] == -15 and lv[35.6] == -12.5
new = []
for t, d in c["music"]["level"]:
    if t == 34.6: new.append([34.9, -15]); continue
    new.append([t, d - 3 if 26.8 <= t <= 34.9 else d])
c["music"]["level"] = new
c["music_early"] = dict(file=c["music"]["file"], pos=39.05, t=15.7, end=23.96, width=0.7, ref=-31, cal=[18.0, 22.0],
    env=[[15.7, -24], [16.5, 3], [17.3, 9], [18.5, 8], [19.2, 2], [20.6, 2], [21.0, 1], [22.1, 1], [23.3, 6], [23.85, 6], [23.95, -60], [23.96, -100]],
    what='"Wounded" from 0:39.05 (the sustained bars before the 0:47.2 phrase), enters very softly on the bed struggle (15.7, 3 s), low and ducked under the call, very low in the silence after it, rising under the swallow, handing over at 23.85 to the main line on its phrase at 0:55.75')
c["version"] = "S4-L3"; c["_note"] = "Built by audio-s4-light/build_cues_S4L3.py from cues-S4L2.json; never edit by hand."
json.dump(c, open(os.path.join(HERE, "cues-S4L3.json"), "w"), indent=1)
print(c["music"]["level"])
