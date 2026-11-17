# S5-04 laugh, eyes open: ready for Sourabh (worker s5eyes, 2026-11-17)

Page: http://127.0.0.1:8771/S5/eyes.html (before/after, phone size and full size). QA blocker B8 (`anim/JOIN/QA-S1-S5.md`).

## What was drawn (Codex, 10 in-place edits of the faces2 crops, quota 45% > 47%)
- **Eyes first** (`faces3/raw/*-eo-v1|v2`), mouth untouched: 2 variants each, picked v1 for all three (the same
  "warm laughing look": iris open, lower lid pushed up by the cheek, small laugh crease, brows lifted). Him: amber
  irises, ref his open eyes in S5-02. A: brown, ref S5-02. B: brown, his own plate eye (it was open but neutral, so
  only dropping the squeeze would leave a flat eye on a big laugh).
- **Mouths rebuilt on the new eyes** (`faces3/raw/<face>-half|smile`): edits of `faces3/base/<face>-eo-1024.png`
  (plate + picked eyes). The paste takes the eyes ALWAYS from the picked base and the mouth from each state, so the
  eyes are identical in wide, half and smile.
- States `faces3/states/{him04,a04,b04}-{wide,half,smile}.png` (RGBA, crop size, placed at `faces2/boxes.json` xy,
  like faces2). Note: "wide" is now a paste for all three (the plate's eyes are closed or neutral).
  Fits scale 1.000, shift 0 to 0.5 px (`faces3/fits.json`). Scripts: `faces3/make_jobs_eyes.py`, `fit3.py`,
  `composite3.py` (eye polygons + faces2's lower-face polygons, one fixed feathered mask per face), `sheets.py`.
- Checked at 3x: one jaw contour, one lip contour, no seam at either mask; at phone size all three read as open-eyed
  laughs.

## Watch
- B's closed smile (side view, narrowed eye, one corner) is the nearest to a smirk; it shows ~0.5 s in the pause.
- A's gaze goes up and right (to B, head tilted back), not at the camera.

## Step 2 plan (after his yes; `build_s5_v2.py` copied to `build_s5_v3.py`, faces from faces3 on S5-04 only)
- B04: drop all `-sq` states (same pulses as `half`/`wide`); pause smile at 10.70 (QA S20):
  `... (10.54 wide), (10.62 half), (10.70 smile), (11.17 half), (11.21 wide), ...`
- HIM04: drop `(11.21 half), (11.66 smile)`; the smile from 10.40 holds to the end (QA S21; film 127.69 on).
- Render S5-v3.mp4 + -30fps, null-test audio and S5-01/S5-02 frames against v2, then S4S5-join-v3.mp4.

## Step 2 done (Sourabh approved the eyes)
`S5-v3.mp4` (304 f) + `S5-v3-30fps.mp4` (381 f) by `build_s5_v3.py`; `S4S5-join-v3.mp4` (416 f) by `join_v3.sh`.
Null test (`null_v3.py`) vs v2: audio PCM bit-identical in all three; every frame before S5-04 unchanged (worst mean
diff 0.55 / 0.51 / 1.03 grey levels, at most 4 pixels over 24 = encoder noise); only S5-04 frames change. Frame
sheet `work/qa-S5-v3/laugh-sheet.jpg`: eyes open in every frame, his smile held from 10.40, B never squeezes.
