# CHECK: film 02 hook v4 render (`video/cuts/hook-v3/out/hook-v4.mp4`), 2026-11-14

Checked: all 331 frames, Q1 to Q10, against STAGE-SHEET "Kitchen: floor plan", HOOK-LEDGER-v4, HOOK-PLAN-v3 and
`build_hook.py`. Every shot was rebuilt in plate space from the build's own code and compared with the render
(they match to compression noise), so every number below is exact, not an estimate.
Result: **18 fails.** K1 3, K2 3, K3 5, K4 1, K4 to K5 cut 1, K5 2, K6 1, K7 2.

## Fails (one line per item)

- **K1 0-65**, Q10: a hard black line 3 to 4 px wide runs down the wall tiles at the left edge of the stir box (plate
  x 430 to 432, from under the shelf to the counter, about 270 to 325 px tall on screen), with a white line beside it
  that flickers on 6 of the 9 stir drawings; a darker band along the box top under the shelf (34% of the width) and
  along the box bottom (32%). The sheet cells' borders are being pasted. Fix: build the paste mask from the arm, ladle
  and steam only and zero it within about 16 px of the box edges (or crop each cell inward before use).
- **K1 62-65** (small wobble every 4 frames from 0), Q10: the things behind her arm are replaced by each stir drawing.
  At the lift the skimmer vanishes, the orange spatula moves and the steel canister changes shape; before that the
  spatula, canister and spice jars wobble a little on every stir change. Fix: mask = arm and ladle silhouette only, so
  the counter objects always come from the plate.
- **K1 39-42** (the blink), Q9: double bindi (a second faint dot up and right), her right brow breaks in two, a ghost
  ring round her right eye on 40-41, a pale patch under her left closed lid. The eye ellipse reaches the brows and the
  bindi, and the two blink cells are registered at other shifts than the mouth cells. Fix: smaller eye mask (lids
  only, below the brows), register cells 7 and 8 on the eyes, or redraw the two blink cells on the K1b head.
