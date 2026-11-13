# Check G3 (night close and lane): S1-08, 09, 10, 11, 12, 13, 23-24

Independent checker, read-only, 2026-11-13. Frames are 0-based, pixel positions are in the 1920x1080 render.

**Result: 3 cuts FAIL (S1-09, S1-10, S1-23-24), 4 cuts PASS (S1-08, S1-11, S1-12, S1-13). 4 failed items.**

Lengths against the plan: all seven right (48, 62, 132, 60, 72, 96, 110 frames; 2.6 s and 4.6 s round down to 62 and
110), 1920x1080, 24 fps. No repeated neighbours. Swap frames are where the notes say.

## Failed items

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| 1 | S1-09 | 10 | The feathered mask edge shows on T1, T2, T3 (f12 to f41). At the base of the thumb, about x 1000, y 815, the hand's shadow band and its ink line stop in a soft vertical step and restart lower | Move the mask edge off the contour (out onto flat skin or past the hand), or redraw the three states with that contour unchanged |
| 2 | S1-10 | 9 | f108 (the dart): the "listen" eyes are about 10% smaller and rounder than the hope eyes they replace, and the creases under the near eye are a different drawing. The eyeballs read as shrinking for the last second. S1-13 f0 to f9 carries the same eyes | Redraw the listen eyes from the hope cell (same eye size, irises further left only), or scale the sheet B cells to the sheet A eye width before patching |
| 3 | S1-23-24 | 6 | The lower half is not the HAND-N master: the steel plate sits about 45 px (1x) right and a little smaller, the mat weave is repainted (the builder's RED). It is fixed on all 110 frames, no shimmer, no visible join line. It will not match HAND-M in S1-32 after the black | Sourabh's call: either S1-32 takes its lower half from this cut's plate, or the 10 hand drawings are redrawn on the master |
| 4 | S1-23-24 | 3 | His plate is in the hot look: bright orange dal with green garnish, clean white rice, flat fresh roti. Ledger: full, cold. S1-15 and S1-22 just before show the cold look (dull dal skin, greyed rice, curled roti) | Grade or edit the food on this cut's lower plate to the S1-15 cold look. The HAND-N master has the same hot look |

## Counts per question (failed rows)

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 |

## S1-23-24 guard: PASS
- Stranger: forearm, hand and a frayed grey sleeve only. No body, no face, on any frame.
- Enters from the left. Warm bulb light on the hand from frame 0. The shadow never leads the fingers.
- Gentle: slides in over 0.9 s and eases to a stop; comes down on the mat beside the rim (f25, resting, no hover);
  two fingertips on the rim (f45); pinches the roti edge (f64, f70). Every hold is one still drawing: no tremor.
- Fade to black f98 to f109, last frame fully black.
- Body possible: wrist, knuckles, thumb under the index at the pinch all read right. Hand joined to the sleeve at every swap.

## Passed
- **S1-08:** two moths, one lands lower left of the bulb at f26 and folds. Glow steady, no flicker. Plate stable.
- **S1-11:** his plate bottom right with the lota beyond it on the wall side, two steams, far light steady, no mist.
  The neem spray is one whole layer; no part of the plate moves.
- **S1-12:** hind body, tail and shadow are one drawing on every frame; only the front changes. Feet and belly on the
  ground. Plate stable at every swap. No house in the picture.
- **S1-13:** first frame equals the last frame of S1-10 (mean difference under 1 level). Head, hair and bindi locked;
  only the three patches change. No double edge, no halo. Eyes dry on every drawing.
- **S1-09, S1-10 otherwise:** right person against the colour sheet (hair, bindi, maroon blouse, print, two green
  bangles each wrist), looking picture left, plate stable outside the patches.
- No cloth or hair flutter and no parallax in any cut.

## Seen, not counted (masters, or outside the 10 questions)
- Food layout on the masters disagrees: LAP-N (her plate: rice on the lane side, dal on the wall side), POV-N and
  HAND-N (his plate: dal and rice places swapped) do not match TOP, P2 and SIDE-N.
- S1-08: the open doorway is plain black; the stage sheet says a dim warm room. It is the BULB-N master.
- S1-12: the head goes from a back three-quarter view to a clean profile in one swap (f13 to f14).
- S1-23-24: opens with the fingers already in frame; the arm passes in front of the post (the ledger says from
  behind it). Both are in the builder's notes with the reason.

## Files opened
- Facts: `board/STAGE-SHEET.md`, `board/LEDGER-S1.md`, `director/PRODUCTION-S1.md`, `prod/cuts/G3-NOTES.md`.
- Full size: `prod/masters/FACE-N.png`, `prod/masters/HAND-N.png`, `prod/look/AMMA-colour-sheet.png` (earlier, G1).
- Renders: all 580 frames of the seven MP4s extracted to `/private/tmp/dt-check-g3/`. Every frame measured for its
  step to the next. Difference maps across every swap of S1-09, 10, 12, 13, 23-24; 1:1 or larger crops on both sides
  of every swap in S1-08, 09, 10, 12, 13, 23-24.
  Full frames viewed: S1-08 f9, 44; S1-09 f4; S1-10 f4; S1-11 f0, 44; S1-12 f4; S1-13 f95; S1-23-24 f0, 9, 21.
- **Not opened one by one:** the 26 source stills and sheets in the cut folders, and BULB-N, LAP-N, POV-N, DOG-N as
  separate files. Each was checked as it appears in the render (1080p). S1-11 has no difference map (no swaps,
  uniform step).

# Re-check (after fix round 1)

Independent checker, read-only, 2026-11-13. Items: the 4 failed rows above, all 10 questions on the re-rendered
S1-09, S1-10, S1-13, S1-23-24, and the new masters `prod/masters/HAND-N.png` and `HAND-M.png`.

**Result: all 4 items FIXED. 0 failed items. S1-09, S1-10, S1-13, S1-23-24 PASS. HAND-N and HAND-M PASS.**

Lengths unchanged and right: 62, 132, 96, 110 frames. No repeated neighbours. The new renders differ from the ones
I checked first exactly where the notes say (compared frame against frame).

## The 4 items

| # | Cut | Q | Was | Now |
|---|---|---|---|---|
| 1 | S1-09 | 10 | Mask edge on the thumb's shadow band | FIXED. The shadow band and its ink line run unbroken on T1, T2, T3 (f13, f18, f25, f38 at 3x). Each swap changes the thumb area only |
| 2 | S1-10 | 9 | Dart eyes smaller and rounder | FIXED. At f108 the eye openings, lids and under-eye creases are the hope drawing's; only the irises move left. S1-13 opens on the same eyes (first frame equals S1-10's last, mean difference 1 level) and the half-lid at f19 keeps the same eye shape |
| 3 | S1-23-24 | 6 | Lower half not the HAND-N master | FIXED by making this cut's plate the master (orchestrator's decision). The cut and the new HAND-N agree; the plate is the same on all 110 frames |
| 4 | S1-23-24 | 3 | Food in the hot look | FIXED. Dull brown dal with a skin, greyed rice, paler dry rotis on every frame, matching S1-15 and S1-22. The roti edge under the fingers at the pinch (f64 to f97) is the same cold tone, no hot patch |

