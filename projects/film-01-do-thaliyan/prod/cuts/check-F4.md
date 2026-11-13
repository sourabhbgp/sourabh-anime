# Check F4 (FACE-LOW): S1-30 and S1-33

Checker, read-only, 2026-11-13. Renders: `render/cuts/S1-30.mp4` (67 f) and `render/cuts/S1-33.mp4` (132 f), both
1920x1080, 24 fps, lengths as planned. Frames are cut-local.

**Result: S1-30 = 2 fails (+1 warning). S1-33 = 5 fails.** The method itself is clean (no ghost, no seam, plate
still). The fails are in what the drawings show: the three patch sheets do not agree with each other, so the face
jumps where the cut moves from one sheet to the next.

## FOCUS (judged first, as a viewer at full screen)

| Beat | Reads? | What I see |
|---|---|---|
| S1-30 rest, f0-18 | yes | Worried, eyes level to picture left on the lane |
| S1-30 blink, f19-22 | yes, smooth | 4 drawn frames, lids only, no pop |
| S1-30 eyes drop, f23 | yes | Comes out of the blink already down and left. The blink hides the move. Good |
| S1-30 SEEN, f39 then f44 | reads, but as ALARM | Eyes go wide with white above the iris, mouth opens with a dark gap, corners down. Irises stay on the same spot (measured), so she is still looking at the plate. See warning W1 |
| S1-33 cheeks, f4 and f10 | NO | Only the mouth closes at f4. f10 is almost the same drawing as f4. For 30 frames (f10-40) she stares wide-eyed with a shut mouth. No cheek lift is visible. Fail 4 |
| S1-33 smile arrives, f41 | NO, it POPS | The whole upper face changes in one frame. Fail 3 |
| S1-33 smile, f47-88 | yes | Small closed smile, inner brows up, close to the approved pilot smile. Not a sweet grandmother: the brows keep the ache in it |
| S1-33 smile blink, f89-96 | yes, smooth | Lids only |
| Tears, wet shine | none | Only the normal eye highlight, same in every state |
| Same face as the colour sheet | yes | Same woman as the sheet and as the pilot (bindi, lines, nose, thread, hair). Hair is greyer on top than the sheet, same as the approved pilot and S1-29 |

## Failed items

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| 1 | S1-30 | Q2 (join from S1-29) | S1-29 f83 ends with the head dipped to picture left AND the eyes already down. S1-30 f0 opens chin up (we look under her jaw), eyes level on the lane, held 19 frames, then she looks down again. The look down happens twice and the head pops back up across the cut. Side, clothes, hair and light do join | Cheapest, 0 images: S1-29 ends on its level head with eyes on the lane (drop the tip, or stop on a drawing with the eyes still up), so the only look down is S1-30 f23. The other way is a new FACE-LOW base with the head tipped (card item 6), which rebuilds all 4 images. Sourabh's call |
| 2 | S1-30 f39-66 and S1-33 f0-40 | Q1 (part changes inside one camera) | In the seen in-between, seen, cheeks in-between and cheeks cells the eyebrows are thin, grey and blurred like smoke, most at the inner ends. In rest, blink, dropped and smile they are thick, black and crisp. Seen at full screen: brows go soft at S1-30 f39, snap back hard at S1-33 f41 | 0 images: paste those four cells through the EYES mask (under the brows) so the base's crisp brows stay, as the blink already does. If the brow rise is wanted, one in-place edit per cell: "change ONLY the brows, same thick black line as the base" |
| 3 | S1-33 f41 | FOCUS + Q9 (change not on one locked drawing) | Largest step of both cuts (face change 7.3 against 3.3 to 3.8 for the other swaps). In ONE frame: upper lids fall by half, lower lids rise, irises grow about 15%, brows turn thick and the picture-left brow jumps up, two moles appear, the mouth changes. The "in-between" at f41 only in-betweens the mouth: f41 and f47 have the same upper face. This is the lid step the builder noted, and it does not read as cheeks pushing up, it reads as a different drawing cut in | Make the lids arrive before the mouth. One in-place edit of the cheeks cell: lower lids pushed up, upper lids a third down, irises the SAME size and place as in "seen", crisp brows. Use it as the cheeks state f10-40 (fixes item 4 too). Then f41 changes mouth and the last part of the lids only. Also scale or redraw the smile cells' irises to the size of the other cells |
| 4 | S1-33 f4-40 | FOCUS | The cheek lift cannot be seen: f4 and f10 differ by a hair, eyes stay wide open with white above the iris | Same new cheeks cell as item 3. No extra image |
| 5 | S1-33 f41-131 | Q5 (card: no eyes lifting to the lane) | In "seen" and "cheeks" the irises sit on the lower lid: she looks DOWN at the plate. From f41 the irises sit in the middle of a narrow eye: she looks sideways to picture left, almost level. On screen her eyes leave the plate when she smiles, as if she smiles at someone in the lane | In-place edit of the smile cell (and its two blink halves): "change ONLY the irises: lower, resting on the lower lid, looking down and left". Or draw the new smile eyes from the fixed cheeks cell |
| 6 | S1-33 f41-131 | Q1 | Two dark moles pop on at f41 on the picture-left cheek by the hair (about x 968, y 612 at f131, 15 px, visible at full screen). Not there from S1-30 f0 to S1-33 f40. Judged: a FAIL, because a mark that appears on a close-up face mid-shot is seen | 0 images: paint them out of the four sheet 3 cells (they came from FF-base, attached for the smile). If S1-38 must match, add them to the base from S1-30 f0 instead. One or the other, never mid-cut |

