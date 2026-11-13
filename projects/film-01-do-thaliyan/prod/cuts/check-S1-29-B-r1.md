# Check S1-29-B round 1 (arm B, one-image key-frame method), 2026-11-13

Read-only check of `render/cuts/S1-29-B.mp4` (round 1 build, 18:23) against `prod/cards/S1-29.md` (updated: the leaf
may cover her while it opens), `board/STAGE-SHEET.md`, `board/LEDGER-S1.md` row S1-29 and
`prod/look/AMMA-colour-sheet.png`. 1920x1080, 24 fps, 84 frames = 3.5 s (plan 84: pass). Frames are cut-local
(f0 to f83), pixels are screen px at 1920 wide.

Change frames found by measurement on all 84 frames: f15, 17, 21, 23, 26, 29, 31, 56, 60, 64, 68, 74, 80. Every other
frame differs from the one before only by grain and the camera push. Each change frame was opened at 1:1 and the
hands, feet, leaf edge and head at 3x (eyes at 6x).

## Fail count: 2 (both small, both code fixes, no new image needed)

| # | Frames | Q | What I see | Fix |
|---|---|---|---|---|
| R1 | f21 to f25 | Q7 | Her foot is cut by a straight vertical line in the open gap under the leaf. The leaf's bottom edge sits about 55 to 70 px above the sill at its free end and under it the lit room floor shows. f21, f22: half a foot (three toes) ends in a vertical cut. f23 to f25: her picture-left foot is whole, the other foot is simply not there, and the floor where it should stand is in plain view under the door. The card now says the leaf "reaches the floor, nothing of her shows under it": here the leaf does not reach the floor and her foot stops in mid-air. At 1:1 it shows as a stub of foot at f21 and a one-footed stand at f23; clear at 3x. 5 frames. | In code: stretch the bottom of each leaf layer (L3, L4) down to the room floor line so the wood itself hides her feet, keeping the bottom edge's slope. If that looks stretched: one image, the same leaf states drawn down to the floor. |
| R2 | f56 to f64 | Q8 | The leading (picture-left) foot is not planted. Its toes are 11 px below the sill's top edge at f56, 16 px at f60 to f63, then at f64 the same foot is back at 10 px, about 10 px further toward picture right and about 12% smaller. So the foot lands past the sill on the verandah stone, sinks, then pulls back onto the sill while her weight is on it. Small at 1:1 (one swap), plain at 3x. | In code: place the two step drawings (sA, sB, below the knees only) so the leading foot's toes land where the f64 foot stands: about 6 px higher and 10 px toward picture right at f60, and size the foot nearer the f64 foot. No new image. |

## What round 1 fixed (the three B rows of `check-S1-29-AB.md`)

| Old row | Now |
|---|---|
| B1 two picture-right hands, flat forearm (Q7) | Gone. One fist of four fingers on the free edge f17 to f25, fingertips on the front of the wood, knuckles round the edge, the arm behind the leaf. At f26 that arm hangs at her side. One hand per side on every frame, no board, no second hand at 3x |
| B2 pale patch box beside the fist (Q10) | Gone. No box or lighter rectangle on the saree at 3x on f21, f23, f25 |
| B3 leaf covers her (Q4, card line) | No longer a fail: the card now allows it. See R1 for the "down to the floor" half of that line |

## Counts per question

