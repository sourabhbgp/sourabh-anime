# Brief: the kitchen shoulder, the REAL fix: redraw the arm drawings with one shared shoulder (worker "shoulder2", Fable 5.2).
# Never call the advisor. Do not commit. NO Modal / no video model: images only (scripts/codex_image.py).
Sourabh (00:2x): go ahead with the shoulder fix, there is time. v5 (`anim/S6-S7/S6S7-v5.mp4`) is approved and stays
until your version is clearly better; yours must be a frame-for-frame DROP-IN: same speed, same frame count, same hold
lengths, same contact times, same audio (Sourabh: "we will not change the speed").
Read first: `anim/S6-S7/kitchen/shoulder/RESULT.md` (+ zoom-ab.png): the last attempt measured a 3-6 px up-down bob and a
+-12 px lean of his shoulder between the GIF drawings; shifting the arm layer tore the jacket and doubled her ladle.
Its conclusion: redraw D03, D04, D05 (then D14) with ONE shared shoulder. The move: `anim/S6-S7/kitchen/gif2/`
(READY.md, build_gif2.py, chart.json, draw/, masks/, FACES-FIXED.md, faces2.py), the earlier `kitchen/gif/` (guide,
NOTES.md), P1 `anim/S6-S7/kitchen/frames/P1.png`, physics `kitchen/PHYSICS-BLOCK.md`.
Do:
1. Pick the reference shoulder (P1's, or the steadiest drawing's): torso, shoulder line, collar, jacket folds.
2. Redraw the drifting drawings (D03, D04, D05, D14, any other you measure) as Codex IN-PLACE edits of the plate
   that already carries that reference shoulder: "change ONLY his right forearm and hand to the pose in image 2"
   (image 2 = the current drawing), so the shoulder/upper torso stay the reference's pixels. Fresh job per drawing.
   Her ladle from gif2's drawing for that frame (one ladle only).
3. Rebuild the window with gif2's exact timing and layers (faces/lip sync, room = P1 diff 0); measure the shoulder
   track before/after (target: smooth, no jitter; only the lean a reach needs).
4. Check at 3x zoom: jacket continuous, five fingers, thumb side, ladle single, no seams.
Deliver `anim/S6-S7/kitchen/shoulder2/compare.mp4` (v5 | new, with sound, + phone), the shoulder plot, and a drop-in
(frames + hook) the builder can swap in. Do NOT touch v5/gif2 files. RENDER LOCK (anim/RENDER.lock) for renders.
Time box 60 min. Report in 2 lines.
