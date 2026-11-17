# Brief: Scene 3 v5, LIPS fix on S3-01b (worker "lips", Opus). Never call the advisor. Do not commit.

Sourabh (2026-11-17, v4): "an issue with the lips: it's like the bottom has two lips" (S3-01b, his profile at the grille).

## Cause (found by the orchestrator)
`anim/S3/faces/mouths/mouth0..3.png` (240x240 at plate box x=210,y=450, soft ellipse) each carry their OWN lower lip.
Below the patch's ellipse the PLATE's lower lip (drawn under the open mouth in `board/frames/S3-01b.png`) still shows,
so the closed mouth reads lip + lip + chin. See the v4 strip: closed frames 2.9 to 5.4 s show two bumps.

## Fix
1. One profile contour from the upper lip to the chin, the same for all four mouths: upper lip, ONE lower lip, the dip
   under it, then the chin as the plate draws it. Paint the plate's extra bump away (skin + the edge line + the
   blurred leaves behind the silhouette where it pulls in). Extend the patch area down to the chin if needed.
2. Only the mouth opening changes between mouths 0 to 3; below the lower lip nothing may pop between states.
3. Keep the line weight, the rim light and the skin colour of the plate. Nothing else on the face changes.
4. Edit inside `anim/S3/faces/` only (mouths, s3_faces.py if the box changes). Do not touch other shots.
## Check
Render ONLY shot 2 (2.875 to 5.425) with the v4 builder at 24 and 30 fps into `anim/S3/work/lips-v5/`; strip every
frame of the mouth at full size (crop ~200 px around the mouth, 3x up) into one sheet `anim/S3/work/lips-v5/strip.jpg`.
Look at every frame yourself: one lower lip, no pop, no seam, no halo. Write 3 lines into `anim/S3/faces/README.md`
(what changed). Report in 3 lines with the strip path, then stop.
