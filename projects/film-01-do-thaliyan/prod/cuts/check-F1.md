# Check F1 (morning, the empty plate and the sparrow): S1-26

Independent checker, read-only, 2026-11-13. Frames are 0-based, pixel positions are in the 1920x1080 render.

**Result: S1-26 PASS. 0 failed items. 3 notes for the orchestrator (not fails), the first one a card rule the notes
report wrongly.**

Length against the plan: 84 frames, 3.5 s, 1920x1080, 24 fps. No repeated neighbours, no black frame, fade up not
baked (f0 is at full light, as the card asks). Drawing swaps are only where the notes say: f36 to f42, f44, f46, f48,
f51, f53, f56, f58, f60, f62, f64, f65, f67 to f71.

## Focus first: the bird (viewer at full screen)

| Point | Verdict | What I see |
|---|---|---|
| Reads as a real small bird | PASS | A male house sparrow: grey crown, chestnut nape, black bib, white wing bar, the same on all 10 drawings. About 210 px long on the mat, a little under the lota's height. One bird on every frame |
| Lands | PASS | f36 to f39 it crosses from the upper left, over the lota and the far plate rim, in even steps of 330 to 350 px, then 480 px into the flare (f40, f41: wings spread, tail fanned, feet reaching the mat), stand at f42. Feet settle 27 px from the flare to the stand, no slide |
| Pecks | PASS | Four pecks (f44, f48, f58, f62), down and up on twos, an alert look at the camera f53 to f55. The beak tip comes down on the rice grain on the mat's front border roll, outside the plate. The grain stays through three pecks and is gone from f62 |
| Hop | PASS | f56, f57: one drawing, legs bent, 75 px up, its small shadow stays on the mat under it; it comes down on the same spot |
| Flies off left | PASS | Crouch with wings raised f65, f66, then f67 to f70 up and to the left past the post in steps of 330 to 460 px, gone at f71. Never moves to the right |
| No skating | PASS | The feet stay on the same weave from f42 to f64. The 24 px of travel between those frames is exactly the push (bird and plate grow together) |
| Wings and legs joined | PASS | Checked at 2x on all 10 drawings: both legs join the belly, both wings join the shoulder, no cut leg, no floating feather, no halo or pinhole round the matte |
| Nothing in the plate | PASS | The plate is empty and clean on all 84 frames. The bird stands front right of it on the mat. At f39 a wing tip passes in front of the far rim, in the air |

## Failed items

None.

## Counts per question (failed rows)

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

- Q1: nobody in picture; the sparrow is the same bird and size across drawings.
- Q2: comes from the left, lands front right of the plate, head to picture left, leaves left.
- Q3: plate steel, empty, straight; lota brass, empty, left of the plate; wet ring right of the plate on the mat; no
  food, no steam.
- Q4: door not in picture.
- Q5: no second bird, no hands, no person's shadow, no grain in the plate, no painted mist bands. Mist is a soft code
  layer over the far yard and the bamboo only; the post, the verandah and the wall stay clear.
- Q6: framing is the P2-M master; plate, lota, ring, post and wall sit where the master has them at f0, f35 and f83.
- Q7, Q8: see the focus table. Feet on the mat in every ground drawing.
- Q9: one bird at both handovers (f41 to f42, f66 to f67), no ghost.
- Q10: difference maps of bird frames against bird-free frames show only the bird and a small contact shadow: no box
  edge, no seam. The push is even (frame to frame change steady, no stutter). Bamboo and post do not move. The mist
  only thins slowly, no flicker.

## Notes (not fails)

1. **The ring is covered three times, against the card and the build notes.** Card line 4 says the sparrow never covers
   the ring, and the notes say only the f65 wing tip reaches its edge. In the render: f40, f41 the left flare wing lies
   over the ring's near arc; f56, f57 the head in the hop sits on the ring's near left arc; f65, f66 the raised wings
   hide the right half of the ring. Each is 2 frames of a moving part and the ring is clear in every resting pose, so
   a viewer does not lose it. It is outside the 10 questions, so not counted. Orchestrator's call: accept and correct
   the notes, or shift the ground spot.
2. **The flight is 4 frames each way** (0.17 s), as the card planned. It is true to a real sparrow, but with no blur
   the eye gets four separate birds. The weakest moment is the landing: the biggest step (480 px) is the last one, and
   the bird goes from flying to the right (f39) to facing left (f42) through the frontal flare. If Sourabh finds the
   entry too sudden at full speed, start the fly-in 2 to 4 frames earlier with the same drawings so the steps shrink
   toward the landing. No redraw needed.
3. **Shadow:** the bird has only a small contact shadow under the feet while the plate throws a long shadow to the
   right. It holds the bird on the mat, but it is why the bird sits slightly "on top of" the painting. A longer soft
   shadow to the right would tie it in. Taste, creator's call.

## Files opened

- `prod/cuts/BRIEF-check-wave.md`, `prod/cuts/S1-26/NOTES.md`, `prod/cards/S1-26.md`, `prod/cuts/S1-26/spec.json`
- `board/STAGE-SHEET.md`, `board/LEDGER-S1.md` (row S1-26), `director/PRODUCTION-S1.md` (S1-26 rows)
- `prod/masters/P2-M.png`, `prod/cuts/S1-26/assets/plate.png`
- `render/cuts/S1-26.mp4`: all 84 frames extracted; f0 and f43 at full size; f35 to f42 and f64 to f71 whole frame;
  f40 to f67 at 2x on the bird; f36 to f39 and f67 to f70 at 2x on the flying bird; plate, lota and ring at f0, f35,
  f83 against the master; far yard at f0 and f83 against the master; difference maps for f40, f43, f44, f53, f56, f65