Item 2 is one root cause counted once per cut (S1-30 and S1-33), so: S1-30 = items 1, 2. S1-33 = items 2, 3, 4, 5, 6.

## Warning (not counted, creator's call)

- **W1, S1-30 f44-66 and S1-33 f0-3:** the card asks "lids lift, brows rise a little, lips part a hair". The render
  has white above both irises and an open mouth about 12 px tall with the corners down. It reads as fright or
  dismay, not as "he ate". If a quieter "she sees it" is wanted, 0 images: keep the seen eyes and use the mouth of
  the in-between (f39, lips barely parted) as the final mouth.

## Passed

- Q3, Q4, Q8: nothing to judge (no props, door leaf out of sight, no feet).
- Q5 S1-30: no bulb, towel, shelf, hand, smile, tears, flutter. Lintel at the top, sunlit wall and jamb at picture left.
- Q6: framing as the card (head about 45 to 93% of the width, right third). Push continues over the two cuts.
  S1-30 f66 to S1-33 f0: same state, same window, no slide (only the leaf shadows step, they run on film time).
- Q7: head, neck and shoulders possible. Pallu picture right, blouse picture left, black thread.
- Q9 (ghost): no double line at any swap. Each frame is one drawing.
- Q10: every swap changes pixels inside the face only (heat map of all 10 swaps). Hair, bun, saree, wall and room
  move with the camera only. No mask edge, no seam, no tone band, no hair or cloth flutter.
- Timing: swaps land on the card's frames (S1-30: 19, 20, 22, 23, 39, 44. S1-33: 4, 10, 41, 47, 89, 91, 95, 97).
  No frozen or repeated frames.

## Counts per question

| Q | S1-30 | S1-33 |
|---|---|---|
| FOCUS | 0 (1 warning) | 2 (items 3, 4) |
| Q1 | 1 (item 2) | 2 (items 2, 6) |
| Q2 | 1 (item 1) | 0 |
| Q5 | 0 | 1 (item 5) |
| Q3, Q4, Q6, Q7, Q8, Q9 ghost, Q10 | 0 | 0 |
| **Total** | **2** | **5** |

## Files opened

- `prod/cuts/BRIEF-check-wave.md`, `prod/cuts/S1-30/NOTES.md`, `prod/cuts/S1-33/NOTES.md`, `prod/cards/S1-30.md`,
  `prod/cards/S1-33.md`, `prod/pilots/s1-38-40/NOTES.md`, `prod/cuts/S1-30/cutcheck.txt`, `prod/cuts/check-S1-29.md`
  (end), `board/STAGE-SHEET.md`, `board/LEDGER-S1.md` (rows S1-29 to S1-33)
- `prod/look/AMMA-colour-sheet.png`, pilot frame 30 of `render/pilot-s1-38-40.mp4` (full size)
- `render/cuts/S1-30.mp4`: all 67 frames extracted, frame-to-frame change measured on all. Full size f0. Face at 1x
  f18, 19, 20, 22, 23, 38, 39, 44, 66. Eyes at 2x f38, f44
- `render/cuts/S1-33.mp4`: all 132 frames extracted, change measured on all. Full size f131. Face at 1x f0, 4, 10,
  40, 41, 47, 88, 89, 91, 95, 97, 131. Eyes at 2x and cheek at 3x f40, f41
- `render/cuts/S1-29.mp4`: head at 3x f60, 73, 79, 83, full size f83
- Heat map of the changed pixels at all 10 swaps
- Not opened: the raw sheets and `chk/*.jpg`, the build scripts. `director/PRODUCTION-S1.md` and `prod/masters/`
  were not re-read for this group (no set, prop or door in these two cuts). The check was made on the renders
