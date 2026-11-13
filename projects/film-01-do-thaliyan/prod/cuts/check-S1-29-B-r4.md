# Check S1-29-B round 4 (door opening, Sourabh's approved staging), 2026-11-13

Read-only check of `render/cuts/S1-29-B.mp4` (round 4) against `director/wave2/BRIEF-door-open-S1-29.md`,
`prod/cards/S1-29.md`, `board/STAGE-SHEET.md`, ledger row S1-29 and `prod/cuts/S1-29-B/NOTES.md` (Round 4).
1920x1080, 24 fps, 84 frames = 3.5 s (plan 84: pass). Frames are cut-local, pixels are screen px.

Measured on all 84 frames: door changes at f15, 17, 20, 23, 27, 30, 31, then 56, 60, 64, 68, 74, 80. Against
`render/cuts/S1-29-B-r3.mp4`, frame by frame: f0 to f16 and f30 to f83 are the same picture (0 to 56 px differ, grain);
only f17 to f29 changed. Outside the doorway no swap changes more than an ordinary frame of the push.

## Question 0 (the focus, f14 to f32, as a viewer at full screen): YES, with one fail

**A viewer sees HER open the door.** From f17 to f26 her fist is closed on the brass ring at the leaf's free edge, and
on every one of those frames the arm is drawn whole from the maroon sleeve to the fist: sleeve, upper arm, elbow,
forearm, two green bangles, fist. The leaf moves twice while she holds it (f20, f23) and the fist travels with the ring
both times (ring x about 1620, 1650, 1708), the arm changing from elbow out, to bent, to across her front. That is a
pull, and the door follows it. Neither of the two rejected readings is there: no hand without a body, and no door
swinging with nobody on it once she is in view.

| f | Leaf (share of the opening) | What a viewer sees | Joined? |
|---|---|---|---|
| 14 | shut | door | |
| 15, 16 | 99% (dark slit about 15 px at picture left) | the door moves, nobody | **see F1** |
| 17 to 19 | 59% | hair, half an eye, sleeve, whole arm, fist on the ring, saree, toes | yes |
| 20 to 22 | 48% | her face, shoulder, bent arm, fist on the ring, one foot | yes |
| 23 to 26 | 28% | all of her, arm across her front to the ring; the other arm hangs behind that fist, sleeve to hand | yes, both arms |
| 27 to 29 | 14% | let go: the arm hangs a little away from her thigh, hand open | yes, both arms |
| 30 | 14% | both arms down | yes |
| 31 on | open | as round 3 | yes |

## Fail count: 1 (small, timing only, no new image)

| # | Frames | Q | What I see | Fix |
|---|---|---|---|---|
| F1 | f15, f16 | Q0 | The door's first movement has no cause. The leaf comes off the jamb (a dark slit about 15 px wide, top corner dropped) for two frames with nothing of her in picture; her hand is first seen at f17. It is short (83 ms) and small, but it is the one moment in the cut where the door moves by itself, which is the thing Sourabh rejected. | Code: drop leaf state L1. Hold the plate shut through f16 (or f14) and let the first frame the door moves be the first frame with her hand on the ring (the f17 picture). Then no frame before the let-go has a moving door without her arm on it. |

## Viewer notes on the focus (not counted: timing and spacing, outside the questions)

1. **The first swing is one jump.** Shut (f14, or 99% at f16) to 59% at f17 is 40% of the opening in one frame, and she
   appears already holding the ring. The next move is small (59 to 48%), then 48 to 28, 28 to 14, 14 to open. So the
   door goes: big pop, near pause, pull, pull, gone. It reads as her opening it, but as a quick snap, not a smooth
   pull. One more state between shut and 59% with her hand on the ring would even it out (one image, or accept).
2. **The let-go is one swap.** f26: fist across her front on the ring. f27: the same arm hanging on the other side of
   her body, about 170 px away. No drawing in between, so the arm jumps. Image 2's unused cell C was meant for this
   gap. The leaf's last two moves (f27, f31) happen with no hand on it; that reads as the door carrying on after the
   release, which is fine.
3. Soft feather at 5x on the bottom of the picture-left sleeve (f17 to f19) and near the pulling forearm (f23 to f26).
   Not seen at 1:1.
4. The card (item 3) says the picture-RIGHT hand holds the edge and (items 4, 10) "no ring in this master". The
   approved round 4 staging uses the picture-LEFT arm, and DOOR-M has the ring painted (f0 to f14 are the plate). The
   card is out of date on both; not a fail of the render.

## Counts per question

| Q | Result | Note |
|---|---|---|
| 0 focus: she opens it | 1 fail | F1. Otherwise yes: joined arm on the ring f17 to f26, the door moves with it |
| 1 person, parts, print | pass | Same face, grey bun, bindi, thread, maroon blouse picture left, pallu picture right, two green bangles each wrist, dry eyes. One print: body and face are the held base under the arm patches; same size on every frame |
| 2 place, facing | pass | Middle of the opening from her first frame, never travels, faces us, looks out to picture left |
| 3 props | pass | Plate empty, lota in front of it, both mats, bulb on and steady, no food, no steam |
| 4 door | pass | Hinge picture right, swings inward, gap at picture left, free edge shorter than the hinge edge on every state, never over the verandah, bottom on the sill. The ring stays on the leaf and moves with it |
| 5 forbidden, missing | pass | No hand on the door frame, no tears, no flutter, nothing new on the floor, eyes level |
| 6 set, framing | pass | Whole DOOR-M, steady push |
| 7 body | pass | Every hand joined to its arm and body on every frame f17 to f83; never more than two hands, one on the door at most. At f23 to f26 the picture-right arm runs behind the pulling fist, sleeve above it, forearm and hand below it |
| 8 floor levels | pass | f17 to f22 the foot ends at the leaf's own edge with wood in front; f23 on both feet whole on the sill. Step f56 to f68 as round 2 |
| 9 double head, ghost | pass | No ghost at f17, 20, 23, 27, 30. f74, f80 unchanged |
| 10 plate, seams | pass | Holds are still (f17 to f19, f20 to f22, f23 to f26, f27 to f29 change only by grain). No patch box at 3x; soft feather only at 5x (note 3) |

## Files opened

`render/cuts/S1-29-B.mp4` (all 84 frames measured; f14, 15, 17, 20 at full screen; f14 to f33 and f55 at 1:1; arm at
3x on f17, 20, 23, 27; fist at 5x on f23, f26; feet at 4x on f17, 20, 23, 27; release at 3x on f27, 29, 30; head at 5x
on f17, f19; step f55, 56, 60, 64, 68 and head f73, 74, 80, 83 at 1:1), `render/cuts/S1-29-B-r3.mp4` (frame diff),
`prod/cuts/S1-29-B/NOTES.md`, `cutcheck-r4.txt`, `prod/cards/S1-29.md`, `board/STAGE-SHEET.md`, `board/LEDGER-S1.md`
row S1-29, `director/wave2/BRIEF-door-open-S1-29.md`, `prod/cuts/check-S1-29-B-r2.md`.
