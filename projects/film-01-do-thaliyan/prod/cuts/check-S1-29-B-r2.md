# Check S1-29-B round 2 (arm B, one-image key-frame method), 2026-11-13

Read-only check of `render/cuts/S1-29-B.mp4` (round 2 build, 18:37) against `prod/cards/S1-29.md`,
`prod/cuts/S1-29-B/NOTES.md` (Round 2) and the two rows of `check-S1-29-B-r1.md`. 1920x1080, 24 fps, 84 frames = 3.5 s
(plan 84: pass). Frames are cut-local (f0 to f83), pixels are screen px at 1920 wide.

Change frames found by measurement on all 84 frames: f15, 17, 21, 23, 26, 29, 31, 56, 60, 64, 68, 74, 80 (the same 13
as round 1). Against the round 1 render, frame by frame: f0 to f14, f31 to f55 and f64 to f83 are the same picture
(0 to 26 px differ, grain); only f15 to f30 (door bottom, 700 to 6000 px) and f56 to f63 (step, about 1500 px) changed.
Every change frame was opened at 1:1, the leaf bottom at 3x and 6x on f14, 15, 17, 20, 21, 22, 23, 25, 26, 28, 29, 31,
the feet at 3x on f55 to f68, the hand and head at 3x.

## Fail count: 1 (new, small, code fix). R1 and R2 of round 1 are both fixed.

| # | Frames | Q | What I see | Fix |
|---|---|---|---|---|
| N1 | f15 to f30 | Q10 | The leaf's bottom edge has a step in it. The part of the leaf next to the free edge reaches down to the sill line (y about 792); the rest of the leaf stops about 9 px higher (y about 783) over a flat near-black band. The low part is not one plank: it is about 13 px wide at f15, 20 px at f17, 15 px at f21, 29 px at f23, 34 px at f26 and the whole leaf at f29, so the step walks along the door bottom from state to state, with a hard vertical edge where the two bottoms meet. It reads as the edge of the stretch, not as a door. At 1:1 it is a small notch at the bottom of the door (clearest on f23 to f28, where the leaf is narrow and dark); plain at 3x. Nothing of her is involved. | In code: stretch every column of each leaf state to the same bottom line (the one the free-edge part already has), or give every column the same 9 px dark band. One bottom edge per state, no step. No new image. |

## The two round 1 rows

| Row | Now |
|---|---|
| R1 foot cut by an invisible line under the leaf (Q7), f21 to f25 | **Fixed.** No open gap under the leaf on any state. f21, f22: her picture-left foot ends at the leaf's own free edge, wood in front of it, the wood goes to the sill. f23 to f25: the picture-left foot is whole on the sill, the other foot is behind wood (the dark band under the leaf is solid, no skin in it). f26: both feet whole. Nothing of her ends in mid-air at 3x or 6x |
| R2 leading foot not planted (Q8), f56 to f64 | **Fixed.** Toes of the picture-left foot measured at x 1578 to 1619, bottom y 807 on f56, f59, f60, f63 and x 1577 to 1617, y 808 on f64: one spot, 1 px. Hem, body and the back foot move around it (back heel up at f60, toes on the sill). No landing past the sill, no pull back. No box or edge where the foot was put back under the hem at 3x |

## Counts per question

| Q | Result | Note |
|---|---|---|
| 1 person, parts, print | pass | Same figure as round 1 (f31 to f55 and f64 on are the same pixels): grey bun, bindi, thread, maroon blouse picture left, pallu picture right, two green bangles each wrist, dry eyes. One print above the knees f21 to f83. Hem border drawn afresh on f56 and f60, as before: not counted |
| 2 place, facing | pass | Middle of the opening from the first frame she shows, never travels, faces us, looks out to picture left, arms down from f26 |
| 3 props | pass | Plate empty, lota in front of it, both mats, no food, no steam, bulb on and steady |
| 4 door | pass | Hinge picture right, swings inward, free edge shorter than the hinge edge (the top slopes; the bottom is now level), never over the verandah: the lowest wood stops at the sill line and the pale sill strip stays in view under it. Covers her down to the floor, as the card allows. Open at f31 |
| 5 forbidden, missing | pass | No hand on the frame, no tears, no flutter, nothing new on the floor. Eyes f74 to f83 as in round 1: low lids, looking out to picture left, not yet down |
| 6 set, framing | pass | Whole DOOR-M. Bulb drift steady, largest step 0.64 px, no reversal |
| 7 body | pass | One fist on the free edge f17 to f25, arm behind the leaf, hand at her side from f26. Feet: see R1 |
| 8 floor levels | pass | Toes on the sill f26 to f55, on the sill's front edge f56 to f83, planted through the step: see R2 |
| 9 double head, ghost | pass | f74 and f80 on locked shoulders, clean neck join, no ghost (same pixels as round 1) |
| 10 plate, seams | FAIL 1 | N1. Outside the doorway every swap changes no more than an ordinary frame of the push (13 swaps measured). No patch edge on the figure |

## Seen, not counted

- The leading foot on f56 to f63 is the long forward-pointing drawing (about 50 px tall against 30 px for the standing
  foot). At f64 it becomes the standing foot in the same place: one swap, in place, reads as the foot settling.
- The stretched wood is a little softer at the leaf bottom on f21 to f28. Not readable at 1:1.
- f15: the leaf bottom sits 3 to 9 px lower than the closed door of f14. Inside one swap, not seen in motion.

## Ready to show Sourabh?

**By the rule no (1 fail), in practice it is one 5-minute code pass away.** Both things round 2 was sent to fix are
fixed and nothing about her is wrong on any frame: she is whole, planted, sharp, one print. What is left is a notch
in the bottom of the moving door for 16 frames. If round 2 is truly the last round, it can be shown with N1 named up
front; he will only find it by stepping f23 to f28 at full size. My call: do the code pass first (same stretch, every
column to one line), then show.

## Files opened

- `prod/cuts/BRIEF-check-wave.md`, the `continuity-check` skill, `prod/cards/S1-29.md`, `prod/cuts/S1-29-B/NOTES.md`
  (all, Round 2), `prod/cuts/check-S1-29-B-r1.md`, `prod/cuts/S1-29-B/cutcheck-r2.txt`
- `render/cuts/S1-29-B.mp4`: all 84 frames extracted; frame-to-frame change on all 84; difference to the round 1
  frames on all 84; full size f45; doorway at 1:1 on f14, 15, 16, 17, 20, 21, 22, 23, 25, 26, 29, 31; leaf bottom 3x on
  f14, 15, 17, 20, 21, 22, 23, 25, 26, 28, 29, 31 and 6x on f14, 15, 17, 21, 23, 26, 29, 31; hand 3x f17, 21, 23, 26;
  feet 3x f55, 56, 59, 60, 63, 64, 67, 68 with toe positions measured f54 to f69; figure 1:1 f55, 56, 60, 64, 68, 74,
  80; head 3x f73, 74, 80, 83; bulb track on all 84; plate outside the doorway at all 13 swaps
- Not opened: the layer files, sheets and the builder's `chk/*.jpg`. Not reopened this round: `board/STAGE-SHEET.md`,
  `board/LEDGER-S1.md`, `AMMA-colour-sheet.png` (read in round 1; the figure pixels are unchanged). Scratch frames in
  `/private/tmp/chk-s29b-r2/`.
