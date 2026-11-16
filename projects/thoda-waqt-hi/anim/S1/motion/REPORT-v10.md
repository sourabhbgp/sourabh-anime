# Scene 1 motion v10 (2026-11-17)

v10 is v9 with the last shot 1.75 s longer (Sourabh). `build_motion_v10.py` is a copy of v9 with these changes only:

- **The cut moves to 36.42** (was 34.67). The start framing (1.00 at 32.50) and the end framing (1.24, box 4.68, 0,
  80.65) are the same, so the push is slower: about 5.5% a second (v9: 9.9%). After the cut (Scene 1 alone) it slows
  to a creep.
- **Tear 1 is 1.75 s later.** TEAR1 moves from 32.90 to 34.65. It leaves his chin at 36.32 and is falling on the cut
  (checked frame by frame: `anim/S2/work/r6/match-strip-chin.jpg`).
- **The catch stays** at 33.54 to 33.71, on its sound.
- **The hands hold** is unchanged.
- **Audio: `audio/S1/S1-FINAL-space-cut3642.wav`** (my `audio/S1/extend_cut_s1.py`; the audio agent's `space_s1.py`
  is untouched).
  - The space mix's rain thinned about 10 dB right after 34.67, the old ring-out. It now holds its level to the new
    cut, using the main rain stem at the space mix's level (gain 0.80), then thins after 36.42 exactly as before.
  - Music, voice and fx are the space stems. The file is sample-identical to S1-FINAL-space.wav before 34.2 s.
- **Files.** 952 and 1190 frames. No frozen stretch over 1 s and no black.
