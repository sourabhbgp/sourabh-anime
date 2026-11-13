# Check F4-r1 (re-check after fix round 1): S1-30, S1-33, end of S1-29

Checker, read-only, 2026-11-13. Renders: `render/cuts/S1-30.mp4` (67 f), `render/cuts/S1-33.mp4` (132 f),
`render/cuts/S1-29.mp4` (84 f), all 1920x1080, 24 fps, lengths as planned. Frames are cut-local.

**Result: S1-30 = 1 fail. S1-33 = 1 fail (the same root, carried on f0 to f9). S1-29 f70 to f83 = 0 fails.**
All six rows of `check-F4.md` are fixed. The one fail left is the old warning W1, now judged: the "seen" face reads
as alarm, not quiet hurt. It needs 0 images.

## FOCUS (judged first, as a viewer at full screen)

| Beat | Reads? | What I see |
|---|---|---|
| S1-29 f74 to f83, head tip | yes | Head tips toward picture left, eyes stay open and level to picture left (iris at the picture-left end of each eye, white behind it). No lids dropped, no look down |
| S1-30 rest f0 to f18 | yes | Worried, eyes level on the lane. Same eye line as S1-29 f83 |
| S1-30 blink f19 to f22, eyes drop f23 | yes | Lids only, then eyes down and left out of the blink. This is now the ONLY look down |
| S1-30 seen in-between f39 to f43 | yes, and this is the right face | Lids lift, upper lid still touches the iris, lips part a hair. Reads as "she notices" |
| S1-30 SEEN f44 to f66 | **NO: alarm** | Both eyes go round with white above the iris, mouth opens with a dark gap (about 10 px), corners down, under worried brows. Reads as fright. Fail 1 |
| S1-33 f0 to f9 | **NO: alarm held** | The same wide eyes for 10 more frames (the f4 in-between closes only the mouth). Same root as fail 1 |
| S1-33 f10 to f40, cheeks | yes | Upper lids come down a third, lower lids push up, crow's feet deepen, mouth shut and flat. The face softens, eyes still down on the plate. No smile yet |
| S1-33 smile f41, f47 | yes, no pop | Only the mouth and the cheek creases move. Upper face is the same drawing f10 to f88 |
| S1-33 smile f47 to f131 | yes | Closed smile, inner brows still up, eyes down and left on the plate. Not a sweet grandmother |
| S1-33 smile blink f89 to f96 | yes, smooth | Lids only |
| Tears, wet shine, teeth | none | Only the normal eye highlight, same in every state |

## Failed items

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| 1 | S1-30 f44 to f66, S1-33 f0 to f9 | FOCUS (old W1) | Card: "lids lift, brows rise a little, lips part a hair". Render: white above both irises, open mouth with a dark gap, corners down. With the base's worried brows it is a frightened face. At full screen she looks scared of what is on the floor. Amma is never horror | 0 images: make the in-between (S1-30 f39) the final "seen" state for eyes AND mouth, and drop the f44 state. Hold it f39 to f66 and on S1-33 f0 to f9 (S1-33 f4 then changes only the mouth to closed, f10 the lids as now). The step at f39 is big enough to read (face change 6.3, the same as the blink) |

Counted once per cut: S1-30 = 1, S1-33 = 1.

## Verdict on W1

Yes. The "seen" face reads as alarm instead of quiet hurt. It is the strongest face of the two cuts (largest step,
8.5, against 3 to 7.4 for every other swap) and it is the wrong feeling. The in-between already in the render at
f39 is the face the card asks for.

## Every row of the old check

