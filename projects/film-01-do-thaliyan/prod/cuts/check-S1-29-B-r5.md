# Check S1-29-B round 5 (smoother door opening, in-betweens), 2026-11-13

Read-only check of `render/cuts/S1-29-B.mp4` (round 5) against `prod/cuts/S1-29-B/NOTES.md` (Round 5), the round 4
check and the render before it, `render/cuts/S1-29-B-r4b.mp4`. 1920x1080, 24 fps, 84 frames = 3.5 s (plan 84: pass).
Frames are cut-local, pixels are screen px.

Measured: against r4b only f14 to f30 differ (f22 and f26 are the same picture); f0 to f13 and f31 to f83 are
identical to r4b and to r3 (0 to 6 px differ), so the earlier passes on the step and head turn (f56 to f80) stand.

## Question 0 (the focus, f13 to f32, as a viewer): YES, she opens the door, and it is smoother than r4b

| f | Leaf (share open, measured) | What a viewer sees | Joined? |
|---|---|---|---|
| 13 | shut | door | |
| 14, 15 | 16% | hair, half an eye, sleeve, elbow-out arm, fist on the ring, saree, toes, in a 50 px gap | yes |
| 16, 17 | 25% | the same strip of her, moved right with the door edge | yes |
| 18, 19 | 33% | the same again | yes |
| 20, 21 | 41% | the same, now where she will stand (round 4 key A) | yes |
| 22, 23 | 51% | her face, bent arm, fist on the ring, one foot | yes |
| 24, 25 | 64% | all of her, arm across her waist, fist on the ring | yes |
| 26, 27 | 72% | arm across to the ring, other arm hanging behind it | yes, both |
| 28, 29 | 89% | let go: arm still across, open hand a palm from the ring | yes, both |
| 30 | 94% | arm coming down, open hand in front of the thigh | yes, both |
| 31 on | open | both arms down | yes |

- **She opens it.** From the first frame the door moves (f14) her fist is on the ring with the arm drawn whole from
  the sleeve. The door never moves alone before the let-go. Round 4 fail F1 (door moving with nobody, f15, f16) is
  fixed.
- **Every hand is joined to its owner** on every frame f14 to f32. Never more than two hands, one on the door.
- **Smooth, compared with r4b.** r4b: shut to 41% in one frame, then holds of 3, 3, 4, 4 frames and the arm jumping
  from the ring to her side in one swap. r5: nine door states on twos, largest step 16%, no hold over 2 frames, and
  the let-go is ring, open hand near the ring, hand at the thigh, side. First pull, swing and let-go all read as one
  movement now.
- **The first pull (code, f14 to f19) is not a warp or a stretch.** At 3x her strip is the same drawing, pixel for
  pixel, cut straight at the leaf edge; face, arm, fist and print keep their shape and size. The ring stays round.
  The leaf is the door drawing narrowed about the hinge, planks even, bar and ring on it. **It is a slide** (F1).

## Fail count: 2 (both small; the focus passes)

| # | Frames | Q | What I see | Fix |
|---|---|---|---|---|
| F1 | f14 to f20 | Q8 (Q2, Q9) | She slides. Her visible strip is one drawing moved with the door edge: about 85 px to picture-right in 6 frames (27 px per drawing), toes included, then she stands still from f20. Her toes glide along the sill with no step. Above the hem it reads as her going back with the door she is pulling, which is natural; the toes are what give it away (about 15 px wide, at the bottom of the gap). This is the gate's real `print` fail (f16, f18, f20). | Code only: hide the toes on f14 to f19 (end her strip at the saree hem; the room floor is dark there). With no feet seen, moving with the door reads as her stepping back. No new image. |
| F2 | f24, f25, f28, f29 | Q10 | Patch edges on the two new arm drawings, seen at 1:1 when looked for, clear at 2x: (a) the picture-left sleeve cuff is stepped, a second cuff block sits shifted right with a small maroon bar sticking out over the saree border (f24, f25) and a pale notch at its top corner (f28, f29); (b) a pale tab about 15 px long in the dark room left of her waist; (c) smeared print spots along the top of the forearm. Four frames each pair, low contrast. | Code only: tighten the arm polygons at the cuff so the base sleeve is not doubled, and paint the pale tab with the room colour. Or accept: a viewer at speed will most likely not see it. |

## Viewer notes (not counted: timing, taste)

1. f20 to f22: she stops and the door edge wipes across her, so her face appears in one step (half an eye to the
   whole face). Reads fine, it is the moment she comes into view.
2. Door spacing 0, 16, 25, 33, 41, 51, 64, 72, 89, 94, 100. The one uneven spot is 72 to 89 on the let-go frame
   (f28): the door jumps ahead as her hand opens. Reads as the door carrying on.
3. f29 to f30: the forearm goes from across her waist to hanging in one drawing held one frame (hand travels about
   110 px). Much better than r4b's 170 px swap with nothing between; one more in-between would finish it, or accept.
4. f13 to f14: the shut door's strong light streaks change to the leaf's fainter ones (as round 4).
5. The leaf's top edge slants about the same at 16% as at 41%; at 16% it should slant less. Not seen as wrong.
6. Faint lighter halo round the ring at f24, f25 (model pixels round the fist), 2x only.

## Counts per question

| Q | Result | Note |
|---|---|---|
| 0 focus: she opens it, smooth | pass | Hand on the ring from f14, joined throughout, clearly smoother than r4b |
| 1 person, parts, print | pass | Same face, grey bun, bindi, thread, maroon blouse, pallu, two green bangles each wrist, dry eyes; same size on every frame |
| 2 place, facing | pass from f20 | Middle of the opening, faces us, looks out to picture left. f14 to f19 she travels with the door (F1) |
| 3 props | pass | Plate empty, lota in front, both mats, bulb on and steady, no food, no steam |
| 4 door | pass | Hinge picture right, swings inward, gap at picture left, free edge shorter than the hinge edge on every state, bottom on the sill, ring on the leaf |
| 5 forbidden, missing | pass | No hand on the door frame, no tears, no flutter, nothing new on the floor |
| 6 set, framing | pass | Whole DOOR-M, steady push |
| 7 body | pass | Every hand joined to arm and body f14 to f83; two hands at most; no extra arm |
| 8 floor levels | 1 fail | F1 toes slide on the sill f14 to f20. From f22 feet whole and still on the sill |
| 9 double head, ghost | pass | No ghost at any swap f14 to f31; f22 to f31 registered on the held head (gate 0.0 to 0.1 px) |
| 10 plate, seams | 1 fail | F2 patch edges f24, 25, 28, 29. Plate outside the doorway identical (gate 0 px); holds still |

## Files opened

`render/cuts/S1-29-B.mp4` (all 84 frames extracted and measured; doorway f13 to f32 every frame at 1:1; first pull
f14, 16, 18, 20 at 2x and 3x: arm, head, feet, leaf top; arms f22, 24, 26, 28, 30, 31 at 2x; sleeve and waist f24,
f28 at 5x; feet f14, 20, 22, 24, 28, 31 at 1:1; f20 at full screen), `render/cuts/S1-29-B-r4b.mp4` (all frames,
frame diff, doorway f13 to f32), `render/cuts/S1-29-B-r3.mp4` (frame diff), `prod/cuts/S1-29-B/NOTES.md` Round 5,
`prod/cuts/S1-29-B/cutcheck-r5.txt`, `prod/cuts/check-S1-29-B-r4.md`, `prod/cuts/BRIEF-check-wave.md`.
