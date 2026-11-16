# "How to Animate Like a Japanese Pro (In-betweening Tips)", Amazing Animation Analysis, 3:48 (transcript, 2026-11-16)

https://www.youtube.com/watch?v=gFTYNp0HWTg . Sourabh asked us to check it before calling Scene 1's keyframes done.

## The lesson: halves and thirds (spacing of in-betweens)
- Two keys A and B with nothing between = the drawing teleports. In-betweens carry the timing.
- The common way: put a drawing in the MIDDLE (half), then halves again. Problem: halves never give a real slow-down at
  the end, the last spacings stay equal.
- Thirds: one in-between at TWO THIRDS of the way toward B already gives an ease into B (slow-in) with a single
  drawing; at ONE THIRD gives an ease out of A. One third + two thirds = constant speed.
- Mix them: middle first, then a third between A and the middle, then two thirds between the middle and B = speed up
  then slow down (ease out and ease in) with only three in-betweens.

## How it applies to us
- Our Scene 1 frames are the KEYS (genga) of the storyboard. In-betweens come in the animation step, after the full
  audio (Sourabh's order), and only where he names (inbetween-method, fluid-inbetweens, GIF approach).
- When we brief in-betweens, give the SPACING per move, not only "8 in-betweens": e.g. his knees giving way (S1-07a to
  S1-07i1): slow start, fast drop, hard stop = middle, then thirds toward A; his hand lifting toward her (S1-03ha to hb):
  ease out and ease in (thirds both ends); the hand falling (S1-05pa to pc): slow, heavy, ease into the fist.
- A timing chart per move (key, in-between positions as 1/3, 1/2, 2/3) goes in konte.json `motion` for each cut.
