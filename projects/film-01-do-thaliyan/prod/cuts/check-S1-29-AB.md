# Check S1-29 A/B (wave 2 pipeline test), 2026-11-13

Read-only check against `prod/cards/S1-29.md`, `board/STAGE-SHEET.md`, `board/LEDGER-S1.md` row S1-29.
- **A** = `render/cuts/S1-29.mp4` (layered method, round 1 fix).
- **B** = `render/cuts/S1-29-B.mp4` (one-image key-frame sequence, first build).

Both are 1920x1080, 24 fps, 84 frames = 3.5 s (plan 84: pass). Frame numbers are cut-local (f0 to f83). Pixels are
screen px at 1920 wide. Each arm was judged on its own with all 10 questions, at 1:1 on every change frame and at 3x
or 4x on hands, feet, head and the leaf edge.

Change frames found by measurement: A f15, 17, 19, 22, 25, 28, 31, 56, 60, 64 (settles f65 to f67), 74, 80.
B f15, 17, 20, 22, 24, 27, 30, 56, 60, 64, 68, 74, 80. No other frame changes in either arm.

## Fail counts

| | Picture fails | Card-line fail (leaf covers her) | Total |
|---|---|---|---|
| A | 2 (both Q7) | 1 (Q4) | **3** |
| B | 2 (Q7, Q10) | 1 (Q4) | **3** |

All six fails of the first check (`check-S1-29.md`) are gone in A: one print from f19 to f83, no slide, warm floor
under her, a real step, eyes near level, no halo at 3x. The fails below are new ones, all inside the door opening.

## Failed items, A

| # | Frames | Q | What I see | Fix |
|---|---|---|---|---|
| A1 | f15 to f21 | Q7 | Her feet and hem are in FRONT of the leaf while her body is BEHIND it. f15 to f18: the leaf fills 90% and 72% of the opening and both bare feet stand under its bottom edge, as if the door hung in the air above them. f19 to f21: the leaf covers her picture-right half, but the hem flares out over the leaf's bottom corner and both feet are in front of it. Clear at 1:1, 7 frames. | Clip the figure to the leaf: where the leaf is, nothing of her shows, down to the floor (as B does). Or raise nothing and paint the room floor under the leaf. |
| A2 | f17, f18 | Q7 | A pale strip of arm with the green bangle, about 4 px wide and 125 px tall, hangs on the free edge under the door ring and ends in a point. Her fingertips sit alone about 90 px above it. A floating part. The notes call it a 2 px line; with the bangle it reads as a piece of arm at 1:1. | Paint the strip out with the wood beside it, keep only the fingers. |
| A3 | f15 to f21 | Q4 (card item 4) | The leaf covers her. The card says the leaf "never covers her" and she "appears in the gap at the picture-left edge". | See "The leaf over her" below. |

## Failed items, B

| # | Frames | Q | What I see | Fix |
|---|---|---|---|---|
| B1 | f24 to f26 (small at f17 to f19) | Q7 | Two picture-right hands. A fist grips the leaf edge, and under it a second hand hangs down with the fingers pointing at the floor. Above the fist the forearm is a flat pale board with square corners. At 1:1 it shows as a pale stick beside the door. At f17 to f19 the same hanging-hand shape sits under the fist in the 6 px sliver of her at the leaf edge: it reads as a fist there, the second shape is only clear at 3x. | f24: use the f22 hand patch (one fist, no forearm), or paint out the hanging hand and the board. No new image needed. |
| B2 | f20 to f23 | Q10 | A pale rectangle with straight edges lies on the saree beside the fist: about 20 by 80 px at f20, 20 by 40 px under the fist at f22. It is the edge of the pasted hand part. Visible at 1:1 as a lighter box. | Feather the hand patch or cut it to the fist's outline. |
| B3 | f15 to f24 | Q4 (card item 4) | The leaf covers her, as the notes say. | See "The leaf over her" below. |

## Counts per question

| Q | A | B | Note |
|---|---|---|---|
| 1 person, parts, print | pass | pass | Grey bun, maroon blouse at picture left, pallu on picture right, green bangles, dry eyes in both. A: one print f19 to f83. B: one print above the knees f20 to f83; the hem border is drawn afresh at f56 and f60 (other motifs at 3x, not readable at 1:1 in 8 moving frames): noted, not counted |
| 2 place, facing | pass | pass | Middle of the opening, facing us, looking out to picture left, arms down from f22 (A) and f27 (B) |
| 3 props | pass | pass | His plate empty, brass lota in front of it, both mats, her mat bare, no food, no steam, no ring added |
| 4 door | FAIL 1 | FAIL 1 | Hinge picture right, swings inward, free edge always shorter, never over the verandah, door ring kept, ajar never held, open = plain warm opening: right in both. The leaf covers her: A3, B3 |
| 5 forbidden, missing | pass | pass | No hand on the frame, no tears, no flutter, nothing new on the floor. Eyes at f80 to f83 are the 6 degree eyes in both: lids low, gaze to picture left, not dropped to the mats |
| 6 set, framing | pass | pass | Whole DOOR-M. Plate tracked on all 84 frames: steady drift toward the door, no step over 1 px, no reversal. A pushes a little further than B (bulb travels 25 px in A, 23 px in B) |
| 7 body | FAIL 2 | FAIL 1 | A1, A2, B1. The step is a real step in both (one foot leads, the other heel lifts, hem swings) |
| 8 floor levels | pass | pass | Feet on the warm room floor at the sill with a contact shadow, then on the sill. Nobody hangs or sinks |
| 9 double head, ghost | pass | pass | Head swaps at f74 and f80 sit on locked shoulders, neck joins clean, no ghost. B's f74 head is about 8% taller than its f73 head (A: about 5%): reads as the head coming forward, noted |
| 10 plate, seams | pass | FAIL 1 | Plate steady outside the door in both, no seam at the door rectangle, bulb steady. B2 |

