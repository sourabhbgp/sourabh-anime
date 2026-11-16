# Anim brief: Scene 3 STEP 1 (slideshow: cut, camera moves, joins, timing on the approved audio)

Worker (builder). Never call the advisor. Do not commit. Load `reel-direction` ("Joins"), `reel-qa`. Work in `anim/S3/`.
Same method and quality bar as Scene 2's slideshow: read `anim/S2/S2-TIMING.md`, `anim/S2/REPORT-v1.md` to `REPORT-v8.md`,
reuse `anim/S2/build_slideshow_v8.py` (or newest) instead of starting from nothing.

## Inputs
- Audio APPROVED (Sourabh may adjust after seeing it): `audio/S3/S3-FINAL.wav` (no music), `audio/S3/timing.json`
  (line times, beats, the shot times used).
- Frames, all approved: `board/frames/S3-*.png` in the order of `board/konte-S3-full.json` (S3-01, S3-01b, S3-02a/b,
  S3-03, S3-04, S3-05, S3-06, S3-07a/b/c, S3-08a/b, S3-09, S3-10, S3-11, S3-12); notes and moves per cut there;
  `board/S3-PLAN.md`, `board/S3-CAMERAS.md`, `board/S3-PICKS.md`.
- In: a DISSOLVE (time passes) from Scene 2's last frame (`anim/S2/S2-slideshow-v8.mp4` end, S2-16c) into S3-01.

## Rules (Sourabh)
Step 1 ONLY: no lip sync, no in-betweens, no motion design. Every shot moves (slow pushes/pulls 2 to 3.5%/s, one
direction through joins where possible), no still frames, no shot under 1.5 s, dissolves only where time passes (between
the six beats), soft cuts for same-moment angle changes, same-face changes inside a blink (lids closed then the hard
change; if blink lids are not drawn yet, use a hard cut on the eyes and list where blink frames are needed), hold 1 to 2 s
after an emotional action lands (memory emotion-held-frames), no frame looks static.

## Output
`anim/S3/S3-slideshow-v1.mp4` (+ 30 fps), `anim/S3/S3-TIMING.md`, `anim/S3/REPORT-v1.md`, `anim/S3/watch.html` (v1 on top,
then a join `S2S3-join.mp4` = last 6 s of Scene 2 v8 into the first 8 s of Scene 3); add a link on `anim/index.html`.
Check every join frame by frame; no freeze over 1 s, no black. Report in 3 lines, stop.
