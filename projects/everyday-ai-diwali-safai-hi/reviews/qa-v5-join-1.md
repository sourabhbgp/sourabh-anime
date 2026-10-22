# QA: out/v5/join-draft-1.mp4 (full reel, 90.87 s, four parts joined at frames 570, 1472, 2189)

Reviewer: independent QA (reel-qa skill, full-reel mode), 2026-10-22. Sources: SCENES-v5.md, STORYBOARD-v5.md (timing
table, "Light dies with the diyas"), reviews/qa-v5-p1..p4.md, video/compositions/v5-p1..p4.html,
media/sfx/v5/radio-C.wav, media/sfx/make/radio_v6.py. Frames in the scratchpad (qaj/), not in the project.

## 1. Verdict: PASS (0 critical, 1 major, 6 minor)

No MISMATCH, no continuity break, no broken frame. The joins are clean, the audio is the mix sample for sample, and
every must-fix from the four part reports is fixed in this render. One major remains: 2026 does not read darker than
2024 (fix in p3, grade only, no art).

## 2. Issues

| # | Reel time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 49.07 to 64.93 (D1, CF-4, S26, D2) | major | light rule ("each year darker") | Mean frame luma by year: 2019 hook 128 to 148, CF-1 night 84; 2022 about 80; 2024 call 54, 2024 end (CF-3) 24 to 30; **2026 opens at 64 to 67 (D1 insert) and the call sits at 47 to 50 (CF-4, S26)**. D1 is brighter than any 2024 frame, and after the black end of 2024 the 2026 moonlit courtyard reads lighter, not darker. Only S6 (22 to 27, then black) is clearly the darkest. Frames `qaj/full/f50.0.png`, `f58.0.png` vs `f47.8.png`. | **p3 file (v5-p3.html).** Whole-frame grade, no part warps: D1 and D2 down to mean luma about 42 to 45; CF-4 and S26 down about 15 to 20 percent (mean about 40 to 42), a little more blue-grey and a tighter vignette than S24. Her face has room: S26 face crop max is 173 now; keep it at or above about 130. Recheck on a phone at 30 percent brightness. |
| 2 | 66.18 to 67.6 (CF-6 wide) | minor | face floor | p3 fix applied (face max was 69, now about 100, mean 47 to 49); readable at 2x zoom, still small and dim at phone size (face about 60 px wide). Target was 110 to 120. | **p3:** raise the second warm radial on her face about 15 percent (tied to `Lt`) so face max reaches about 115. |
| 3 | 47.40 to 49.07 (CF-3 dark hold) | minor | everything moves | freezedetect flags this 1.67 s hold (no speech, designed R3 hold after the hum stops). The 4 diya flames move only 0.05 to 0.5 grey levels per frame; nothing visibly lives. | **p2:** double the diya flame flicker amplitude in CF-3 for this hold (flame layers only), or accept as designed. |
| 4 | 45.6 to 49.07 (CF-3) | minor | light read | The added warm side light (p2 fix, works: face max 110) has its hot spot in the air just in front of her nose, reading a little like a glow source at her face rather than light from the diyas at the door. | **p2:** move the radial's centre about 60 px right and 40 px down (toward the step diyas) and soften it, so the light falls ON her cheek from the diyas' side. |
| 5 | 66.18 to 70.98 (CF-6) | minor | continuity (taste) | The shawl reads maroon-red under the diya light; in S26 and D1/D2 it is dark brown. Same night, minutes later; warm light explains most of it. | **p3:** optional: lower saturation of the warm tint on the shawl area by whole-frame grade (less red in the warm radial), or accept. |
| 6 | 55.97 to 58.40, 59.03 to 60.67 (S26) | minor | scripted false hit | freezedetect flags both, under Nani's line from 57.50. Checked the mouth crop per frame: the flap opens and closes on her phrases (diffs 8 to 13 on open frames, closed in the 59.25 to 59.83 gap) and the grain moves every 2 frames. Not frozen. | None. |
| 7 | 89.71 to 90.87 | minor | end | Final 1.15 s: digital silence over the dim bag with the three pills. Designed (timeline), and the pills are readable 1.5 s or more. | None, or let the dim fall to black over the last 0.5 s if Sourabh wants a closed ending. |

## 3. Joins

