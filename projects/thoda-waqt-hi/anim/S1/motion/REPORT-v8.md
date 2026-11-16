# Scene 1 motion v8 (2026-11-17)

v8 is v7 with ONLY the last shot changed (Sourabh's new match cut design). `build_motion_v8.py` imports v7 and
patches shot 15's camera and its rendering.

- **One steady zoom in to his hair.** The zoom goes from 1.00 at the shot's first frame (32.50) to 1.65 at the cut
  (34.67). The speed is constant in log zoom, about 23% a second.
  - It is aimed at the centre of his hair. The plate has no room above his head, so the box sits at the plate's top.
  - By the cut his hair is about 86% of the frame width. His catch (33.54 to 33.71) and the tear falling off his
    chin at the cut stay in frame.
- **The ring-out (Scene 1 alone) keeps zooming.** The rate slows to a 2% a second creep (time constant 1 s), reaching
  zoom 2.25 at 39.67. It is never static.
- **Sharp at full size.**
  - The shot renders from Real-ESRGAN (realesrgan-x4plus-anime, x4 then Lanczos to x2) copies of the plate, one per
    mouth state: `anim/S1/zoom8/x2_S1-08c4q-state1.png` (press) and `-state5.png` (catch).
  - Only the moving parts (tear, drips, rings) come from the 941 px composite; that difference is scaled and added.
  - Rain is screen-space, as before.
  - Compared at full size against plain Lanczos: `zoom8/cmp-lanczos-x2-x4.jpg`.
- **Audio** is `audio/S1/S1-FINAL-space.wav` (voices placed by direction; timing identical). It is muxed onto both
  files and set in the builder.
- **Checks.**
  - 952 and 1190 frames; no frozen stretch over 1 s and no black.
  - Against v7, every frame is identical until shot 15 comes in (first change 32.625, inside the join).
  - Stills of the zoom: `work/v8-sheet.jpg`; full size at 34.625: `work/v8_34.625.png`.
