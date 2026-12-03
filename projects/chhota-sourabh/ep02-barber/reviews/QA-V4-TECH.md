# QA ep 02 final v4: continuity + technical (independent)

Files: `final/out/preview-sarjo-v4.mp4` (song) and `final/out/final-v4-nomusic-clean.mp4` (Edits base). Frame numbers are
30 fps (frame / 30 = seconds). Method: all 577 frames scanned for black, freeze, flicker and dropouts; per-frame
difference to find every cut and dissolve; contact sheets; full-size strips at every cut and every action sound; the kada,
the brush and the face hair checked in each shot. `check_framing.py` was not run (it reads HyperFrames HTML, and this
build is python). Safe zones were measured by eye on full frames.

**3-line summary**
1. Verdict: **FAIL** (2 major, 3 minor). The audio, loop and brush/barber continuity are clean; the picture has no black, frozen or flash frames.
2. Fix before the Edits pass: (a) the boy's open-mouth smile at frames 290-310 breaks "never smiles from the brush on"; (b) the dissolve at frames 249-253 shows two boy heads and four eyes for about 4 frames.
3. Also fix: the brush sits in Instagram's bottom 420 px in the 03W and 03c shots, and the 202-207 dissolve double-exposes the brush.

## Scripted results
| Check | Result |
|---|---|
| ffprobe | both files: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 19.233 s (577 frames): PASS |
| blackdetect (0.1 s) / freezedetect (1.0 s) | none: PASS |
| flicker_scan / dropout_scan | 0 flash frames, 0 suspect frames: PASS |
| Loudness, preview | -15.1 LUFS integrated, peak -2.9 dBFS (target -14 to -16): PASS |
| Loudness, clean base | peak -0.4 dBFS, LRA 19.8 (sparse sounds, as designed; the song goes on top in Edits): PASS, but peak is near 0, so drop the base about 1 dB when the song is added |
| Silence, preview | only 18.64 to 19.24 s (the song has faded, the cold snip at 18.43 sits just before it): designed |
| Silence, clean base | gaps between sounds only (digital silence is the design, no bed): PASS |
| Cuts found (hard) | 176, 272, 320, 392, 428, 455, 491, 531: all clean |
| Dissolves found | 200-208 (02 to 03W), 248-253 (03W to 03c) |

## Per shot
| Shot | Frames / time | Verdict | Notes |
|---|---|---|---|
| open | 0-176 / 0.00-5.87 | PASS | Gold eye picture-left in every frame, hands hidden under the cape, hair map only grows. Four snips at 8, 42, 77, 112 line up with the blade closing. |
| 02 brush insert | 176-200 / 5.87-6.67 | PASS | Hard cut in, slow push-in. Brush and its spot are clear, above the bottom 420 px. |
| dissolve 02 to 03W | 200-208 | FAIL minor | The insert's big brush and the wide's small brush overlap, so a ghost brush and a ghost boy are visible for about 5 frames (202-207). Fix: shorten to a 3-frame dissolve, or hard-cut at 200. |
| 03W wide | 208-248 / 6.93-8.27 | FAIL major (safe zone) | Brush head at about y 1500-1700, inside the bottom 420 px, where Instagram's UI covers it. It is the point of the shot. Fix: shift or scale the shot up about 12 percent so the brush head sits above y 1500. |
| dissolve 03W to 03c | 248-253 | FAIL major | The wide's boy head and the close's boy head sit at different places and sizes, so for about 4 frames (249-252) there are two heads and four eyes (the frames where the face is half-faded). Fix: hard cut on frame 248, or match the head position and scale across the dissolve. |
| 03c close | 253-272 / 8.43-9.07 | FAIL major (safe zone) | The brush head is at about y 1550-1750, in the bottom 420 px. The boy's face is fine. Fix: raise the crop or move the brush up. |
| betrayal-A pickup | 272-320 / 9.07-10.67 | FAIL major (story) | The boy breaks into an open-mouth grin with blush at about frames 290-310 (flat closed mouth at 287, wide smile at 297-302). STORY.md and FEELING.md: no smile from the brush to the end, the mouth stays shut, hope is in the eyes. Fix: replace those frames with the closed-mouth hopeful look already at frames 272-287 and hold it to 320. The pickup grip lands at 282, which matches the 9.40 s sound. Brush is the same one and same size. |
| betrayal-B strokes | 320-392 / 10.67-13.07 | PASS | Brush strokes land at 330, 346 and 362, matching the sounds at 11.00, 11.53 and 12.07. The brush never touches the boy. The kada is on the barber's left wrist (the brushed forearm) and the brush is in the right hand. The boy's mouth is wide open (frames 345-391), more than "a little open": taste note only. |
| betrayal-C set-down | 392-428 / 13.07-14.27 | PASS | Brush set down at about frame 399-401, the knock at 401 matches. Same spot, in front of the chair. Scissors on the counter as before. The barber's hand rests flat on the cape over the boy's lap (frames 392-440): acceptable, but it is a touch near the boy. |
| betrayal-D looks up | 428-455 / 14.27-15.17 | PASS | Barber's face is blurred at the right edge, not looking at the boy. Gold eye picture-left. |
| betrayal-E back to brush | 455-491 / 15.17-16.37 | PASS | The cut at 455 is invisible (same pose both sides). The brush is back at its spot. |
| 08r1 | 491-531 / 16.37-17.70 | PASS | Hair map matches the end of betrayal-E. The scissors and hand over the head are fine. |
| 08r2 | 531-577 / 17.70-19.23 | PASS | Hurt look to the side. Cold snip at 553 (18.43 s) has a scissors visual. Kada hand beside the head. Barber's eyes go to the hair, not to the boy's face. |
| loop | 576 to 0 | PASS (minor note) | The face hair snaps from heavy to clean at the loop. That is the designed hard cut (timing.json "loop"), and the music is already faded and the snip sits just before it. Frame 0 gets the first snip at 0.267 s with the song downbeat. |

## Continuity answers
- Boy: same face, gold eye picture-left in every shot, hands never visible (under the cape): PASS. Hair map: grows only in the opening, then constant: PASS.
- Barber: same man in every shot. Kada on the LEFT wrist: matches in the strokes shot, the close at 520-576 and the hands in frames 272-300: PASS. Never looks at the boy's face: PASS. Brush hand is the right.
- ONE brush: same size, same spot (centre, in front of the chair on the counter), never touches the boy: PASS.
- Set and eye-lines: the same room throughout, and nothing jumps: PASS.

## Sound
| Cue | Time | Visual | Offset | Verdict |
|---|---|---|---|---|
| snip 1-4 | 0.27, 1.40, 2.57, 3.73 | scissors close | within 2 frames | PASS |
| soft snips | 7.13, 7.93, 8.67 | barber cutting, small in the wide / at the top of the close | n/a | PASS |
| pickup | 9.40 (282) | hand closes on the handle | 0 | PASS |
| strokes | 11.00 / 11.53 / 12.07 | bristles on the forearm | 0 | PASS |
| set-down | 13.37 (401) | brush hits the counter | 0 to 1 frame | PASS |
| bounce | 13.53 | small rebound | n/a | PASS |
| soft snip | 18.43 | scissors at the head | n/a | PASS |
| Song start / end | 0.0 / 16.2-18.6 | music in from frame 0 on the first snip, and a 2.4 s fade ending at 18.6 | n/a | PASS |

## What is good (do not break)
The brush insert and push-in, the three strokes with the matching sounds, the set-down and its knock, the quiet loop
point (fade, cold snip, restart on snip plus downbeat), the hair map, and the eye-lines.
