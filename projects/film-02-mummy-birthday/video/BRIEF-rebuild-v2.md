# Brief: rebuild your block for rough-v2 (Film 02). Quality first, no time box.

- Timing: `audio/timeline.json` (v5, 77 cuts; S2-03 and S5-15 are gone; S2-06 to S2-10 and S3-02b, S3-02c are new).
  Every cut renders to exactly its `frames` count.
- Frames: the newest FINAL files in your block's `frames/<block>/FRAMES.md` (plus the facts in `LEDGER.md`).
  A separate checker is checking frames now (`frames/CHECK-1.md` when done): if it fails a frame you used, note it.
- Motion: import `video/lib/motion.py` (see `video/lib/MOTION-NOTES.md`): eased camera with residual drift, the screen
  glow behaviours, the light pools; follow `video/MOTION-DESIGN.md` section 4 only where it needs NO matte and NO new
  drawing (code-only cuts). Drawn animation from `video/ANIMATION-PASS.md` only where the drawings already exist
  (door states, cover states, hand states, mouths); do not draw new in-betweens in this loop.
- Lip flap on every talking face that has a mouth sheet; blinks on held faces where a closed-eye state exists.
- Phone screens always inside the phone. Never dissolve two face drawings. No shake.
- Output each cut to `video/cuts/<CUT>/out.mp4`; update `video/NOTES-<block>.md` with one line per cut (built from,
  method, OK or the open issue). Reply DONE.
