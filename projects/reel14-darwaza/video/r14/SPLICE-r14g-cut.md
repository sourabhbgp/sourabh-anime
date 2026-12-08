# Cut r14g: shot s10-6 removed: PASS

- master `video/r14/darwaza-r14f.mp4` (4981 frames), new `video/r14/darwaza-r14g.mp4` (4924 frames, 164.133 s)
- shot cut: s10-6 (S10-06a-n, in-betweens S10-06-i1..i3, S10-06b-n, S10-06c-n: Mummy from behind in the open door,
  arms out to the empty lane), master frames [3720, 3777) = 57 frames, 124.00-125.90 s (2:04.00-2:05.90).
  Join: s10-4 (f3719, her rising from the chair toward the door) hard cut to s10-7 (r14f f3777, Beta in the doorway).
- picture: both edges are closed-GOP IDRs in the master, so NO re-encode: packets [0, 3720) and [3777, 4981) stream-copied.
  Video packets not bit-identical to master (+ cut): **0**; decoded frames compared
  4924, differing: **0** (new f < 3720 = master f; new f >= 3720 = master f + 57).
- sound `sound/r14/reel-r14g.wav`: 91200 samples removed (= 57 frames). Audio join centre at master 124.053 s
  (53.0 ms after the picture cut: keeps the bolt 123.78 and the first of the door swing, in the
  open-air bed on both sides, between chime strikes), one 60 ms equal-power crossfade at new
  124.023-124.083 s. PCM proof (24-bit ints): before the crossfade max abs diff
  **0**, after it vs master shifted by 91200 samples **0**.
  Dialogue: voice stem peak in the removed span + crossfade -46.9 dBFS (the reverb tail of
  "Aa gaya! Mera Beta aa gaya!", which ends 123.9; no word in the span).
- AAC (256k, as build_r13.py): decoded new vs decoded master outside the join (dB rel.), before: identical, after
  (shifted): -44.6 (codec noise; the master's own AAC vs its WAV: -37.3 dB).
- loudness: mp4 -14.0 LUFS, true peak -1.8 dBTP, LRA 8.8 LU (wav -14.0 LUFS / -1.9 dBTP;
  r14f mp4 -14.1 LUFS / -1.8 dBTP)
- strip: `reviews/r14/r14g-cut-strip.png` (top r14f around and through the cut, the cut frames in red; bottom r14g across the join)

