# Brief: the Scene 1 hold (+0.57 s) in our master AND in Edits (worker "hold57", Opus). Never call the advisor. Do not commit.
Sourabh approved `audio/edits-s1s2/AUDIO-QA.md` (read it all): the S1 > S2 cut moves from 36.433 to 37.000 so it lands
on Dil Ki Khamoshi's tonic; plus its "Fixes 2" (two local dips of the song under his cry, in Edits only).
PART A, our master (no new drawings): `anim/JOIN/join_s1_s5.py` and `join_s1_s7.py`: S1_CUT 36.42 > 37.0 (both fps land on
37.000); the S1 sound `scene1_nomusic()` NEW 36.42 > 37.0 (rain splice + its fade; rain stops on the cut); every later
time shifts +0.542 s (24) / +0.567 s (30): update JOINS.md, plans, the Edits note `thoda-waqt-FULL-for-edits.md`
(S2 > S3 dissolve centre etc.). Scenes: S1 v13, S2 v14, S3 v5g, S4 v5, S5 v6, S6+7 v6 (the newest; another worker
s2lean may later deliver S2 v15: then this join is re-run, keep it scriptable). Rebuild the FULL film 24 + 30 fps
(keep current as *-pre-hold), scripted checks (sync per scene, joins, loudness, black/freeze/flash); a strip of the
new S1 end (36.0-37.0) + the cut. RENDER LOCK (anim/RENDER.lock).
PART B, Edits (MCP `metapilot-native`; nobody else is using Edits now; never share or post; FINAL project read-only):
in project "THODA WAQT S1-S2 CHECK" replace the video with the new S1+S2 cut from the new 30 fps master (0 to the new
S2 > S3 dissolve end), set K3/K4/K5/K6 exactly as AUDIO-QA's table, shift Kadhal Rojave C1a/C1b +0.567 s, apply the
cry dips (K2 0.65; K3 split base/top1/top2 as Fixes 2), keep licensed audio under 60 s, `licensedMusicStatus`, export
to `audio/edits-s1s2/S1S2-edits-export-v2.mp4`, re-run `check_s1s2.py` against the new master cut (songs in, voices,
cry margins, the tonic on the 37.0 cut, tail gone before 39.25, Scene 2 entry/rise, clicks, loudness), update
`listen.html` (v2 on top) and append to `CHECK.md`. Report in 3 lines.