| Join | Picture (frame, time) | Mix event | Offset | Verdict |
|---|---|---|---|---|
| p1 to p2 | 570, 19.000 (CF-1 warm night, luma 84, to K1a 2022 dusk, 83) | storyboard 18.991; paper tick 19.041; card turn visible 19.10 | +9 ms; turn 2 frames after tick | Clean hard cut, no strip, same grain, light steps down with the year |
| p2 to p3 | 1472, 49.067 (CF-3 near black, 24, to D1 2026 insert, 67) | storyboard 49.082; tick 49.132; turn 49.17 | -15 ms | Clean hard cut; brightness jumps UP into 2026 (issue 1) |
| p3 to p4 | 2189, 72.967 (true black with smoke thread to CF-7 grey day, 108) | storyboard 72.983; silence ends 73.02; tick 73.033; turn 73.07 | -16 ms | Clean; light returns to the world as designed (S7 flat grey) |

Sound across every join: null test of the MP4's audio against `radio-C.wav` leaves -65 dB RMS residual at zero offset
(-15 dB at 5 ms off), so the reel's audio IS the continuous mix, sample aligned; no seam, no level jump at any join.

**Year card:** identical in all four parts: same position, size, look; each part opens on the previous year's page
(2019, 2019, 2024, 2026) and the turn starts 0.06 s after the paper tick and lasts 0.43 s (frames 573 to 584,
1475 to 1486, 2192 to 2203, same curve). The 2022, 2024 and 2026 cards fade after the turn (p2 fix applied); the last
turn reads "Agli Diwali". Consistent.

**Grain and grade:** all four compositions use the same grain (`grain-p2.png`, overlay 0.07, seeded every 2 frames);
measured frame-to-frame grain motion in every part. Grade steps: warm gold (2019), dusk violet (2022), grey-blue
(2024), moon blue (2026), black (flame-out), cold grey (S7), dim grey (S8). Ordering broken only by issue 1.

## 4. Part must-fixes re-checked in this render

| Report | Must-fix | Status |
|---|---|---|
| p1 #1 | Nani's flap closed on state 2 | FIXED: v5-p1.html lines 194, 203 pass distinct mouths; mouth crop changes every 2 to 4 frames through 0.47 to 3.51 with three levels, closed in the 1.23 to 1.89 gap |
| p1 #2 | Mattress flop with no picture | FIXED: radio_v6.py plays it off screen (-7 dB, low-passed 1.2 kHz, wetter) |
| p2 #1 | 2024 brighter than 2022 | FIXED: 2024 at 54 vs 2022 at 80 |
| p2 #2 | CF-3 face unreadable | FIXED: face crop max 110 (was 60); see issue 4 for placement |
| p2 #3, #10, p3 #4, #5 | Leaf rule, grain across parts | FIXED |
| p3 #1 | Diya flame on the match tip (MISMATCH) | FIXED: flame grows from the wick in the bowl (69.0), match stick gone, fingers rest by the rim; bends flat on the gust, dies at 70.98 |
| p3 #2 | CF-6 face floor | PARTLY: max 69 to about 100 (issue 2) |
| p4 #1 | S8 dead black card | FIXED: S8 at luma 42, no freeze flagged 80.8 to 89.7 |

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, 2726 frames, 90.866 s (timeline 90.873, within 0.1 s); AAC 48 kHz stereo.
- Loudness: **-14.0 LUFS integrated, true peak -1.9 dBTP**, LRA 10.4 LU. Pass.
- silencedetect (-45 dB, 1 s): 70.98 to 73.04 and 89.71 to 90.86, both the designed true digital silences.
- blackdetect: 70.97 to 72.97 only (designed flame-out black, smoke thread on it).
- freezedetect: 47.40 to 49.07 (issue 3), 55.97 to 58.40 and 59.03 to 60.67 (false hits, issue 6), 70.97 to 72.97
  (designed black).
- flicker_scan: 2726 frames, 0 flash. dropout_scan: 0 suspect frames.
- Contact sheets at 2 fps, all 11 looked at; every join frame -6 to +12 looked at.
- Not done here: QuickTime end-to-end play (the null test and frame counts show no stream-copy freeze; the orchestrator
  should still watch it once end to end before Sourabh sees it).

## 6. Genuinely good (do not break)

- The audio is the single continuous mix, perfectly aligned; keep joining the picture over radio-C, never per-part audio.
- The three year-card turns are frame-identical: the time-lapse device reads as one system.
- The hook flap, the flame-from-the-wick and the gust bend are now right; the flame-out to true black with the smoke
  thread, then the cold grey S7, is the strongest light beat in the reel.
- S8 is dim but alive; the pills are readable and stay clear of the face (there is none) and the bag.