| Q | Result | Note |
|---|---|---|
| 1 person, parts, print | pass | Grey bun with dark hair, bindi, black thread, maroon blouse at picture left, pallu over picture right, two green bangles each wrist, dry eyes: matches the colour sheet. One print from f21 to f83 above the knees; the hem border is drawn afresh on f56 and f60 (other motif spacing at 3x, not readable at 1:1 in 8 moving frames): noted as before, not counted. About 540 px tall in a 590 px opening = 0.92 |
| 2 place, facing | pass | Middle of the opening from the first frame she shows, never travels, faces us, looks out to picture left, both arms down from f26 |
| 3 props | pass | His steel plate empty, brass lota in front of it, both mats, her mat bare, no food, no steam, no ring added, bulb on and steady |
| 4 door | pass | Hinge picture right, swings inward, free edge always shorter than the hinge edge, never over the verandah, door ring kept, sun stripes leave the wood as it turns. States f15 (99%), f17, f21, f23, f26, f29, open at f31 as the card says. Longest hold of a part-open state is 4 frames (f17 to f20) |
| 5 forbidden, missing | pass | No hand on the door frame, no tears, no hair or pallu flutter (the hem moves only inside the step), nothing new on the floor. Eyes at f74 to f83: lids low, iris at the picture-left corner of the eye, not on the lower lid: reads as looking out to the left with the head coming down, not yet down at the mats. Close to the line; S1-30 has room to drop them |
| 6 set, framing | pass | Whole DOOR-M, same framing as arm A at f0 (mean difference under 1 level). Bulb tracked on all 84 frames: steady drift, largest step 0.8 px, no reversal |
| 7 body | FAIL 1 | R1. The fist at f17 with nobody seen is fine: she is behind the leaf and the reach to her shoulder is about 150 px, inside her arm's length |
| 8 floor levels | FAIL 1 | R2. Outside the step she stands right: toes on the sill's top edge with a contact shadow f26 to f55, toes at the sill's front edge from f64 |
| 9 double head, ghost | pass | Head swaps f74 and f80 sit on locked shoulders, the neck and thread join clean, no ghost. f73 to f74 is the bigger change (head about 10 px toward picture left and a little wider with the turn): reads as the head coming round and down |
| 10 plate, seams | pass | Plate steady outside the door, no seam at the doorway, no halo at the hair at 3x, no patch edge on the figure. (The straight cut on her foot is counted once, under Q7) |

## Sharpness next to arm A (as a viewer, f45, 1:1 and 2x side by side)

**Yes. B is now at least as sharp as A.** Flowers are five-petal flowers, the border motifs and the three hem lines are
clear, the face lines (brows, lids, wrinkles, the two cheek marks) hold, bangles are two clean rings. Next to A the
line is a touch finer and darker; A's face is slightly softer in the cheek. The softness named in the first check is
gone. The two figures are different drawings of her (B's print is denser, her bun sits lower): that only matters if
shots of A and B were mixed, and they are not.

## Ready to show Sourabh?

**Not as is by the rule (2 fails), but it is one short code pass away, and it is the arm to show.**
- R1 first. A foot that stops at an invisible line is the kind of thing he finds at full size, and it sits right in
  the door opening, the place the viewer is looking for those 5 frames.
- R2 can be fixed in the same pass. If time is short, show with R2 named up front; in motion it is one swap.
- Everything else reads: the door opens from her hand, she is uncovered standing still, the squint holds, the step
  is a step with a swinging hem, the head comes down on locked shoulders, and the figure is crisp.

## Files opened

- `prod/cuts/BRIEF-check-wave.md`, the `continuity-check` skill, `prod/cards/S1-29.md`, `prod/cuts/S1-29-B/NOTES.md`
  (all, Round 1), `prod/cuts/check-S1-29-AB.md`, `prod/cuts/S1-29-B/cutcheck-r1.txt`, `board/STAGE-SHEET.md`,
  `board/LEDGER-S1.md` (row S1-29), `prod/look/AMMA-colour-sheet.png`
- `render/cuts/S1-29-B.mp4`: all 84 frames extracted, frame-to-frame change measured on all 84; full size f45;
  doorway at 1:1 on f14, 15, 17, 21, 23, 26, 29, 31, 55, 56, 60, 64, 68; 3x leaf edge and hand f15, 17, 20, 21, 23,
  25, 26, 29; 3x feet f21, 23, 26, 29, 55, 56, 60, 63, 64, 68; 3x head f73, 74, 80, 83; 6x eyes f55, 74, 80
- `render/cuts/S1-29.mp4` (arm A): all 84 frames extracted; f45 beside B at 1:1 and 2x (head and torso, hem and
  feet); plate against B at f0, 14, 45, 83; bulb track on all 84 frames of both
- Not opened: the raw sheets, layer files and the builder's `chk/*.jpg`. The check was made on the renders. Scratch
  frames are in `/private/tmp/chk-s29b-r1/`.
