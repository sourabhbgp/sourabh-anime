# Brief: S7 kitchen action, the GIF APPROACH (worker "kgif", Opus). Never call the advisor. Do not commit.
Sourabh (21:5x): try the GIF approach once for the kitchen action (other tries failed; see
`anim/S6-S7/NOTES-SOURABH-v2.md` items 14-23 and `anim/S6-S7/FABLE-BRIEF-S7-KITCHEN-APPROACH.md` "What failed").
Method = memory gif-approach (read it) + the recipe `git show film/01-do-thaliyan:projects/film-01-do-thaliyan/prod/lib/METHOD.md`
(GIF approach section) and the worked example `git show film/01-do-thaliyan:projects/film-01-do-thaliyan/prod/cuts/S1-29-B/NOTES.md`.
1. GUIDE: one `scripts/codex_image.py` job from the approved key `anim/S6-S7/kitchen/frames/P1.png`: a 4x4 sprite sheet,
   16 frames of the SAME locked camera: his RIGHT hand leaves the palms-up pose, goes into the kadhai, pinches a potato,
   her ladle lifts and taps the back of his right wrist, the same hand lifts the potato to his mouth (bite). Only the
   arms/hands/ladle (+ a small lean) move. Physics: `anim/S6-S7/kitchen/PHYSICS-BLOCK.md`.
2. Split the 16 frames; pick the clean ones (8-12 drawings) for one continuous move.
3. Per drawing: a Codex IN-PLACE edit of the SHARP plate P1 ("change ONLY his right arm/hand and her ladle arm; pose as
   image 2"), so every drawing is P1 except the moving parts. Paste only the moving region with ONE fixed feathered
   mask; everything else = P1 pixels (diff 0). Pin the hand position to the guide (known drift ~40 px: correct it).
4. Faces: P1's faces with the lip-sync mouth states ("Dho liye!" him 9.4-10.37, "Chal hat!" her 11.0-11.99; states and
   charts in `anim/S6-S7/kitchen/ib/`); P2/P3 expression changes only as features at a hold. No head movement.
5. Timing: on twos/threes, contacts on the sounds (reach 10.4, tap ~10.9, bite 11.7). Audio for the preview:
   `audio/S6-S7/S6S7-v4-short.wav` (or the E1 version if present) 9.0-12.6.
Deliver `anim/S6-S7/kitchen/gif/` (guide sheet, drawings, mask, chart) and `anim/S6-S7/kitchen/kitchen-gif-preview.mp4`
+ a 12 fps sheet. Time box 30 min. Report in 2 lines. Other workers run in parallel (kvid3, fable7): do not touch their folders.
