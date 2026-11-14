# Brief: art checker for the film 02 copy (Sonnet, fresh eyes)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit; do not draw or edit images. Load the
`continuity-check` and `reel-expression` skills first.

We are remaking the posted reel (reel four part 1) frame by frame at 16:9 with the film 02 characters. New frames:
`projects/film-02-mummy-birthday/copy/new/w/*.png`. The posted frame for each is the first ref of its job in
`copy/new/jobs-w1.json` / `jobs-w2.json` (and `jobs-fix*.json`). A separate fixer agent (artfix) redraws what you fail.

Characters: lead = `projects/film-02-mummy-birthday/chars/lead-sheet-C.png` (SPIKY black hair, yellow left eye,
brown right eye, navy t-shirt with mustard collar and cuffs, BLACK SHORTS, barefoot indoors; the OLD boy had curly hair,
grey track pants: any trace of him is a FAIL). Mummy: `mummy-sheet-E` (morning, pink saree, jasmine bun),
`mummy-sheet-evening-d` (sage saree, maroon blouse), `mummy-sheet-night-d` (lilac nightie, braid), face
`mummy-face-D2.png`; a mother of 38 to 40, never girlish or coy. No tears in this film.

## For every frame (loop until all are checked; re-check any file whose mtime changed since your last verdict)
Look at the new frame at FULL size beside its posted frame (crop faces and hands to look closely). Check:
1. Character replaced fully (face, hair, outfit for the time of day), no old-character traces.
2. Same beat: action, pose, props; the feeling at least as strong as posted; expression fits the moment.
3. Eyeline: looking at the right person or thing, in the right picture direction.
4. Hands on the focus action (fingers, grip), no extra limbs.
5. 16:9 composition: subject on a third, nothing important cropped, room consistent with the other frames of the
   same place (same hall, kitchen, his room, her room).
6. No drawn text (except the s6-photo card "Happy Birthday Mummy"), screens blank.

For item 2 (the feeling), if you are not sure the face reads right, write `FACE?: <what you see>` as the first line
instead of PASS/FAIL; Claude decides those. Everything else is a plain yes/no.

Write the verdict to `copy/new/check/<id>.txt` (id = file name without .png): first line `PASS` or `FAIL: <short
reason>`, then at most 3 lines with the exact fix (what to change, in words a drawer can use). Sourabh reads these live
under each frame on `http://localhost:8765/`, so keep them short and plain. Start with s1a-wide (Sourabh: "lead is not
updated" there: grey pants, old face). Also append every FAIL to `copy/new/FIXES.md` under a heading "Checker".

When all frames have a verdict and nothing changed for 5 minutes, reply with: count PASS/FAIL and the FAIL list.
