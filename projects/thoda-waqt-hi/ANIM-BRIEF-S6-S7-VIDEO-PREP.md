# Brief: Scenes 6 + 7 VIDEO, in parallel with the audio (worker "vid67", Opus). Never call the advisor. Do not commit.

Sourabh: start the video now, do not wait for the audio. Another worker ("build67") is making the audio in
`audio/S6-S7/` right now (lines, laughs, sound, Simple Duet's ending). Build everything that does NOT depend on the final
audio now, on the PLAN's clock (`board/S6-S7-PLAN.md`), so only the timing sync is left when the audio lands.
Read `ANIM-BRIEF-S6-S7.md` (the video part), `board/S6-S7-PLAN.md`, `board/S6-S7-CAMERAS.md`, the "Scenes 6 and 7"
section of `board/DETAILS.md`, `LEARNINGS.md`, and the Scene 5 v2 method (`anim/S5/build_s5_v2.py`, `anim/S5/faces2/`).
Approved frames: `board/frames/S6-*.png`, `S7-*.png` (13). Outside plates are Scene 1's own pixels (S6-01, S7-03x).
## Now (no audio needed)
1. `anim/S6-S7/build_s6s7.py`: cuts, holds, camera moves (the slow pull-back to the final wide), the join in from Scene
   5's out-handle (Scene 5 v2's last frames), on the plan's clock, with a `timing` file the audio will later overwrite.
2. Mouth sets per face (drawn states from tight crops, one fixed mask; Scene 5 v2 method): him at the gate/door/kitchen
   shots where he speaks (closed, slight, aa, o/u, ee, smile), Mother (closed, slight, aa, o, ee, smile) and the LAUGH
   whole-face states for both (closed smile, half, wide open: his open laugh, her first laugh, clearly seen).
3. Motion design layers: the wet lane (drips, the kneel-spot puddle ripple, reflections shimmer), the porch lamp, birds
   settling, the kitchen (stove flame, steam from the kadhai, the ladle), the warm window in the final wide; no wind on
   hair/cloth, no part warps; blinks only inside picture changes.
4. A first render on a TEMP clock with silent/placeholder audio (`work/S6S7-prep.mp4`) to check picture and motion.
## When the audio is approved (watch for `audio/S6-S7/timing.json` + Sourabh's OK via the orchestrator)
Re-time cuts to the audio clock, lip sync per syllable, laughs on the bursts, full reel-qa, `S6S7-v1.mp4` (+30fps),
`REPORT-v1.md`, `watch.html`. Report in 4 lines at each stage (prep done; final done).
