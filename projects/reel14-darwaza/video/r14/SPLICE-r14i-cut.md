# Cut r14i: the opening trimmed by 479 frames: PASS

- master `video/r14/darwaza-r14h.mp4` (5059 frames), new `video/r14/darwaza-r14i.mp4` (4580 frames, 152.667 s)
- kept r14h frames: [0, 500), [528, 553), [881, 1235), [1276, 1306), [1327, 1496), [1557, end)
- picture, stream-copied ranges (r14h [0, 396), [881, 1235), [1581, end)): 4228 frames, of them
  3478 from scene 5 to the end. Video packets not bit-identical: **0**;
  decoded frames that differ: **0**. Everything after the opening is r14h shifted by 479 frames.
- re-encoded frames: 352 (shoes, jet, airport, chair GOPs). Codec only, mean / max of per-frame mean abs
  difference to the r14h frame: [1.57, 2.13]. Push-match ramp frames (zoomed on purpose):
  [13.92, 26.55].
- push match: shoes extra zoom 1.27 % over f464-499 about
  [506, 1114] px, residual at the cut: scale 0.99937, shift [2.86, -0.69] px
  (measured across a drawing change); chair extra zoom 2.43 % over f1405-1495
  about [486, 614] px, residual scale 1.00007, shift [-0.04, -0.01] px.
- sound `sound/r14/reel-r14i.wav` (`sound/r14/mix_r14i.py`, `reel-r14i.json`): PCM proof (24-bit ints) before 13.0 s
  max abs diff **0**, after 38.533 s vs r14h shifted by 479 frames
  **0**; voice after the opening identical shifted: True.
  Chain reproduces r14h: -136.3 dB; seams {'at_P0': -159.9, 'at_P1': -156.2} dB.
- AAC (256k): decoded r14i vs decoded r14h, before 12 s: identical; after 39.5 s (shifted):
  -40.2 dB (codec noise; frames re-aligned by the cut).
- loudness: mp4 -14.0 LUFS, true peak -1.8 dBTP, LRA 9.9 LU (r14h mp4 -14.2 / -1.8)
- strip: `reviews/r14/r14i-cuts.png` (one row per new cut, 6 frames before to 12 after; label new<r14h frame)

