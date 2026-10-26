# QA: hook-test-v10.1.mp4, candidate final (2026-10-27)

Independent QA (reel-qa skill). Render `out/hook-test-v10.1.mp4` (11.30 s, 339 frames), against `qa-hook-test-v9.8.md`
(passed) and the three changes: (a) the opening push, (b) the creep from P1 to the rush, (c) the ending as black + laugh,
with no rewind and no card. All 339 frames dumped. Frames 0 to 231 diffed against v9.8. Push and creep scale measured per
frame by a scale fit on blurred, normalised frames (about the frame and eye centres). The eye tracked per frame. Ending
frames and audio measured to the last sample. Frame sheets: `reviews/qa-v10.1-frames/`.

Method note: phase correlation on these grainy frames is pulled toward 0 px by the codec's block grid. The push and creep
numbers below come from a scale/shift fit and side-by-side frames, not from phase correlation.

## 1. Verdict: PASS (0 critical, 0 major, 4 minor)

All three changes work. The push is visible and smooth. The creep keeps the eye fixed and sharp. The ending is clean
black with the whole laugh. The sound is identical to v9.8, so all margins hold.

## 2. Issues (all minor)

| # | timecode | what | fix (optional) |
|---|---|---|---|
| 1 | 0.97 -> 1.00 s (f29 -> f30) | **The push lets go at strike 1.** The empty room ends the push at 1.113x (vs v9.8). The strike panels L1 to L3 are held at 1.066x (f31, f40, f90 all fit 1.066 to 1.067 vs v9.8). So the cut to the first flash is also a 4% pull-back (about 40 px at the top and bottom edges, 23 px at the sides). It is hidden by the flash and the cut, but the camera moves backwards at the moment you want it to keep leaning in. | End the push at 1.066x (a 6.6% push), or hold the strikes at 1.113x. Either way the framing carries straight through the flash. |
| 2 | 7.73 to 11.30 s | 3.57 s of black (grain only) under the laugh. It is designed (FINAL), but it is the longest picture-less stretch in any reel so far, and a scroll-away risk if this hook ever ships alone. As the opening of a full reel, the story starts after it, which is fine. | Keep it for the hook test. In the full reel, cut to the story by the second laugh. |
| 3 | 4.53 to 4.67 s | Known: K1/K2 under the bottom bar for about 4 frames. | As before. |
| 4 | 5.67 to 7.70 s | Known: the eye halo. | As before. |

## 3. The opening push (a)

- Scale vs f0, about the frame centre (958, 537): f1 1.010, f5 1.045, f10 1.075, f15 1.094, f20 1.105, f25 1.111, f29 1.113.
  It is monotone, with no frame stepping backwards and no repeated frame (each step smaller than the last: an ease-out). The centre stays
  fixed within 3 px. It starts at full speed on frame 0 (1% a frame), so there is no ease-in. That reads as "the camera is already
  moving" and is fine.
- Sharpness: the grain-filtered edge energy of the room (wardrobe and frames) is 0.641 to 0.646 on f0 to f29, the same as
  v9.8's unpushed room. The 11% upscale does not soften visibly at 1x (`f0-f29-opening-push-3x.png`).
- No figure in the doorway on any frame f0 to f29.

## 4. The creep (b)

- P1 (f164) matches v9.8's P1 exactly (diff under 3), so there is no jump at K8 -> P1.
- Scale vs f185, about the eye: f190 1.009, f195 1.018, f200 1.030, f205 1.042, f210 1.060, f215 1.075, f218 1.087,
  f220 1.093, f221 1.099. It speeds up gently (about 0.2% a frame early, 0.3 to 0.4% a frame at the end). In v9.8 the same
  stretch was 1.024. About 12% overall from P1, as asked.
- The eye stays put: centroid (506, 1077) from f186 to f221 (within 1 px). Then the rush zooms on it and the last rush frame
  holds it at (546 to 549, 898 to 905), centred.
- Into the rush: f221 1.099 -> f222 1.255. The first rush frame is a +14% step, the same size as v9.8's (+15%). The creep
  reaches the rush already moving, so the step reads as the rush speeding up, not as a jump.
- Sharpness at the eye (edge energy, 300 px box): 13.5 to 13.7 through the creep vs v9.8's 13.7 to 13.9. That is 1 to 2% lower and
  not visible. The hair strands stay crisp (`creep-v9.8-top-v10.1-bottom.png`).

## 5. The ending (c)

- f232 (7.733) to f338 (11.267): every frame is black with grain (mean luma 2.05 to 2.08, brightest pixel 22). There is no stray frame,
  no rewind and no card. The last frame is black.
- The laugh x3 from 7.70: the first at 7.75 to 8.3 (-4.5 to -10 dB), the second at 8.7 to 9.2, the third at 10.4 to 10.7 (-23 dB).
  The tail runs -30 (10.8) -> -44.5 (11.2) -> -48 dB over the last 10 ms, and the last sample is about 0. The third laugh plays
  whole and the 0.4 s fade lands on silence: no click, no cut word. There is no reversed tail anywhere.

## 6. Unchanged from v9.8 (checked)

- Frames 0 to 231 differ from v9.8 only where expected: the push (f0 to f29), the strike panels scaled 1.066 (the lit frames
  f30, 57, 81, 102 and their pulses), and the creep (f188 to f221). The grab K1 to K8 and P1 to P3 are identical.
- Thunder on its flash: 1.02 to 1.07 (f30), 1.90 to 1.92 (f57), 2.71 to 2.76 (f81), 3.42 to 3.45 (f102): 0 to +2 frames.
  "Beta..." 6.12 to 6.76 on P3/P4. Hit onset 7.525 on f226, cut at 7.733.
- Margins (`measure_hook.py`): "Beta" -14.6, hit -6.3 (**+8.3**, rule 8), thunder -13.7 (**+7.4**, rule 6), gap -45.0.
  Laughs -10.9 / -17.9 / -24.3. ebur128 -15.3 LUFS, LRA 9.1, true peak -1.4 dBTP.

## 7. Scripted results

ffprobe 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 11.300 s, 339 frames (= cues `end`). blackdetect: 1.23 to 1.90,
2.20 to 2.70, 3.00 to 3.40, 3.73 to 4.50 (designed dark frames with her there), 7.73 to 11.27 (the designed black ending).
freezedetect: none. flicker_scan: 3.40 (strike 3, designed). dropout_scan: f30 to f32, f57 to f59, f81 to f84, f106, f171
(strikes and the peek pulse): designed. silencedetect (-45 dB, 0.5 s): none.

## 8. Good (keep)

- The push gives the empty first second a purpose: it leans you toward the doorway she then appears in.
- The creep holds the eye dead centre and accelerates into the rush. The rush now feels like the end of one move, not a
  separate effect.
- The cleaner ending: the hit, black, and her laugh going away, with nothing after it.
