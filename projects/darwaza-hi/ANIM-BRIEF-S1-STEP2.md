# Brief: Scene 1, video step 2 (make it alive)

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or approved frames (new drawings go in
`projects/darwaza-hi/anim/S1/` subfolders, never in board/frames). Another builder is working in `anim/S2/`: do not touch it.

Sourabh approved Scene 1's step 1 (`anim/S1/S1-slideshow-v1.mp4`, `S1-TIMING.md`), its board and its audio
(`audio/S1/S1-mix.wav`, music A, `timing.json`). Step 2 = lip sync, in-betweens, alive faces, motion. Keep the cut,
timing and audio exactly as approved. Finish the whole scene, QA it, then report once.

## Read first
- How the Hook's step 2 was done (approved): `anim/H/STEP2-NOTES.md`, `anim/H/build_step2.py`, `anim/H/hlib.py`, its
  brief `ANIM-BRIEF-H-STEP2.md`. Last reel's method: `projects/thoda-waqt-hi/ANIM-BRIEF-S1-LIPSYNC.md`,
  `ANIM-BRIEF-S1-MOTION.md`. GIF approach (body actions with contact or weight): `projects/film-01-do-thaliyan/prod/lib/METHOD.md`.
- Skills: `reel-art`, `reel-expression`, `hand-action`, `continuity-check`, `reel-qa`.

## What to do
1. Lip sync on every talking shot (her 4 lines, his 3), 4 clear mouths per face, head locked; faces per line.
2. The hand actions that the sounds already mark become real motion (GIF approach for contact moves): the naap pats on
   his shoulders, the sweater lifted out of the suitcase and hung on the chair, the collar fix, touching her feet,
   her hand slipping off his head, his hand lifting back over his shoulder, the door shutting.
3. Eyes open when she laughs or smiles (Sourabh's rule): in S1-07 her laugh has closed eyes; fix it with an
   eyes-only edit in the animation if it does not shake. Blinks only at changes. No camera shake. No crossfade ghosts
   where a real in-between is needed.
4. Output: `anim/S1/S1-step2-v1.mp4` (same length and audio) and `HS1-step2-joined-v1.mp4` (Hook step 2 + this),
   `STEP2-NOTES.md`, watch.html updated. Run `reel-qa`, fix what fails. Report in under 8 lines with the URL. Then stop.
No em-dashes.
