# Director/editor brief: trim the long pause in Scene 2 (worker "trim2", Opus). Never call the advisor. Do not commit.

Load `reel-direction`, `sound-mix`, `reel-qa`. Sourabh (watching the S1-S4 join, `anim/JOIN/thoda-waqt-S1-S4.mp4` at
about 0:55, = Scene 2 time ~18.5 s): after Mom sits beside him and puts her hand on his shoulder, there is too long a
pause (he feels 5 to 7 s) before he puts his head on her shoulder. "Can we reduce a few seconds here?"
Read `anim/S2/REPORT-v11.md`, `anim/S2/timing-shots-v11.json`, `anim/S2/build_slideshow_v11.py`, Scene 2's audio and
timing (`audio/S2/`, its timing.json and mix script), `LEARNINGS.md` (hold 1 to 2 s after an emotional action lands;
emotion = held frames, but not dead time), and the join builder `anim/JOIN/join_s1_s4.py`.
1. Diagnose: list every shot/hold from Mom sitting down to his head on her shoulder (times, what moves, what is heard:
   lines, sobs, music). Say where the dead time is.
2. Propose a trim of about 2 to 4 s (where exactly, why it keeps the emotion: the hand landing must still land, his
   decision to lean must still read; keep the held-in sobs that matter). Write it to `anim/S2/TRIM-PROPOSAL.md` and
   report it in 5 lines, then WAIT for the orchestrator's go.
2. After the go: make S2 v12 (picture + audio cut together, no jump in the voice, sobs, room tone; the window layer and
   AniSora shoulders continuous; blinks still inside swaps), re-run the S1-S4 join (`join_s1_s4.py` with v12), QA the
   trimmed area and both joins frame by frame, update `anim/JOIN/` outputs. Report in 4 lines.
