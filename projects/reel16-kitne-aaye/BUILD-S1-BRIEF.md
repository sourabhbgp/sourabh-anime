# Reel 16 scene 1: animate it (16.0 s), two builders

Never call the advisor. Load `reel-expression`, `continuity-check`, `reel-art`, and the `reel` skill's parts on mouths and rendering. Spec: `director/PLAN-S1.md` (word table, what moves, CHANGE 2 for
S1-07). How the approved hook was made, reuse it: `video/hook/REPORT.md`, `video/hook/work/build_hook.py`, `layers.py`. The hook itself is FINAL, never touched.
Sound is FINAL: `sound/s1/s1-r1.wav`; real word times in `sound/s1/REPORT.md` and measured on `sound/s1/stems/`: they win over the plan's times. SAFETY block of `script/script-v4.txt` binds.
Masters: `board/frames/S1-01..07.png`, read only. Held drawings and layers; no video model, no warps, no rotating part of a still. Faces: locked head, only eyes, brows and mouth change.

## Shots in frames (30 fps, scene time)
01: 0 to 50 | 02: 50 to 121 | 03: 121 to 198 | 04: 198 to 243 | 05: 243 to 298 | 06: 298 to 390 | 07: 390 to 480, plus 12 spare. Soft joins of 6 frames at 121 and 390 only.
Each shot is rendered silent, 1080x1920, as `video/s1/shots/S1-NN.mp4` (near lossless) with 6 extra frames at both ends where they can exist.
- **Builder A: shots 01, 02, 03, then the join, the sound and the report. Builder B: shots 07 first, then 06, 05, 04.** Work only in your own folder, `video/s1/workA` or `workB`. Image jobs: outputs in your
  folder, no `board` key in the job file (two runs on one board crash each other).

## Fix on the way (small, already known)
- A: the red 82 from `board/preview/build_s1.py` on 01, 02 and 03, the same mark on the same place of the paper, under his hand where the hand covers it. 02: the thin pale edge round his hair. 03: Mummy's
  saree to the sage teal of 02, two bangles a wrist if it is easy. 01 and 02: his brows raised in joy, not slanted down.
- B: 07 = **version B, chosen by Sourabh 2026-12-16** (`board/preview/s1-07-AB.png`, source `board/refs/s107-B*.png`; find the one that matches). Cut the boy of B cleanly and lay him over
  `board/refs/s107-far-soft.png` (the same room in S1-06's colours). Keep his face and pose as they are. Add the mustard sleeve band that is missing, where it belongs on that sleeve. Put the finished still into
  Studio as the new `S1-07` first. 05: wall colour as 04. 06 to 07: Papa and the room must not jump or double in the soft join (match the push).
- B: the boy's closed mouth at the end of 07 must read soft and worried, not sly. He never turns to Papa.

## The feeling, in order
03 is the scene: hold the hurt face 0.75 s or more; parents' laugh kind and slower behind him; then his own laugh a breath late (sound at about 6.0), small and put on: the picture must make that tiny sound read as
a laugh, not a cough. Papa is loving in every frame. Everything lives a little (push, steam, one breath), nothing jitters.

## Join, check, report (builder A, when all seven shot files exist)
`video/s1/s1-r1.mp4`: H.264, 1080x1920, 30 fps, exactly 16.0 s, AAC from the final wav. Check: every mouth change against the sound; no head, hair, hand or prop jump inside a shot; gold eye side in every
drawing; hands; no black, repeated or flashing frames; watch at 360 px. Also join `hook-r1.mp4` + scene 1 as `video/s1/hook-plus-s1-r1.mp4` (21.0 s) and check that cut.
Strip of about 24 frames with times: `video/s1/strip-r1.jpg`. `video/s1/REPORT.md` LAST (max 20 lines, honest weak spots). Each builder replies only with its paths.
