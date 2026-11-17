# Brief: Scene 3 v5f: bring back what was before in two places (worker "s3rev", Opus). Never call the advisor. Do not commit.
Sourabh (23:55) on `anim/JOIN/thoda-waqt-S1-S5-qafix.mp4` (notes at the end of `anim/JOIN/QA-S1-S5.md`): in two places
the new Scene 3 v5e is worse than v5d: "it was better before, just bring back what was before".
1. Film 1:11 (Scene 3 shot 3, after Mother places the thali): v5e's QA fix S14 (her arms + sari slide out as one layer)
   reads as a cutout moving. Bring back v5d's version of that moment exactly.
2. Film 1:37 (Scene 3 tea-stall three-shot, S3-08): the rightmost friend (light blue shirt, friend B) has NO mouth in
   v5e. In v5d his mouth was there. Bring back v5d's friend B face/mouth exactly (keep friend A's new open eyes, S17,
   unless it is what removed B's mouth; then fix so both are right).
Everything else in v5e stays (the other QA fixes in `anim/JOIN/QAFIX-qa23.md`). Builder `anim/S3/build_slideshow_v5e.py`
(imports v5d): make `build_slideshow_v5f.py` that turns those two items back to v5d. Render `S3-slideshow-v5f.mp4` +
`-30fps`; prove with a frame diff: v5f == v5d in those two windows, v5f == v5e elsewhere; audio identical. Then rebuild
`anim/JOIN/thoda-waqt-S1-S5-qafix.mp4` (+30fps) with S3 v5f (`anim/JOIN/join_s1_s5.py`, as worker join8 did; read
JOINS.md), quick checks. RENDER LOCK (anim/RENDER.lock). Report in 2 lines.
