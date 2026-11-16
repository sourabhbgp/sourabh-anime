# Scene 1 motion v7 (2026-11-17)

v7 is v6 with ONE change (Sourabh, Scene 2 Round 3: the match cut lands on the drop). `build_motion_v7.py` is a
copy of `build_motion_v6.py`; only TEAR1 and the version names differ.

- **Tear 1 starts 0.12 s later:** TEAR1 moves from 32.78 to 32.90, with the same path, phases and speeds.
  - It leaves his chin at 34.57; the first frame clear of the chin is 34.58.
  - It falls through the cut: the drop is clearly below the chin at 34.625 and 34.667, the last Scene 1 frame.
- **Check, every frame 32.50 to 34.67** (`work/v7/tear-v7-strip.png`, `work/v7/tear-fall-zoom.png`):
  - the slide along the old line, the jaw, the swell at the chin (34.38 to 34.54) and the fall are as slow as in v6;
  - the mouth's catch (33.54 to 33.71) is unchanged.
- **Nothing else changed.** A frame-by-frame difference against v6 shows local changes only at the tear (x 368 to
  412, y 834 to 943), 33.33 to 34.67. Everywhere else the largest pixel difference is 12 (encode noise) at 24 fps
  and 6 at 30 fps.
- **Files:**
  - `S1-motion-v7.mp4`: 952 frames.
  - `S1-motion-v7-30fps.mp4`: 1190 frames.
  - No frozen stretch over 1 s and no black.
  - It is at the top of `watch.html`.
