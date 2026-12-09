# Cut r14j: scenes 5 to 10 trimmed by 422 frames: PASS

- master `video/r14/darwaza-r14i.mp4` (4580 frames), new `video/r14/darwaza-r14j.mp4` (4158 frames, 138.600 s)
- kept r14i frames: [0, 1575), [1592, 1652), [1749, 1947), [2060, 2153), [2255, 2538), [2553, 3146), [3197, 3272), [3287, 4093), [4105, end)
- picture, stream-copied ranges (r14i [0, 1575), [1826, 1947), [2099, 2153), [2333, 2538), [2599, 3116), [3197, 3227), [3287, 4057), [4105, end)): 3747 frames.
  Video packets not bit-identical: **0**; decoded frames that differ: **0**.
- re-encoded frames: 411 (the 7 GOPs a cut runs through; no frame altered). Codec only, mean / max of
  per-frame mean abs difference to the r14i frame: [1.62, 2.2].
- sound `sound/r14/reel-r14j.wav` (`sound/r14/mix_r14j.py`, `reel-r14j.json`): PCM proof (24-bit ints) before 51.0 s
  max abs diff **0**, after 125.953 s vs r14i shifted by 422 frames **0**;
  in between, r14i's own samples (shifted) everywhere except 24.65 s of join windows (51.00-56.50, 60.00-67.96, 72.53-75.68, 92.28-94.40, 94.45-96.90, 121.69-125.16):
  copied spans max abs diff 0; window edges new vs copied
  -148.4 dB at worst. The mix chain on the old stems reproduces r14i to -49.4 dB over the span
  (one 0.3 s spot at r14i 77.0 s, an r14h blend edge, is the only place it does not; it sits inside a window).
- the r14i stems were 1.9 s late after r14i 112.59 s (r14g's cut never reached them): fixed in mix_r14j.py first.
- AAC (256k): decoded r14j vs decoded r14i, before 50 s: identical; after 127.0 s (shifted):
  -45.1 dB (codec noise; frames re-aligned by the cut).
- loudness: mp4 -13.9 LUFS, true peak -1.8 dBTP, LRA 9.3 LU (r14i mp4 -14.0 / -1.8)
- strip: `reviews/r14/r14j-cuts.png` (one row per new cut, 6 frames before to 12 after; label new<r14i frame)

