# Check F2+F5, re-check after fix round 1 (S1-28, S1-31, S1-27)

Checker, read-only, 2026-11-13. All three renders decoded to PNG (48 + 53 + 36 frames), frame-to-frame change
measured, every drawing and every change looked at 1:1 and at 2.5x to 8x. I cannot play video: the 1x judgements come
from the stepped frames, the size of each step in screen pixels and how many frames it is held.

## Fail counts

| Cut | Focus | Focus verdict | Fails | Of which on the focus |
|---|---|---|---|---|
| S1-28 | she pumps water (one handle, hands on it, body and water with the stroke) | PASS | 1 (small, at her hem, may pass) | 0 |
| S1-31 | the still plate, slow light, rim glint | PASS | 0 | 0 |
| S1-27 | the crow (beak opens f9) | PASS | 0 | 0 |

Total 1 fail. Per question: Q10 1. Q1 to Q9: 0. Old rows 1 to 5 of `check-F2F5.md`: all five FIXED.

## Old rows

| Old row | Was | Now |
|---|---|---|
| 1 S1-28 Q3 handle a different object | fat pipe up, thin long rod down | FIXED. One bar in all 7 drawings: same thickness (about 20 px on screen), same grey with the same warm under-edge, about 145 px from the collar to her hands in every pose (f0, f2, f4, f6, f8, f14, f18, f22 measured), always entering the collar on its left. The round cap shows past her hands at the top (f0, f2, f18, f22) and is behind her hands lower down. No second handle left over from the edits in any drawing |
| 2 S1-28 focus, two stills flipping | 215 px hand jump in one frame | FIXED. Push down on twos: hands step 27, 45, 35, 18 px (f2, f4, f6, f8); bottom held f8 to f13; return 47, 50, 27 px (f14, f18, f22). Head and shoulders follow (head top 42, 58, 80, 97, 90, 60, 62, 42 px in my crop), she bends from the hips at the bottom, feet do not move |
| 3 S1-28 Q10 sky smudge at the pivot | blue-grey smudge left of the bracket | FIXED. Sky left of the collar is clean at 3x and in a 5x contrast boost with the handle level and down |
| 4 S1-31 Q7 glint on the mat | flat white dash on the weave | FIXED. The glint is a small soft bright spot ON the steel rim only, sliding over the top of the rim (seen at f14 upper left, f26 top, f32 to f38 upper right), gone by the end. Nothing on the mat in any of the 53 frames |
| 5 S1-27 Q10 far bird in front of leaves | bird drawn over the leaf | FIXED. The upper bird goes under the leaf tip at f9 to f11, is hidden at f13, comes out on the right f15 to f23. No halo or edge on the leaf, leaf pixels unchanged |

## Failed items (one line each)

1. **S1-28, Q10 (mask edge), small, outside the focus.** A pale blue-green patch about 12 x 8 px sits on the grass
   between the right edge of her saree hem and the pad, about screen (1470 to 1482, 778 to 790). It is not in
   `plate-nohandle.png` (the plate there is dark grass down to the pad), so it is matte residue of the woman layer, and
   it changes shape at every swap (widest at f0, f18, f22, with a white speck or a thin white line on the hem edge at
   f0 and f22; smaller at f4, f8). At 1x a viewer watching the handle and the water will not see it. May pass. Fix if
   touched: cut the woman mattes back to the hem outline in that corner (or erase that box in the 7 `r1-woman-*.png`).

## S1-28 as a viewer at full screen

- **Does she pump water?** Yes. Handle comes down, water starts; handle goes up, water dies. It reads at once.
- **One handle?** Yes (old row 1). It turns about the collar and never changes thickness or length.
- **Hands on it?** Yes, both hands on the end of the bar in all 7 drawings, the bar runs through the grip, no finger
  floats, no gap between hand and bar (3x and 5x on every drawing). At the bottom (f8) the palms sit on top of the
  bar pushing down, which is how the push is done.
- **Body with the stroke?** Yes. Arms from above her head to chest height, shoulders and head drop with the handle,
  hips go back at the bottom, sandals locked on the pad, hem moves a few px.
- **Water with the stroke?** Yes. Dry f0 and f2, trickle f4, thin stream f6 (handle level, the squeak frame), full
  stream with splash f8 to f13, thinning f14, last drops f18, dry f22. Stroke 2 the same from f26 (level f30, the
  second squeak).
- **Natural effort?** Yes: quick push (8 f), a beat at the bottom (6 f), slower lift (14 f), about one stroke a
  second.

Notes, not fails:
- The lift is drawn coarser than the push (steps of about 50 px held 4 f, against 18 to 45 px held 2 f). It reads as
  limited animation, not as a flip. One more drawing between f8 and f14 would smooth it if a later round has the budget.
- The saree drape and pallu border redraw between drawings (accepted by the orchestrator). With 7 drawings and the
  body bending it reads as cloth following the bend; same woman, same size, head covered in every drawing.
- Two very faint thin diagonal lines remain in the sky where the painted handle was, about screen (1525, 410) and
  (1508, 428). They are in the plate, so they do not flicker; seen only at 5x.
- The bucket's water surface is the plate's in every drawing except f6 and f8 (ripple, splash). It does not read as
  filling and emptying.

## All 10 questions on the changed cuts

| Q | S1-28 | S1-31 | S1-27 |
|---|---|---|---|
| 1 person | pass (pump woman, grey-blue saree, pallu over the head, sandals; same size in all drawings) | n/a | pass (same rooster, body locked) |
| 2 place | pass (left of the bucket and pump, back to us, never turns) | pass (nobody, his seat empty) | pass (on the stack, faces picture left) |
| 3 props | pass (one handle, water only while pumping, bucket under the spout) | pass (plate empty, brass lota below it, ring above it on the mat) | pass |
| 4 door | pass (padlocked door as painted) | n/a | n/a |
| 5 forbidden | pass (no face, no braid, no second person, no flutter) | pass (no toes, no hem) | pass (no hen, no flap, no straw or bamboo flutter) |
| 6 set | pass (pump, bucket, pad, wall, bulb are the plate) | pass | pass |
| 7 body | pass (hands joined to arms, arms to shoulders, grip on the bar in every drawing) | pass (glint on the rim, nothing floats) | pass (legs joined, tail joined) |
| 8 floor | pass (sandals on the pad, pixel-locked) | n/a | pass (toes in the straw) |
| 9 ghost | pass (one figure layer, clean swaps at f2 4 6 8 14 18 22 26 28 30 32 38 42 46, held frames differ only by the creep) | pass | pass (one head at f3, f9, f15, f21, f27, f33) |
| 10 plate | 1 small fail (hem patch, item 1); collar and sky clean | pass (plate and mats hold under the push, shadows soft, one way) | pass (bird behind the leaves, no seam) |

Lengths: S1-28 48 f (plan 48), S1-31 53 f, S1-27 36 f (plan 36). All 1920x1080, 24 fps.

## Files opened

Brief `prod/cuts/BRIEF-check-wave.md`; skill `continuity-check`; previous check `prod/cuts/check-F2F5.md`; card
`prod/cards/S1-28.md`; `NOTES.md` (Round 1) in `prod/cuts/S1-28`, `S1-31`, `S1-27`; `prod/cuts/S1-28/cutcheck-r1.txt`,
`build_r1.py`, `assets/plate-nohandle.png` (hem corner only); renders `render/cuts/S1-28.mp4`, `S1-31.mp4`,
`S1-27.mp4` (every frame). Not opened again this round: stage sheet, ledger, production notes and the other cards
(facts taken from the previous check), the fixer's own check sheets, the raw edit images.
