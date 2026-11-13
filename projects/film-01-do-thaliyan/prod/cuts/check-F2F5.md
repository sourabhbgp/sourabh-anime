# Check F2+F5 (S1-27, S1-28, S1-32, S1-31, S1-41), wave 2

Checker, read-only, 2026-11-13. Every render decoded to PNG (all 221 frames), measured frame to frame, and looked at
1:1 and 2.6x to 8x at every change. I cannot play video: the 1x judgements below come from the stepped frames, the
size of each change in screen pixels and how many frames it lasts.

## Fail counts

| Cut | Focus | Focus verdict | Fails | Of which on the focus |
|---|---|---|---|---|
| S1-27 | the crow (neck up, beak opens f9) | PASS | 1 (small, outside the focus, may pass) | 0 |
| S1-28 | the pump stroke (handle down = water) | FAIL | 3 | 2 |
| S1-32 | the drop letting go at f21 | PASS | 0 | 0 |
| S1-31 | the still plate and the slow light | PASS with 1 fail on the plate | 1 | 1 |
| S1-41 | the same empty plate, slow light | PASS | 0 | 0 |

Total 5 fails. Per question: Q3 1, Q7 1, Q10 2, focus (speed) 1. Q1, Q2, Q4, Q5, Q6, Q8, Q9: 0.

## Failed items (one line each)

1. **S1-28, focus, Q3 (prop changes between states).** The handle is a different object in the two drawings. UP: a fat
   pipe about 22 px thick with a round cap, about 170 px from the hands to the pivot, entering the bracket at its top
   left. DOWN: a thin rod about 9 px thick, about 250 px long (47% longer), entering the bracket at its lower left. A
   rigid lever of the UP length would put her hands at about (1480, 578); they are at (1405, 605), so the tip also
   lands across the middle of her skirt instead of in front of her. Seen at 1x: yes, this is what the eye is on, and
   it halves in thickness at every swap. Fix: redraw DOWN as an in-place edit of the UP key with the handle given as
   a fact (same thickness, same cap, same length from the pivot at master (1420, 450), tip at about master
   (1290, 503)), or cut the UP drawing's own handle out and place it rotated about the pivot as a separate rigid
   layer (it is a whole rigid object, so this is not a part warp of a still) and draw only her arms to meet it.
2. **S1-28, focus, speed.** Two drawings with nothing between: f6, f18, f30, f42 each move her hands about 215 px and
   drop her head about 35 px in one frame, and the handle jumps 61 degrees. At 1x that is two stills flipping every
   half second, not a woman pushing a handle; no village woman moves arms from above her head to her hip in 1/24 s.
   The water also appears as a full 150 px stream on f6 and is gone whole on f18. Fix: one mid drawing each way
   (the card's 4 per stroke: up 6 f, mid 4 f, down 8 f, mid 6 f) and the thin-stream state on the mids. This needs
   more images than the card's 2: Sourabh's call (already RED in the notes).
3. **S1-28, Q10 (plate patch).** With the handle down (f6 to f17, f30 to f41) a blue-grey smudge shows in the sky just
   left of the pivot bracket, about screen (1603, 495), where the painted handle was removed. Small, low contrast,
   but it comes and goes with each swap right beside the focus. Fix: repaint that patch of `plate-nohandle.png` from
   the clean sky beside it.
4. **S1-31, Q7 (floats) on the focus object.** The code glint is a flat horizontal white dash about 35 x 12 px that
   does not follow the rim. f6 to about f22 it sits on the MAT, left of and outside the plate rim (clear at f9, f12,
   f15, f20); from about f26 to f44 it rides the top of the rim but sticks out past it onto the mat on both sides. It
   reads as a white smear drifting over the weave next to the plate. Fix: either clip the glint to a mask of the rim
   and move it along the rim's own circle, or drop it and keep the leaf shadows only (the card's fallback spirit).
   S1-32's glint, by contrast, is a small star that stays on the rim: fine.
5. **S1-27, Q10 (layer order), small, outside the focus.** The upper far bird is drawn ON TOP of the neem leaves it
   passes, about f13 to f25, screen (905 to 960, 175 to 190): a far bird in front of a near leaf. It is a 10 px mark;
   a viewer watching the rooster will not see it. May pass. Fix if touched: start that bird 40 px lower, or mask the
   bird layer to the sky.

## S1-28: does a viewer see the saree folds change at 1x in a 2 s cut?

No, not as a fault. Her feet and sandals are pixel-locked, the skirt hem moves about 4 px, the head cover and the
colours hold, and it is clearly the same woman at the same size (Q1 pass). The pallu border and the back folds do
redraw, but she bends from the hips at the same instant, so folds are expected to move and the eye is pulled to the
arms, the handle and the water. What a viewer does see is items 1 and 2: the handle changing thickness and length, and
the flip between two stills. Fix those and the fold change stays hidden; if the mids are drawn, draw them from the UP
key so the folds travel instead of jumping.

## Passed, with what I looked at

- **S1-27.** Rest f0, up f3, beak opens f9 (as the mix), tail state f15 to f20, down f27, rest f33. The rise is small
  (head about 6 px, then the beak opens about 15 px) but reads at full screen because the beak opening is a clear
  shape change against plain sky. Body, legs and both feet are locked through every swap, toes sit in the straw, the
  tail stays joined at its root in both tail states. No halo, no matte edge. Plate under the push: no seam, no
  shimmer, no straw or bamboo flutter. No hen, no flap. 36 f as planned. The mist band is too faint to see.
- **S1-32.** Lota brass, empty, front left of the plate; plate empty; no ring; nobody. Drop: rest to f13, a very
  slight swell f14, stretched and still attached f18 to f20, then f21 a smaller bead just below where the stretched
  tip was, with a thin wet trail back to the lip. Cause and effect hold (it runs down the side, as the card). Only
  the drop changes; lota outline and shine are identical before and after, no mask edge. Rim glint stays on the rim.
  36 f. Note, not a fail: the whole event is a 16 x 30 px shape changing over 7 frames; it reads because the push is
  centred on it and nothing else moves, but only just.
- **S1-31.** Layout as the card: his mat left, her mat bare, plate at the right end of his mat, lota at the bottom
  side, ring at the top side on the mat, his seat empty, no toes or hem. Push 1.00 to 1.10 with no turn. Plate holds
  under the push; code leaf shadows are soft and drift one way. 53 f.
- **S1-41.** Plate, brass lota left of it, ring right of it on the mat, post, no sparrow, no post parallax. Leaf
  shadows are soft and do not shimmer on the steel. 48 f. Not checkable: "grade = S1-26 f83" and "mist thinner than
  S1-26" (S1-26 has no render yet); no mist was added.

## Files opened

Brief `prod/cuts/BRIEF-check-wave.md`; skill `continuity-check`; `board/STAGE-SHEET.md`; `board/LEDGER-S1.md` rows
S1-26 to S1-42; `director/PRODUCTION-S1.md` (look, section 0, timeline and method rows, pilot notes); cards
`prod/cards/S1-27.md`, `S1-28.md`, `S1-31.md`, `S1-32.md`, `S1-41.md`; notes, `spec.json` and `cutcheck.txt` in
`prod/cuts/S1-27`, `S1-28`, `S1-32`, `S1-31`, `S1-41`; renders `render/cuts/S1-27.mp4`, `S1-28.mp4`, `S1-32.mp4`,
`S1-31.mp4`, `S1-41.mp4` (every frame). Not opened: the raw sheets and the masters as separate files (the plates were
judged in the renders against the card's pixel facts).