Small things seen, not counted: A f56, a short dark crease line at the picture-left hem (3x only). B f20 to f21, the
contact shadow under her visible foot ends in a straight vertical cut at the leaf edge (3x only). B opens one frame
early (f30, card f31).

## The leaf over her (asked in the prompt)

Both arms break the card line, not only B. On screen:

- **B reads right.** f15 the door moves and nobody is seen, f17 a fist comes round the free edge, f20 to f24 she is
  uncovered from picture left with her hand still on the edge, f27 the arms are down. That is how a door opened from
  inside looks, and the leaf goes down to the floor so nothing contradicts it. A viewer will not work out the swing
  arc. I would change the card line to "the leaf may cover her while it opens, down to the floor; she never travels"
  and keep B's staging. The card's own version (she appears in the gap and walks to the middle) brings back the slide
  and the print problem.
- **A reads wrong**, only because of A1: the same idea, but her feet and hem stay in front of the door.

## Side by side, as a viewer at full size

| | A | B | Better |
|---|---|---|---|
| The door | Leaf states even. Feet under the door f15 to f21, arm strip f17 | Leaf states even, leaf reaches the floor, fist on the edge | **B** |
| Her entrance | From f19 she stands with both arms down while the leaf is still swinging: the door seems to open by itself. Her fingers show only f15 to f18, tiny, at shoulder height | Her hand is on the edge from f17 to f26, then drops. She opens the door. Spoiled for 3 frames by the double hand (B1) | **B**, once B1 is fixed |
| The step | Real but small: front foot onto the sill, back heel up, 1.5% growth. Clean drawing | Bigger and clearer: the hem swings wide at f60, the back foot is plainly off the floor, 3% growth | **B** by a little |
| The head tip | Two drawings, clean, face holds its detail | Two states, clean, face softer; head grows a touch more | **A** by a little |
| Sharpness | Crisp: flowers are flowers, the border has clear motifs, face lines hold (edge measure on the face 2716) | Softer: border motifs are blobs, the face is a little muddy (1516). At the wide shot's size it holds, but next to A it is the weaker figure | **A**, clearly |

**Which reads better:** B, for the door, the entrance and the step, which are what this cut is about. A has the
better drawing of her.

**Good enough to show Sourabh as is: neither.**
- A: no. Feet under a moving door for 7 frames show at speed.
- B: not yet, but close. B1 is a hand error and he checks hands at full size; B2 is a visible box. Both are code
  fixes on existing cells, no new image. After those two, B is showable, with the softer figure named up front.
- If one more image is allowed: B's staging with a sharper figure (the notes' own "figure sheet at 2x" variant) would
  beat both.

## Files opened

- `prod/cuts/BRIEF-check-wave.md`, `prod/cards/S1-29.md`, `prod/cuts/S1-29/NOTES.md` (all, Round 1),
  `prod/cuts/S1-29-B/NOTES.md`, `prod/cuts/check-S1-29.md`, `board/STAGE-SHEET.md` (lines 10 to 18),
  `board/LEDGER-S1.md` (row S1-29), the `continuity-check` skill
- `render/cuts/S1-29.mp4`: all 84 frames extracted; frame-to-frame change measured on all 84; full size f0; door area
  at 1:1 for f14, 15, 17, 19, 22, 25, 28, 31, 55, 56, 60, 64, 67, 73, 74, 80, 83; 3x leaf edge f15, 17, 18, 19; 3x
  feet f19, 55, 56, 60, 67; 3x head f73, 74, 80; 3x face and torso f45
- `render/cuts/S1-29-B.mp4`: all 84 frames extracted; frame-to-frame change measured on all 84; full size f45; door
  area at 1:1 for f14, 15, 17, 20, 22, 24, 27, 30, 55, 56, 60, 64, 68, 73, 74, 80, 83; 3x and 4x leaf edge and hand
  f17, 19, 20, 22, 24; 3x feet f20, 55, 56, 60, 64, 68; 3x head f73, 74, 80; 3x face and torso f45
- Plate track on all 84 frames of both; A against B outside the door at f0, 14, 45, 83 (same plate, slightly
  different push)
- Not opened: the raw sheets and the builders' `chk/*.jpg`. The check was made on the renders. Scratch frames are in
  `/private/tmp/chk-s29ab/`.
