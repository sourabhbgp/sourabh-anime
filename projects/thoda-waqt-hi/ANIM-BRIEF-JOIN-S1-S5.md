# Brief: JOIN Scenes 1 to 5 (worker "join5", Opus). Never call the advisor. Do not commit.
Load `reel-qa`, `sound-mix`. Start from `anim/JOIN/join_s1_s4.py`, `anim/JOIN/JOINS.md`, `anim/JOIN/REPORT.md` (S2 is v12).
Add Scene 5 FINAL (`anim/S5/FINAL.md`): `anim/S5/S5-v2.mp4` (+30fps), the S4 > S5 dissolve exactly as `anim/S5/S4S5-join-v2.mp4`
(its Scene 4 frames re-rendered with the title exit moved earlier: use `anim/S4/build_s4_v4.py` as that join did;
Scene 4's own frames elsewhere unchanged), audio `audio/S5/S5-FINAL-music.wav` on the same clock (Simple Duet continuous
from Scene 3 through 4 into 5's lift; no jump at the join). Make `anim/JOIN/join_s1_s5.py` ->
`anim/JOIN/thoda-waqt-S1-S5.mp4` (+30fps), update `JOINS.md` (a new row for S4 > S5), `watch.html` (a button 3 s before
the S4 > S5 join), and QA every join again (reel-qa: frame by frame + sound across the join, loudness, A/V sync).
Do not change any scene's content. Keep the S1-S4 files. Report in 4 lines.
