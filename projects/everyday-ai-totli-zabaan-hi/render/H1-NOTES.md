# Scenes 7+8 picture H1

**Files**
- `render/s78-H1.mp4`: 1185 frames, 39.50 s, 1080x1920, 30 fps, crf 14, with the approved `audio-s7/scene78-mix.wav` (AAC 256k). The audio is unchanged.
- `render/film-H1.mp4`: 176.40 s, 5292 frames.
  - Picture: `s1-s6-G3` (complete, 4107 frames) stream-copied and joined to the S78 encode with the concat demuxer. Same x264 settings and timescale.
  - Sound: `mix-film-F2-final.wav`, `scene6-mix.wav` and `scene78-mix.wav` joined sample to sample, then one AAC 256k encode.
  - Checks: no decode errors. Frame 4107 of the film is bit-identical to S78 frame 0.
  - Join luma: S6 fades to 16.0, S78 starts at 16.0 and rises over 0.5 s, with no flash.
- Scripts:
  - `build/make_s78.py` renders the picture (strip mode: `--strip a-b`).
  - `build/s78_mouths.py` makes the mouth states.
  - `build/s78_contact.py` makes contact sheets.
- Plates: `build/up-s78/` (Real-ESRGAN animevideov3 x2, padded to 941x1672).

**Shots (frames)**

| Frame | Frames | What plays |
|---|---|---|
| 1 | 0 to 82 | Door, push. Rises from black over frames 0 to 15. |
| 2 | 68 to 199 | Her face. The tilt runs down the arm and cord (zoom 1.25). It dissolves (140 to 158) into the I7 socket plate, where the tilt carries on and eases out over 0.8 s on the plug. |
| Dip | 186 to 204 | Dark dip, down to 14 %. |
| 3 | 191 to 339 | Crouch, pushing to his face. 12-frame crossfade (291 to 303) to the plug, done before the click at 10.30 s. |
| 4 to 5 | 324 to 548 | One push across sits, asleep (crossfade 390 to 408) and morning (1.5 s dissolve, 442 to 487). The pair plates are aligned with a global ECC affine. |
| 6 | 532 to 668 | Her face, slow push. |
| 7 | 652 to 788 | Wake, crossfading to rise (678 to 693, on the rise sound). |
| 8 | 772 to 878 | Freeze, crossfading to back (810 to 826, on the sink-back sound). |
| 9 | 862 to 1019 | Tear face, very slow push, no flap. The line ends at 32.03 s, then a hold of about 2 s. The only tear is the plate's own. |
| 10 | 1004 to 1184 | Hands, with a 14-frame crossfade to hold (1025 to 1039, on the hands sound) under a slow pull. 18-frame crossfade to the wide (1074 to 1092). The pull goes from 1.45 to 1.0 and eases to a stop at frame 1141 (38.0 s). Fade to black from frame 1155 to 1184. |

**Lip flap (frame 7)**
- Cells 1 to 3 of `mouths-S8` (slight, ba, ai) are placed on S8-07b2 with a 4-point affine (nose, mouth corners, chin).
- The patch is limited to a feathered ellipse over the mouth and chin, and colour-matched on a skin ring.
- Closed is the plate's own mouth.
- The track is set by hand from the voice stem: inhale slight, b closed, ba, ai, closed through the breath, then the same again (frames 716 to 759).
- I checked the stills at 2.5x and saw no ghost or seam. `--noflap` renders without it.

**Weak spots**
- The sheet mouths are drawn more in profile than the plate face. At about 25 px on screen this reads, but the open shapes are slightly fuller than her closed mouth.
- The pose crossfades (wake to rise, freeze to back, the hands) show a half-transparent double figure for about 0.5 s. This is inherent to plate crossfades.
- The frame 2 dissolve from S7-02 to I7 does not line up the cord or the bed rail. The 10b-to-wide crossfade changes scale (the hands are not matched).
- After the pull stops, the wide holds only about 0.5 s before the fade. The 2 s hold in the plan does not fit the timing file.
- I checked stills and contact sheets only. I have not watched it in real time.
