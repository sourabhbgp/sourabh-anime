# Splice r14k: scene 6 hook echo restored (r14i frames 1664-1748, 85 frames): PASS

- base `video/r14/darwaza-r14j.mp4` (4158 frames), donor `video/r14/darwaza-r14i.mp4`, new
  `video/r14/darwaza-r14k.mp4` (4243 frames, 141.433 s)
- r14k [0, 1635) = r14j [0, 1635); [1635, 1720) = r14i [1664, 1749); [1720, end) = r14j [1635, end)
- picture: video packets not bit-identical to their source frame: **0**; decoded frames that
  differ: **0** (all 4158 r14j frames, and r14i 1664-1724).
  Re-encoded: 24 frames (r14i 1725-1748, the echo's tail GOP, no frame altered),
  mean / max per-frame mean abs difference to r14i: [1.51, 1.54].
- sound `sound/r14/reel-r14k.wav` (`sound/r14/mix_r14k.py`, `reel-r14k.json`), 24-bit PCM: before 53.423 s vs r14j max abs
  diff **0**; from 59.333 s vs r14j shifted
  85 frames **0**; 55.423-59.333 s (the echo
  from 1 s past its first ring, the boys' thud, scene 6 to r14j's copied span) vs r14i shifted 29 frames
  **0**. New mix: only 53.423-55.423 s (the join 12 ms before the ring onset, at
  54.4227 s), r14j's chain on the new stems: edges vs copied [-240.0, -149.2] dB; the chain
  on r14i's stems reproduces r14i to -143.3 dB there.
- r14j's substitute thud (0.1 s into the boys' shot) is gone: the fall is heard once, r14i's.
- AAC (256k) decoded: r14k vs r14j before 52.4 s: identical; after (shifted): -41.4 dB;
  echo vs r14i (shifted 29 f): -37.6 dB (codec noise: AAC frames land differently).
- loudness: mp4 -13.8 LUFS, true peak -1.8 dBTP, LRA 9.2 LU (r14j mp4 -13.9 / -1.8)
- strip: `reviews/r14/r14k-cuts.png` (the two joins, 6 frames before to 12 after; label new<source frame, j = r14j, i = r14i)

