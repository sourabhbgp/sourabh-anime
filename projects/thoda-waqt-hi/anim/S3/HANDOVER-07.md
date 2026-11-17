# S3-07 handover: timing for the builder (seq07, 2026-11-17)

Drawings: `board/frames/S3-07h01.png` to `S3-07h10.png` and the new `S3-07c.png` (end pose). All are full 940x1672
plates on the 07b camera: faces, hair, background and everything outside the masks are 07b pixel for pixel (checked:
0 px changed outside, `work/h07/final/check.json`). Only his arms, hands, the glass, A's right arm and his eyes change.
Swap them as whole plates (hard swaps, no crossfades), under the same push as 07a/07b.

## Chart (24 fps frame = time x 24; at 30 fps use the same times)

| Frame | Time (s) | Drawing | Hold | What |
|---|---|---|---|---|
| f650 to f653 | 27.083 to 27.167 | 07b, then h01 | | blink: half f650, closed f651 and f652, half f653 (see eyes below); the plate swaps 07b > h01 at f651 inside the closed lids |
| f651 | 27.125 | h01 | 3 | eyes now down on the glass; hands still on his thighs |
| f654 | 27.250 | h02 | 2 | both hands lift off the thighs (slow out: small step) |
| f656 | 27.333 | h03 | 2 | rising |
| f658 | 27.417 | h04 | 2 | just below the glass |
| f660 | 27.500 | h05 | 2 | at the glass (slow in) |
| f662 | 27.583 | h06 | 4 | FIRST TOUCH: his hands close round the glass, A still at the rim. Finger/glass sound 27.6 (timing.json `fingers_close`) lands here |
| f666 | 27.750 | h07 | 3 | he holds, A's fingers still on the rim (the take) |
| f669 | 27.875 | h08 | 3 | A's fingers open and lift off |
| f672 | 28.000 | h09 | 2 | A's hand dropped to his own right knee (a relaxed hand drops fast; one drawing) |
| f674 | 28.083 | h10 | 3 | glass settles in his hands |
| f677 | 28.208 | S3-07c | to the cut | END: held; dissolve to S3-08 at 28.75 to 29.45 as before |

Total move 27.08 to 28.21 (about 1.1 s), then 07c holds 0.55 s before the dissolve: the held end frame is the beat.
If the window must end at 28.6, stretch only the holds of h06 to h10 (keep h02 to h05 on twos).

## Eyes
- The eyes drop ONCE, at the plate swap 07b > h01, inside a blink (never an open-eye pop). h01 to 07c all carry the
  same eyes: 07a's approved eyes-down band, pasted on 07b (07b is an edit of 07a, same head). So for the half lid
  AFTER the swap use the 07a lid patch (`faces/lids/S3-07a-him-half.png`, same eyes), BEFORE it the 07b one
  (`S3-07b-him-half.png`, `S3-07b-him-closed.png`). Box `faces/boxes.json` S3-07b|him (unchanged).
- The faces README line "S3-07b > 07c (27.45): no blink" is now wrong: the new 07c has the eyes down.

## How it was made (for repeats)
`anim/S3/work/h07/`: `sheet-raw.png` = ONE Codex 4x4 GIF-approach guide (16 frames) from the 07b crop; cells 4 to
14 and 16 redrawn as in-place Codex edits of the 07b crop (`edits/`), registered (`reg.py`), composited on ONE
underlay (07b outside a fixed region M, the end drawing inside it) with only the moving parts pasted per drawing
(`comp3.py`: skin, cuffs, glass path, A's upper arm), so the jacket's sun dapples do not flicker; `assemble.py` puts
them in 07b and adds the eyes; `tips.py` removes 07b's old fingertips at the crop edge. Dropped: the guide's cell 12
drawing (A's hand already on the knee, further out than the next one: a back-jump) and one retry of it (h09b: the
hand swung across A's own belly). So there is no midway drawing of A's hand; it drops in one change. 14 Codex images (quota 42%). The guide's cell 16 edit ("end") was not used: it put the glass higher than the run.
