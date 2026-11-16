# Scene 3 v4: step 2, faces + motion layers (2026-11-17)

`S3-slideshow-v4.mp4` (24 fps, 1094 frames, as v3) and `-30fps`; builder `build_slideshow_v4.py` = v2/v3's picture
(cut, timing, camera unchanged) + `layers_s3.py` + the FACES patch (`faces/s3_faces.install`, SLOW_03C off, asserted).
Audio `audio/S3/S3-FINAL-music.wav` (= v3's: correlation 1.0).

## Layers (layers_s3.py: plate space, scene clock, soft masks, no wind, nothing drawn on his body)
| Shots | Layer |
|---|---|
| S3-01, 01b, 02a/b | sun patches shimmer through leaves (two drifting fields, about +-5%, his figure and her arm masked out); steam from the thali |
| S3-03, 03c | the phone's cool glow on his face flickers very slightly (uniform within the glow, about +-2%) |
| S3-05 | the glow at the face-down phone's edges dims 17.3 and dies 17.6 (as v2) |
| S3-06, 07a/b/c, 12 | leaf shadows drift slowly on the ground (people masked out; faint at dusk) |
| S3-06, 07, 08, 12 | steam: the kettle, his tea glass, A's glass |
| S3-12 | the bare bulb's warm glow breathes very gently (about 2.6 s) |
| S3-09 | rain drops appear on the glass and a few run down, growing from 34.1; soft rain light slides down the wall |
| S3-10, 11 | soft rain light slides down over him, large soft blobs only (no texture on the face) |

Not done: the S3-04 screen animation. The insert now comes after the stop (12.4) and the drawing already shows the
stopped bubble, so nothing on that screen should move.

## Faces (faces/README.md)
Lip flap 3.35 to 4.66 on S3-01b (closed mouth in every silent frame); eyes shut across the 10.0 soft cut, open on
"Sun na"; blinks with the swaps 26.20 and 31.64 (the smile); one slower blink on S3-10 37.88 to 38.04, the tear wells
37.80 and slides to the cut 39.6.

## Checks
- Black, freeze (1 s), flicker, dropouts: none in both files.
- A layers-only render (`work/v4-layers-test.mp4`) against v3: no spikes in frame-to-frame change (max extra 0.36),
  full-size crops at 0.5 s steps (`work/layers-full.jpg`): no mask edges, nothing crawling on faces.
- v4 against the layers-only render: they differ only at the face events, by more than encoder noise (mouth around
  4 s, 26.2, 31.6, 37.9 to 39.6).
- Every face event frame by frame at full size, 24 and 30 fps (`work/f-24-*.jpg`, `work/f-30-*.jpg`): right plate,
  right lids on every swap frame, no doubled eyes in the 10.0 dissolve, mouth closed in silence, the tear continuous.
