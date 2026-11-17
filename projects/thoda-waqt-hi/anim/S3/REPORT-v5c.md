# Scene 3 v5c: the final v5 (worker v5build, 2026-11-17)

`S3-slideshow-v5c.mp4` (24 fps, 1094 frames, 45.58 s) and `S3-slideshow-v5c-30fps.mp4` (1368 frames, 45.60 s),
1080x1920 H.264 + AAC 48 kHz stereo. Builder `build_slideshow_v5.py` (TAG v5c) + `layers_s3.py` (V5) + faces patch +
friends patch. Audio `audio/S3/S3-FINAL-music.wav` (glass slide dropped). Join into Scene 4:
`anim/S4/S3S4-join-final.mp4` (`build_s4_v4.py --join-final`).

## What v5c adds to v5b
| What | How |
|---|---|
| Mom's hands leaving: S3-02ab (approved) | 02a to 5.95, 02ab 2 frames (hard, on twos), 02b from 6.033; 02ab takes 02a's light, steam and motes (no flicker) |
| 07b v5 (new eyes, approved) | new crop, one Codex half edit, closed band rebuilt from a/b (closed frame a = b exactly); the 26.20 blink unchanged |
| The HANDOVER (video model, Sourabh's pick) | `handover-video/frames/s1234/S3-07v00..v14` as whole plates on twos by its chart (f650 to f678, 07c from f680 = 28.333) under the 07 push; swaps set just before each 24 fps frame boundary so frame n shows drawing n (30 fps uses the covering time) |
| His eyes in the handover | the blink moved to f650 to f653: v00 (07b's eyes) half, closed; v01 (07c's eyes) closed, half (`s3_faces.LID_ALIAS`: v00 = 07b's lids, v01..v14 = 07c's; their faces are those plates pixel for pixel). The old 27.55 blink is gone |
| Layers on the handover plates | 07c's layers (leaf light, tarp, kettle steam); the glass steam follows the tracked glass (`handover-video/work/glass-s1234.json`); 07c's steam source set to the track's end (no step at 28.333) |
| A's mouth on the handover plates | closed (its box is untouched in every drawing: 0 diff) |
| S3 > S4 join | Scene 3 v5c's own frames to 45.6, then S3-12 rendered live (v5 layers, patches) with its pull-back easing to 1.00 at 45.95 under the dissolve |

## QA (reel-qa, full pass)
**Verdict: PASS.** 0 critical, 0 major, 2 minor (below).

Scripted, both files: ffprobe right; blackdetect none; freezedetect (1 s) none; flicker_scan 0; dropout_scan 0;
-18.7 LUFS integrated, -1.7 dBFS peak (= the S1/S2 masters' level; the reel's loudness is set at the final join);
no silence over 1 s. Frame-to-frame change over all 1094 frames: the 20 largest are all designed events (soft cuts
3.0, 5.3, 14.0, the 15.76 impact, 22.6, the 02ab>02b swap 6.04, the scooter crossing 20.0 to 20.17).

Frames (`work/v5b/qa/c-*.png`):
- **Every join** (13, from 6 frames before to 12 after, `c-joins-all.png`): eased soft cuts and dissolves, the 4-frame
  impact on the knock, no uncovered strip, no pop, no overlay on the wrong shot.
- **Handover frame by frame** (`c-handover.png`, f648 to f683 full size; `../hv-strip.png`): one continuous move on
  twos, his right hand takes the glass while A still holds it, A lets go and his hand drops to his knee, both his
  hands close round it; the glass is one object in one place every drawing. **No shake:** outside the moving arms
  every drawing is 07c (or 07b) pixel for pixel; the frame-to-frame change alternates 2.4 (the push only) and 4 to
  6.6 (a new drawing), with no spike.
- **Hands:** his right hand thumb side right for a right hand seen from the front; 5 fingers in each drawing at
  full size; A's bracelet on his left wrist in 06, 07 and the handover (continuity).
- **Mouths:** S3-01b v5 lips (one lower lip); A's flap 23.15 to 26.33 closed in every silent frame (`c-A-mouth.png`);
  friends (`c-fr-*.png`): B murmurs in 06, B's story 29.5 to 31.0 then closed, A's laugh opens on the 31.47 burst,
  B in 12; one mouth style per face.
- **Blinks** (`c-blinks-all.png`): 10.0 shut through the dissolve; 26.20 inside a blink; the handover f650 to f653;
  31.64 into the smile; the S3-10 tear wells 37.8 and slides to the cut.
- **Continuity:** A holds his chai in 06 (S3-06 v2) and in 07; 07 > 08 (another morning: new clothes, glass in his
  hands); 06 > 07 seats (him left, A right, B behind on the stool); 12 the same three at dusk.

Say-see: "Thoda kha le beta" (1.00, off screen, the wide) MATCH; "Haan maa, rakh do" (3.35, lip flap) MATCH; her
message (9.18 to 12.4, on his face, stop heard at 12.4) MATCH; A "Tu aaya kar..." (23.15, lip flap) MATCH.
SFX: clink 5.78 (thali lands, 02a), knock 15.85 (cut fully in 15.84), scooter 20.05 (centre crossing), fingers 27.6
(touch on f662 = 27.583, 0.02 s), laugh burst 31.47 (A's mouth 31.46), rain 34.1 (rain layer from 34.1), scooter
43.0 (dusk pass): all within 2 frames.

Minor (not fixed, taste):
1. The glass ends its slide fast into his hands (39 > 34 > 9.5 px a drawing, handvid's note); hold v12 one more
   frame if it reads abrupt.
2. 07c holds 0.42 s before the 28.75 dissolve (the move is 0.12 s longer than the GIF chart).

## Rebuild
`.venv-parler/bin/python anim/S3/build_slideshow_v5.py [--fps 30]` (about 2.5 min each; one at a time). Scene 4 join:
`.venv-parler/bin/python anim/S4/build_s4_v4.py --join-final`.