- **K2 66-119**, Q6: on the counter at frame left two lidded steel canisters stand where the ARCH master has the stove
  and the pot (the utensil holder must touch the stove's right end). No stove, pot or steam in the shot. Fix:
  single-region edit on `K2a.png` (stove end and steam in place of the two canisters).
- **K2 71-104**, Q9: the bindi is not locked. It goes double and climbs about 9 plate px (10 on screen) and 4 px left
  between the smile and the hurt state (steps at 83-85, 93-95, 102-104). The feature mask's top edge cuts through the
  bindi and the six face cells are registered at different shifts (dy 10, 9, 10, 5, 0, -1). Fix: bindi always from the
  plate (start the eye and brow ellipse below it); register every cell on fixed points (bindi, nose, hairline).
- **K2 72, 84, 93-94, 103, 112, 115**, Q9: double features on the mixed frames: two mouths on 72 (the old smile's
  outline over the new mouth) and 84, doubled brow on 84, double eyelids on 103, see-through eyes on 112 and 115 (open
  iris showing through the closing lid). Fix: a drawn in-between for the smile-to-open-mouth change and a half-closed
  lid cell for the blink, or switch on twos with no mix.
- **K3 120-165**, Q10: a black and white band sits on the bottom edge of the frame under the pleats (plate x 544 to
  960, about 480 to 500 px wide and 6 px tall on screen), all 46 frames; on 161-165 it cuts the ladle bowl. It is the
  sheet cell's border. Fix: keep the mask off the cell's last 8 rows (crop the cells inward).
- **K3 120-165**, Q9: the four release cells are not registered. The search hit its limit (dx -20, score 0.60 to
  0.62). Seen as a 3 to 4 px step in her arm outline at the box top (plate y 400), saree pleat lines that shift inside
  the pasted column on every state, and a faint outline of the plate's old ladle handle beside the falling ladle on
  152-165. Fix: wider search (40 px or more) on the wrist and pleats, feather the top edge across the arm.
- **K3 135-139, 150-151, 159-160**, Q9: two ladles at once (two bowls, two handles) on every dissolve between hand
  states. Fix: no cross-dissolve on a travelling object; move the ladle as a sprite in code (as K4 does) or add
  in-between drawings.
- **K3 152-158 and 161-165**, Q7: after the fingers open, the ladle hangs still in the air, clear of her hand, for 7
  frames, then again for 5 frames a little lower. Fix: once let go it moves on every frame and accelerates out of the
  frame bottom; animate the hand cells and the ladle separately.
- **K3 120-151**, Q3 (small): the ledger says the ladle hangs between the thumb and two fingers. No thumb is visible
  in any frame; the handle is hooked through the four fingers. It does read loose. Fix: single-region hand edit, or
  change the ledger wording if this grip is accepted.
- **K4 177-201**, Q10: the falling ladle's bowl is see-through: a thin steel ring with the floor and cabinet showing
  through it and a smear inside (in `F5.png` the bowl is solid steel). The sprite cut by difference dropped the bowl
  where its colour is close to the floor. Fix: fill the alpha inside the bowl outline (or cut the ladle by hand).
- **Cut 201 to 202**, Q3: not consecutive instants. K4 ends with the ladle upright on its bowl, handle up at about
  45 degrees, nothing on the tiles; K5 opens with the ladle already lying flat, handle toward her feet, and the whole
  puddle on the floor. Fix: end K4 with the ladle tipping to near flat and start K5 with the bowl touching and no
  puddle yet.
- **K5 202-211**, Q3 (also Q7): the milk puddle is full size on the contact frame and then lifts off the floor with
  the ladle: up to 16 plate px and tilted 5 degrees on 203-206, again on 208-210. It was sorted into the steel sprite
  (its cream colour fails the "white" test). The planned spread does not happen; only the milk inside the bowl grows.
  Fix: split the sprite by region, not colour; the puddle stays on the floor and grows from the bowl over 6 to 8
  frames after contact; only the steel bounces.
- **K5 202-261** (and the rewind 262-273), Q10: the ladle bowl on the floor is a hollow wire ring; `K5-final.png` has a
  solid bowl with a dark inside and a highlight. Same cause and fix as K4.
- **K6 309**, Q3: the clock lands on 7:00. Plan and stage sheet say 7:30. The code spins back 780 minutes from 8:00 pm
  (`12.5 * 60 + 30`). Fix: 750 minutes.
- **K7 310-330**, Q4: the front door's edge next to the calendar shows a brass hinge. The stage sheet puts the hinges
  on the TV side and the handle and latch on the calendar side. Fix: single-region edit on `CAL-morning.png` (remove the
  hinge; plain edge or the latch).
- **K7 310-330**, Q10: the code-drawn "19" is half under the heart's upper left lobe and the handwritten "Mummy" is
  crossed by the heart's lower point. Fix: write "Mummy" under the heart (about 25 px lower) or drop it, and keep the
  date number clear of the heart.

## Counts per question

| Q | Fails | Where |
|---|---|---|
| 1 person matches master | 0 | K1 to K5: sage saree, maroon border and blouse, pallu over her left shoulder, bun, bindi, sindoor, bare ears, neck and wrists, eyes dry |
| 2 place and facing | 0 | K1 level with the stove's west end, one step out, right arm to the pot at frame left; K3 to K5 facing frame right |
| 3 prop state | 4 | K3 grip, cut 201 to 202, K5 puddle, K6 clock time |
| 4 door | 1 | K7 hinge side (no door in K1 to K6) |
| 5 forbidden or missing | 0 | no jewellery, no son, no tears, no sun in the kitchen, one ladle, plain milk |
| 6 same set and framing | 1 | K2 stove replaced by canisters |
| 7 body possible, nothing floats | 1 | K3 ladle held in the air (K5 puddle counted under Q3) |
| 8 floor levels | 0 | feet on the tiles with contact shadows in K1, K4, K5; toes in the right order in K4 |
| 9 ghost, registration | 5 | K1 blink, K2 bindi, K2 mixed frames, K3 registration, K3 double ladle |
| 10 plate identical, seams | 6 | K1 box lines, K1 background swap, K3 bottom band, K4 bowl, K5 bowl, K7 text on the heart |

Q9 and Q10 measurement (render against the plate under the same camera move, outside the pasted boxes; mean absolute
difference in 8-bit levels, 99.9th percentile): K1 1.74 / 19.7, K2 1.54 / 20.0, K3 1.89 / 22.0, K4 1.45 / 15.3,
K5 1.32 / 16.0, K7 1.59 / 21.3, clock end frame 1.13 / 12.0, rewind against a rebuild from the decoded frames 1.56.
That is H.264 noise only: **outside the pasted boxes no shot drifts, shimmers or vibrates**; every fail above is
inside a pasted box or a sprite. In K4 the clean-plate patch around the ladle column shows no edge. No rewind frame
mixes pictures from two shots.

## Not fails, but the orchestrator should know

- **The muxed render is 3 frames short.** `hook-v4.mp4` has 331 video frames (13.79 s); `hook-v4-silent.mp4` has 334.
  K7 is 310-330 and the picture ends 0.11 s before the 13.90 s audio (`-shortest` with stream copy cut it).
- **K1 mouth is not flapping with the words.** The loudness test reads about 0.9 to 1.0 on 60 of 66 frames (the level
  includes the bed under the voice), so the wide "aa" mouth is held for 16, 15 and 16 frames (2-17, 24-38, 42-57) with
  only two short changes (18-23, 39-41). Head and mouth cells are registered; nothing jumps. For the QA pass.
- **K2 dissolves are 2 mixed frames each**; the plan asked for 6 to 10 frame registered dissolves.
- **K6 298-299** are a see-through double exposure of the kitchen wide and the blurred clock, not a whip move (the
  kitchen clock is not in the ARCH view). Mid-spin the minute hand turns more than once per frame, so the direction
  cannot be read. The hands' pivot sits about 15 to 20 px up and left of the dial's centre on screen.
- **K1 gaze** goes to frame right, roughly 30 to 40 degrees off the lens, not "just past the camera". Passed as
  three-quarter toward the arch.
- **Faces:** K1b and K2a match face D2; K1b reads a few years younger than K2a. K5-final (the approved main frame) is
  drawn in a more realistic style than both.
- **K2 nose:** the small white dot is a highlight on the nose tip, not a stud. K1 earlobe has a small dark dot, no
  earring.
- **K4 and K5 agree on where the ladle lands:** in front of her toes toward the cabinets. The ledger says "beside her
  right foot".
- K3 and K4 timings follow the build (K3 to 6.92 s, K4 to 8.41 s), not the plan's 7.40 s.

## What I opened

- Render: all 331 frames extracted with ffmpeg as PNG. Stepped at full size or zoomed, on crops that follow the
  camera: K1 face 0-65 (every frame) and blink 38-43 at 4x; K1 stir box on all 9 drawings (0, 4, 8, 12, 16, 20, 60,
  62, 64) with zooms of the left, right, top and bottom edges; K2 face 66-119 (every frame) and the mixed frames at
  3x; K3 hand and ladle on 12 frames across all states and mixes, wrist, fingers and bottom edge at 3 to 6x; K4
  166-201 (every frame), ladle at 5x, feet at 4x, the clean-plate patch; K5 202-216 (every frame), ladle and puddle at
  4x, clock, end frame 261; K6 262-297 and 298-309 (every frame), frame 309 at full size; K7 310-330 (every frame)
  and the grid at 2x. Full frames 66, 120, 165, 166, 201, 202, 261, 310.
- Plates and sheets at full size: `h5/v4/K1b.png`, `K2a.png`, `K3.png`, `K5-final.png`, `K5-noladle.png`,
  `CLOCK-close.png`, `CAL-morning.png`, `ARCH-clean-a.png`, `h5/F5.png`, `h5/v4/F5-clean.png`; the registered cells of
  `mo/SH-stir.png`, `SH-mouth1.png`, `SH-face2.png`, `SH-releaseA.png` and every paste mask, rebuilt from the build code.
- Masters: `chars/mummy-face-D2.png`, `chars/expr-cells/1-delighted.png`, `chars/mummy-sheet-evening-d.png`.
- Text: STAGE-SHEET.md, HOOK-LEDGER-v4.md, HOOK-PLAN-v3.md, `build_hook.py`, `mo/crops.json`, CHECK-hook-v4-sheet.md.
- Nothing was generated or edited; working crops and scripts are in the session scratchpad only.
