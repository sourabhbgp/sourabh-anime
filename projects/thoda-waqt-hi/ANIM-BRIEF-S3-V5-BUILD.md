# Brief: Scene 3 v5 integration + full build (worker "v5build", Opus). Never call the advisor. Do not commit.

Load `reel-qa`, `reel-expression`. Read `HANDOFF-2026-11-17.md`, `anim/S3/REPORT-v4.md`, `anim/S3/REPORT-v5-motion.md`,
`anim/S3/walk/REPORT.md`, `anim/S3/faces/README.md`, `anim/S3/INBETWEEN-PLAN-v6.md`. Clock = v4 (`timing-shots-v4.json`
+ `audio/S3/timing.json`); ignore v1 times in `S3-TIMING.md`.
Builder: `anim/S3/build_slideshow_v5.py` (+ `layers_s3.py` with V5 on, the faces patch). Put into it:
1. **The WALK (Sourabh approved it):** S3-06 uses the AniSora walk `walkA3` exactly as in `anim/S3/walk/` (composite hook,
   clean plate, matte), with the v5 motion layers (scooter, leaves, birds, sweep) on top in the right order (the
   passing scooter in the near lane is in FRONT of him; leaves fall in front; the sweep keeps him out).
2. **The NEW S3-07a/b/c** (`board/frames/`, redrawn today: friend A beside him handing the chai, bracelet; they wait
   for his OK in Studio, build with them):
   - Re-aim the S3-07 layers: leaf-shadow people masks, the tarp sun flicker (`TARP_07`, new polygon on the tarp
     only), steam on the glass and the kettle, add 07 back to the 28.75 sweep with people kept out. No parallax.
   - Faces: Friend A now faces camera and SAYS his line 23.15 to 26.33 ("Tu aaya kar, baat karne ka mann nahi hai toh
     mat kar"): lip flap for A on 07a/07b (closed mouth in every silent frame; `scripts/lipflap.py` on the A voice
     stem; mouths made from A's own drawing like `faces/lipsync/`; strip-check every talking frame, memory
     mouths-frame-by-frame). Redo his blinks for the new frames: the a>b swap (26.20) and b>c (27.45, eyes drop +
     his hand) each inside a blink if the face changes. Old 07 fits/crops in `faces/` are void.
   - Check the 07 timing against the new staging: glass already in A's hand at the start; A's line on 07a; his eyes
     lift (07b) as A finishes; his hand takes it on the finger sound 27.6 (07c). Hold 1 to 2 s after it lands.
3. **Lips S3-01b** are already fixed in `faces/` (v5 mouths): keep.
4. Full render `anim/S3/S3-slideshow-v5.mp4` + `-30fps`, the S3 audio unchanged (`audio/S3/S3-FINAL-music.wav`), then
   the technical QA of reel-qa (black/freeze/flicker/dropouts, every join, mouths strip, hands, continuity of 07 vs
   06 and 08). Fix what fails. Report `anim/S3/REPORT-v5.md` and add v5 at the top of `anim/S3/watch.html`.
Mac 16 GB: one render at a time. Report in 4 lines, stop.
