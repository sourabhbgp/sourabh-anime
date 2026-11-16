# Scene 2 v9: all step-2 patches (2026-11-17)

v9 is v8b plus the approved step-2 work. Builder `build_slideshow_v9.py`, numbers in `timing-shots-v9.json`. Audio is
`S2-FINAL-reprise.wav`, as in v8 and v8b.

1. **Mom's lip flap** (`step2/lipsync`). This covers 24 fps frames 132 to 187 on S2-11b. Mouths 1 to 3 are pasted on
   the window-graded S2-11b (`plates/win/S2-11b-m1..3.png`); state 0 is the plate's own closed mouth. At 30 fps the
   24 fps frame covering the time is used.
2. **Drawn in-betweens as HARD swaps on twos** (`step2/README.md` table). v8's dissolves at these moves are gone.

   | Move | Frames |
   |---|---|
   | Head lift | h17 7.625, h50 7.708, h83 7.792, then 11c from 7.875. It runs into the cut on action, so it is exempt from the 0.5 s rule |
   | Her hand rises | r40 19.25, r50 19.333, then 14b from 19.417 |
   | Hand settles, his fingers let go | 20.083, 20.167, then 14c from 20.25 |
   | The lean | l40 24.292, l50 24.375, 16b from 24.458; l50 24.792, l85 24.875, then 16c from 24.958 |

3. **His crying shoulders** (`sobs/`, approved).
   - From 24.75, each frame shows the scheduled model drawing (`sobs/work/final-schedule.json`) inside the sobs body
     mask, laid on the window-corrected S2-16c, so the window stays the constant view.
   - The model is not re-run: the builder loads the same two clips with `sobs/lib.py`.
4. **The one-outside-view layer.** It covers the new pictures too (`work/window/build_window_step2.py`):
   - the head-lift in-betweens are graded like S2-11;
   - the lean in-betweens get S2-14a's view through their bars;
   - the hand in-betweens are on 14a/b, whose view is the reference.

   No board frame changed after the window plates were built.

## Checks

- **Against v8b,** frames differ only at the lip flap (139 to 176), the head lift (183 to 188), the hand (462 to 465),
  the touch (482 to 485), the lean (583 to 598) and the sobs (603 on). Frames 0 to 88 are identical (max difference 0),
  so the match cut is unchanged.
- **Frame by frame** (`work/check9/`): `lips.jpg`, `head.jpg`, `hand.jpg`, `touch.jpg`, `lean.jpg`, `sobs.jpg`, and
  `lean30.jpg` at 30 fps.
  - There are no ghosts: every swap is hard.
  - Her hands have five fingers with bangles in each drawing, and his fingers let go cleanly.
  - The window view is the same in every lean drawing.
- **Files.** No frozen stretch over 1 s and no black in the 24 and 30 fps files or the rebuilt `S1S2-join.mp4`.
- **Count.** 26 changes. The in-betweens on twos now count as changes; mid-blend is 7.1%.

## Small points, as the step-2 and sobs reports say

- The l85 drawing's saree drape differs a little from 16c (2 frames).
- Her right arm goes round his back in one step (16a to l40).
- The sob tremble is small (2 to 3 px).