## All 10 questions on the four cuts: no fails
- Q1, Q2: Amma matches the colour sheet in S1-09, S1-10, S1-13; looks picture left. The stranger is forearm, hand
  and frayed sleeve only.
- Q3: her plate hot with one thin steam (S1-09); his plate cold, lota brass on the wall side (S1-23-24).
- Q5: no tears, nobody on his seat, no body or face of the stranger, hand enters from the left.
- Q7, Q8: thumb, wrist and pinch read right; the hand rests on the mat, joined to the sleeve at every swap.
- Q9: head, hair and bindi locked in S1-10 and S1-13; only the eye and mouth patches change, no double edge.
- Q6, Q10: plates stable at every swap (difference maps); no seam, no flutter, no parallax.
- S1-23-24 guard still holds: warm lit from frame 0, eases to a stop, rests beside the rim, no hover, each hold one
  still drawing, last frame fully black.

## New masters
- **HAND-N:** upper half is the old master unchanged (mean difference under 3 levels above the floor line); lower half
  is the cut's plate. No visible join line across the cement floor. Plate rim right half, bare mat end and post foot
  left, lota brass on the wall side, food cold. No people, no painted steam.
- **HAND-M:** post, mat, wall, floor line and far houses sit on HAND-N (edge overlay). Plate empty and clean, no bowl;
  brass lota front left of the plate on the mat with a drop on its lip; no ring. Matches STAGE-SHEET line 15 for HAND.
  No mist bands, no sun disc.

## Seen, not counted
- HAND-M: the empty plate is drawn a little larger than HAND-N's (left rim about 15 px further left, in the notes).
  The ledger has the plate "set straight" off screen, so a small move is allowed.
- HAND-M: the far pole is a plain pole with a crossbar; HAND-N has the street lamp there.
- S1-13: the eyes hold on the dart drawing until f19 (the old small lid step at f10 is gone, in the notes).
- Earlier "seen, not counted" items are unchanged.

## Files opened
- `prod/cuts/G3-NOTES.md` (Fix round 1), `prod/masters/HAND-N.png`, `prod/masters/HAND-M.png` at full size,
  `prod/masters/old-r4/HAND-N.png` (measured against the new one only).
- Renders: all 400 frames of the four MP4s extracted to `/private/tmp/dt-check-g3r/`, every frame measured for its
  step to the next. Difference maps across every swap of S1-09, S1-13, S1-23-24; crops at 1:1 or larger on both sides
  of the changed swaps (S1-09 thumb, S1-10 f107/f108, all nine S1-13 states, all ten S1-23-24 drawings, the plate rim
  at f45 to f97). Full frame viewed: S1-23-24 f29.
- **Not opened:** the 5 new source stills (`listen2`, `lidhalf2`, `HAND-cold`, the two HAND-M tries); checked as they
  appear in the renders and masters. S1-10 f0 to f107 is pixel-identical to the first check and was not re-viewed.