| Old row | Now | What I see |
|---|---|---|
| 1 join S1-29 to S1-30 (look down twice) | FIXED | S1-29 f74 to f83: eyes level. S1-30 f0: eyes level. One look down, at S1-30 f23. See note N1 for the head angle |
| 2 soft grey brows | FIXED | Brows are the base's thick black line in every frame of both cuts, all 15 states (1:1 at every swap) |
| 3 pop at S1-33 f41 | FIXED | f40 to f41 to f47: upper face identical, only mouth and cheek lines change. Face step f41 3.7, f47 3.0 (rest of the cut 3.7 to 7.4) |
| 4 cheek lift not seen | FIXED | f10: lids and lower lids move, cheek creases appear. Visible at full screen |
| 5 eyes leave the plate in the smile | FIXED | Irises sit on the lower lid, down and left, f10 to f131. Iris size and brown match the "seen" irises (4.8x: about 47 px wide in both) |
| 6 moles pop on at f41 | FIXED | Picture-left cheek by the hair is clean f0 to f131 at 3x. No smudge where they were painted out. The mole by the ear (picture right) is on the base and is there in every frame |
| W1 | FAIL 1 above | Not changed by the builder (creator's call). Judged here as asked |

## Notes (not counted, creator's call)

- **N1, join S1-29 f83 to S1-30 f0:** in the wide shot her head is tipped about 10 degrees, in the close-up the
  head sits upright with the chin a little up (low camera, base not redrawn). Eyes, side, clothes, hair and light
  join. Across this change of size and angle the head angle is not read as a jump. Card item 6 (base tipped as
  S1-29 f80) is still not met to the letter.
- **N2, S1-33 f10:** now the largest step of this cut (7.4). Lids and lower face change in one frame, and the f4
  in-between does not move the lids. It reads as her eyes letting go, on the same drawing (brows, irises, head
  unchanged), so it passes. With fail 1 fixed the eyes start from the quieter f39 state and this step gets smaller.
- **N3, smile eyes:** the picture-right eye keeps a strip of white above the iris through the smile (f10 to f131).
  The round 0 smile eyes were softer (heavier lids). It reads as a fond look down, not as fright, because the mouth
  smiles. If a softer eye is wanted: one in-place edit of the smile cell, "upper lid of the picture-right eye
  touches the iris".
- **N4, S1-33 f41 to f46:** the in-between cell is a little softer than its neighbours under the eye at 3x. Not
  seen at 1:1.
- The prompt says S1-29 changed f70 to f83. Measured: only f74 to f83 differ from `S1-29-r6b.mp4`, 127 to 144 px,
  inside x 1567 to 1623, y 308 to 326 (her eyes). f0 to f73 are the same picture.

## The 10 questions on the changed cuts (frame by frame at every change)

- Q1: PASS. Same woman, brows, irises, bindi, lines, mole, hair, thread, blouse and pallu in every state.
- Q2: PASS. Right third, facing picture left. Joins: see old row 1 and N1. S1-30 f66 to S1-33 f0: same state, same
  window, no slide (difference 1.9 against 1.5 for a normal frame of push).
- Q3, Q4, Q8: nothing to judge (no props, leaf out of sight, no feet). S1-29 f74 to f83: plates, lota, door
  unchanged from the approved render.
- Q5: PASS. No tears, teeth, hand, bulb, towel, shelf, flutter. Eyes never up to the lane in S1-33.
- Q6: PASS. Framing and push as before.
- Q7: PASS.
- Q9: PASS. One drawing per frame at all 14 swaps of S1-30 and S1-33 and at S1-29 f74, f80 (eyes at 14x: no
  double line, no patch edge).
- Q10: PASS. Changed pixels at every swap sit inside the face (heat map of 10 swaps). No seam at the EYES and
  LOWER mask edges at 2x and 3x. Hair, saree, wall and room move with the camera only.
- Timing: swaps on the planned frames (S1-30: 19, 20, 22, 23, 39, 44. S1-33: 4, 10, 41, 47, 89, 91, 95, 97).
  Breath in f97 to f120 is there. No frozen or repeated frames.

## Counts per question

| Q | S1-29 f70 to f83 | S1-30 | S1-33 |
|---|---|---|---|
| FOCUS | 0 | 1 (item 1) | 1 (item 1, same root) |
| Q1 to Q10 | 0 | 0 | 0 |
| **Total** | **0** | **1** | **1** |

## Files opened

- `prod/cuts/BRIEF-check-wave.md`, `prod/cuts/check-F4.md`, `prod/cuts/S1-30/NOTES.md`, `prod/cuts/S1-33/NOTES.md`,
  `prod/cuts/S1-29-B/NOTES.md`, `prod/cards/S1-30.md`, `prod/cards/S1-33.md`
- `render/cuts/S1-30.mp4`: all 67 frames extracted, change measured on all. Full size f0, f50. Face at 1:1 f18, 19,
  20, 22, 23, 38, 39, 43, 44, 66. Eye at 4.8x f50
- `render/cuts/S1-33.mp4`: all 132 frames extracted, change measured on all. Full size f20, f131. Face at 1:1 f0, 3,
  4, 9, 10, 40, 41, 46, 47, 88, 89, 91, 95, 96, 97, 131. Eyes at 2x f9, 10, 40, 47, 131. Eye at 4.8x f9, 10, 131.
  Cheek at 3x f20, 40, 41, 47, 131
- `render/cuts/S1-29.mp4`: all 84 frames extracted and compared with `render/cuts/S1-29-r6b.mp4` frame by frame.
  Full size f83. Head at 3.5x f69, 73, 74, 76, 79, 80, 83. Eyes at 14x f73, 74, 80, 83
- `/tmp/s1lib/f4/S1-33-r0.mp4` f131 (old smile, for the moles and the eyes)
- Heat map of the changed pixels at 10 swaps
- Not opened: the raw sheets, the round 1 images, the build scripts, `cutcheck.txt`, `AMMA-colour-sheet.png` and the
  pilot (the base head is unchanged since the first check). The check was made on the renders. No video was played:
  motion is judged from stepped frames
