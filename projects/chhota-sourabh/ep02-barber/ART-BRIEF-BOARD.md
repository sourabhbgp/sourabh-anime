# Art brief: ep 02 storyboard (final-colour frames)

Do not call the advisor. You are the art agent. Board = `projects/chhota-sourabh/ep02-barber/board`.
Follow `studio/CONTRACT.md`. Load skills: `studio`, `reel-art`, `reel-expression`, `continuity-check`,
`hand-action` (S04, S05, S06, S07 hand-and-brush moves). Read `SHOTS.md` (the source of truth: cameras, floor plan,
hands, hair map, face plan F1 to F15 with exact wording and guards), `STORY.md`, `board/REFS-NOTES.md`.
Do NOT open `look-test/`.

## Sourabh's verdict on the refs (2026-11-27, in chat)
"Mostly the image is right." All refs are approved EXCEPT his one note: **the white brush is a little too large.**
Studio did not record clicks; use `--force` on his word where the gate blocks (refs only approved in chat).

## Step 1: the brush, smaller (first, alone)
- Redraw `frames/S0-brush.png` as an edit of itself (frame as ref 1): the white dome about 30 % smaller relative to
  the handle and to a hand (a dome about the width of an adult palm, not bigger than the hand holding it); same red
  handle and base, same style.
- Edit `frames/S0-shop-A.png` and `frames/S0-shop-D.png` (each as its own ref 1) so the brush in them matches the new
  size; everything else unchanged. Same for the brush held in `frames/S0-barber.png` only if it is clearly larger than
  the new brush.

## Step 2: the frames, one per key state
One picture per shot is too thin to judge (he said he cannot judge images in isolation). Before drawing, rewrite the
S1 cuts in `board/konte.json` so each shot has one panel per key state, ids `S1-01a`, `S1-01b`, ... (keep the cut ids
S1-01 to S1-08 and their secs). Use the face plan: e.g. S1-01 = F1 (tuft falling), F2 (cross-eyed), F3 (blowing),
F3b (lips sealed); S1-03 = F5b then F5 with the gentle hand correction; S1-04 = F6 (hand takes the brush), F7
(offered face); S1-05 = F8, F9 with the arm being dusted (kada, sleeve, clean stripe, hair falling DOWN off the arm),
F10; S1-06 = F11 sweep past the cheek with a clear finger gap, F12; S1-07 brush back in its place bottom-left;
S1-08 = F13, F14, F15, and the last frame = frame 0's set-up for the loop. About 18 to 22 panels in all. Inserts
(S1-02 the brush) are one panel. No scene frame is drawn before Step 1 is done.

- Every boy frame attaches `brand/characters/chhota-sourabh/master.png` + `frames/S0-boy-barber.png`; the hair on his
  face is the C1 hair map exactly (approved). Barber frames attach `frames/S0-barber.png`; place frames attach the
  shop view of that camera. The brush is the NEW smaller brush in every frame.
- 9:16, camera at the boy's eye height unless SHOTS.md says otherwise. A close-up is the same set seen closer.
- Run one `codex_image.py` job file at a time on this board (two at once crash), up to 6 jobs in parallel inside it.
- The S08 faces (F13 to F15) are drawn as full panels at S08's size; this face was rejected twice, so follow the
  F13 to F15 wording and guards word for word and run the phone check from the face plan.

## Check before you report
Every frame at full size: gold eye on picture-left when he faces us (brown nearer from CAM D and E), the cape hides
his hands, no barber face, five fingers, kada + red thread on the barber's LEFT wrist only, the brush the same size
in every frame, no tears falling, no text, the same hair map. Fix what fails (up to 2 tries per frame).

## Output
All panels in the board, and `board/BOARD-NOTES.md` (each panel: what it shows, weak points). Time box about 60
minutes. Then `node studio/cli.mjs open projects/chhota-sourabh/ep02-barber/board` and reply with one line.
