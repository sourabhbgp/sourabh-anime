# Scene 1 motion v5 = Scene 1 FINAL (2026-11-16)

v5 is v4 plus the approved cloth-model pilot. `build_motion_v5.py` imports v4 and hooks `B.animated_plate` with
`clothmodel/composite.py`'s `Model`.

- **Shot 2 (S1-01):** her skirt (`raw/r2b-S1-01.mp4`, drop4, 12 drawings a second) and her hair
  (`raw/r3b-S1-01-hair.mp4`, every2, 8 a second).
- **Shot 5 (S1-03ha):** her skirt (`raw/r2b-S1-03ha.mp4`, every2, 8 a second).
- **How it is layered:** the cloth goes on the plate inside the soft mask, under v4's rain rings, drips, rain and
  camera push. The layers are the same ones that made the approved compare videos.
- **Outputs:** `anim/S1/S1-motion-v5.mp4` (24 fps, 952 frames, 39.67 s, final audio `S1-FINAL-snehithane.wav`) and
  `S1-motion-v5-30fps.mp4` (1190 frames). v5 is at the top of `watch.html` as "Scene 1 FINAL (v5)".

## Checks (`check_v5.py` -> `work/v5/checks.txt`, `strip-S1-01.png`, `strip-S1-03ha.png`)

- **Shots 2 and 5 match the approved compare renders frame by frame.** v5 against `clothmodel/work/final-<plate>-right.mp4`:
  mean difference 1.30 (S1-01, 65 frames) and 1.32 (S1-03ha, 54 frames), max 1.85. That is the two encodes.
- **No seam or stutter.**
  - S1-01 changes on twos (even alternating steps) and S1-03ha on threes (an even 3-frame rhythm).
  - Both run unbroken until the dissolve out, and the cloth is still moving when each shot leaves, so it never freezes
    or jumps inside a shot.
  - The model clips run 2.08 s (S1-01) and 2.1 s (S1-03ha) from each shot's first visible frame. The shots are on screen
    2.1 s and 1.7 s, so no loop is needed.
- **Every other shot is identical to v4.**
  - Stills from the v4 and v5 code at 1.0, 5.0, 8.5 and 12.0 are pixel-identical (max difference 0).
  - In the encoded files the frames next to shots 2 and 5 differ from v4 by encode noise only (mean ≤ 1.2): x264 rate
    control reacts to the changed frames in the same render chunk.
- **Both files** have no frozen stretch over 1 s (freezedetect n=0.003, d=1) and no black.
