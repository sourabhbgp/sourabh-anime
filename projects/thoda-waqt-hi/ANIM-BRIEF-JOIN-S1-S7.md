# Brief: the FULL FILM join, Scenes 1 to 7 (worker "join7", Opus). Never call the advisor. Do not commit.

Load `reel-qa`, `sound-mix`. Start from `anim/JOIN/join_s1_s5.py`, `JOINS.md`, `REPORT.md`. Scenes 6+7 are being
finished right now by other workers (`anim/S6-S7/`: `S6S7-v1.mp4` will land with `REPORT-v1.md`; audio
`audio/S6-S7/S6S7-FINAL-music.wav` + `timing.json` are approved; the S5 > S6 join is in its builder, from Scene 5 v2's
out-handle).
1. NOW: write `anim/JOIN/join_s1_s7.py` (S1..S5 as join_s1_s5, then the S5 > S6 join exactly as the S6-S7 builder
   designs it, then S6-S7 to its end: the film ends on the picture with Simple Duet's chord ringing, no fade to black
   beyond what the scene does). Test it on the current prep render (`anim/S6-S7/work/S6S7-prep.mp4`) at low cost
   (e.g. only the last 25 s) to prove the join code; do not do a full render yet.
2. WHEN `anim/S6-S7/REPORT-v1.md` exists (poll every 2 min, up to 90 min): full render `anim/JOIN/thoda-waqt-FULL.mp4`
   (+30fps), update `JOINS.md` (all 6 joins), `watch.html` (a button 3 s before each join + the ending), full reel-qa
   (every join frame by frame + sound, A/V sync, loudness, the ending). Also write `anim/JOIN/thoda-waqt-FULL-for-edits`
   note: the 30fps file is the one Edits will import. One render at a time (16 GB Mac). Report in 4 lines.
