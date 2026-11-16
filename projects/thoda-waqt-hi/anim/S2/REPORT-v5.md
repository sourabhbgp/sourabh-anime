# Scene 2 slideshow v5: a gentle match cut on his hair (2026-11-17)

v4 made gentle. Builder `build_slideshow_v5.py`, numbers in `timing-shots-v5.json`. Only shot 1 changes; shots 2 to 7
and the audio (R2-fade3: Scene 1's music fades over 3 s from the cut) are v4's.

- **The cut.** Scene 1 v9 ends at 1.24. The cut lands on S2-10 (Real-ESRGAN x2 plate) at the same framing: box
  (9.54, 5.36, 71.06), zoom 1.407.
  - It was registered on v9's frame 832 by edge correlation over the hair (`work/r5/ov1.jpg`). The hair outline,
    crown and ear match.
  - S2-10's collar and sleeves sit a few percent lower (its neck is drawn longer). It shows in the 50% blend
    (`work/match-overlay.png`, `work/r5/cut-pair.jpg`). Only an art edit of S2-10 would remove it.
- **Motion.**
  - Scene 1's 9.9% a second push turns round in 0.5 s (peak zoom 1.43) into a zoom out of about 8.6% a second.
  - Over the last second it eases to 4% a second, reaching 1.10 at the soft cut into S2-11a (3.55).
  - The drift is one straight move. The zoom speed never exceeds 9.9% a second, and there is no still frame.
- **The join.** `S1S2-join.mp4` takes v9's frames 689 to 832, then v5's first 8 s, with audio S1-FINAL-space then
  R2-fade3. The 6 frames each side are in `work/r5/match-strip.jpg`.
- **Checks.** No frozen stretch over 1 s and no black in any file. The audio was checked against the wav (0.9996).
