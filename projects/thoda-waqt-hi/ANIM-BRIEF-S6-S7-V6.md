# Brief: Scenes 6+7 v6 = v5 with the approved shoulder drop-in, then the full film (worker "build6", Opus). Never call the advisor. Do not commit.
Sourabh (00:5x) approved `anim/S6-S7/kitchen/shoulder2/` (RESULT.md: the drop-in = `frames24/` + `chart.json` + `hook.py`,
same frames/timing as gif2). Make `S6S7-v6.mp4` + `-30fps` + `S5S6-join-v6.mp4` = v5 exactly (`render_v5.sh`,
`build_s6s7.py --v5`, audio `audio/S6-S7/S6S7-v7-E1walk.wav`) with the kitchen hook swapped from gif2 to shoulder2.
Prove: frames outside the seven redrawn drawings identical to v5; audio identical. 30 fps: if the drop-in only has
24 fps frames, build the 30 fps the same way v5's 30 fps was built (check render_v5.sh) so the 30 fps file gets the same
drawings. Then the FULL film again (`anim/JOIN/join_s1_s7.py`, as join8 did; read JOINS.md/REPORT.md top): S1 v12,
S2 v14, S3 v5f, S4 v5, S5 v6, S6+7 v6 -> `anim/JOIN/thoda-waqt-FULL.mp4` + `-30fps` (keep the current as *-v5film),
scripted checks, update JOINS/REPORT/watch.html and the Edits note. RENDER LOCK (anim/RENDER.lock). No Modal.
Report in 2 lines.
