# Brief: MASTER FIXER, Scene 1 set masters (fix round 1)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do
not commit, do not switch branches). Do NOT call the advisor tool. Do NOT start any checker agent (the main session
does). No em-dashes. Load the `reel-art` and `continuity-check` skills.

The independent checker failed 19 of 23 set masters: read `prod/masters/check-masters.md` (Fix column per item). The
masters, their prompts (`jobs-waveA.json`, `jobs-waveB.json`, built by `make_waveA.py`) and the approved floor plan
`prod/masters/WIDE-N.png` are in `prod/masters/`. Stage sheet `board/STAGE-SHEET.md`, plan `director/PRODUCTION-S1.md` 3A.

## Why they failed (fix the cause, not only the picture)
1. WIDE-N (the whole house) was attached to EVERY job, so close and lane cameras drew the whole house (FACE-N, DOG-N,
   ROOSTER, PUMP's second cluster). Attach WIDE-N only to cameras that show the verandah row; lane and close cameras get
   their board panel and the style ref only, and the prompt says what is NOT in the picture.
2. The board panels carry old states (plates, lota spots, the milkman's shoulder, the moth shadow). Say every state in
   words and say "the storyboard panel is for camera and composition only, ignore its props".

## Decisions (apply everywhere, and write them into `board/STAGE-SHEET.md` under the Lota line)
- MORNING lota and ring, in screen terms: front family (WIDE, DOOR, HAND, WHEEL, OTS, END): the empty brass lota stands
  IN FRONT of the plate (camera side = lane side); the wet ring is on HIS MAT between the plate and the wall, where it
  stood at night. Along family (SIDE, P2, POV): lota on the lane side = picture LEFT of the plate, ring picture right
  (wall side) on the mat. TOP: lota at the bottom (front edge) side of the plate, ring at the top (wall) side. Rings are
  always ON the mat, never on bare cement.
- NIGHT lota: on his mat, on the wall side of the plate place (the plate place is the end nearest her mat), never at his
  seat end.
- Morning plates may keep soft painted depth haze and the sun; no mist BANDS (those are overlays).
- Morning edits must match the night master's pixel size and position (fix the 1671 px and 2 px shifts).

## Do
Fix every failed item with the method its Fix column names (single-region edit with the master attached FIRST and
"change ONLY <region>"; redraw = new job with fixed prompt; crop). Redo DOOR-M and TOP-M from the fixed night masters.
Second fail on the same item = switch method, never a third edit. Codex: `python3 scripts/codex_image.py --jobs <file>
--max-parallel 6`. Keep the old versions in `prod/masters/old-r1/`. Open every fixed image at full size yourself.
Write `prod/masters/FIX-r1.md` (one line per item: what was done, image count) and print `FIX DONE`.
