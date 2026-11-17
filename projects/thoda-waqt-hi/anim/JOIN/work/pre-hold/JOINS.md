# Thoda Waqt: the full film, Scenes 1 to 7

`thoda-waqt-FULL.mp4` (24 fps, 3524 frames, 2:26.83) and `thoda-waqt-FULL-30fps.mp4` (4404 frames, 2:26.80), built by
`join_s1_s7.py` (2026-11-18 01:2x, worker build6) from the final-QA-fixed scenes: Scene 1 = v13, Scene 2 = v14, Scene 3 =
v5g, Scene 4 = v5, Scene 5 = v6, Scenes 6+7 = v6 (kitchen shoulder2 + QA #4/#6, `S6-S7/REPORT-v6.md`) with audio
`S6S7-v7-E1walk.wav`. Same clock, joins and length as the v5 film. The changes against it are only the five QA-FULL-FINAL
fixes and the kitchen (`REPORT.md` top). The v5 film (join8) is kept as `thoda-waqt-FULL-v5film.mp4` / `-v5film-30fps.mp4`, its JSONs in
`work/join8/*-v5film.json`. The build before that is `thoda-waqt-FULL-prev.mp4` / `-prev-30fps.mp4`. Edits imports the 30 fps
file (`thoda-waqt-FULL-for-edits.md`). Watch: `watch.html`. QA: `REPORT.md`. Joins 1 to 4 are `join_s1_s5.py`'s
(imported, now S1 v13 / S3 v5g). Scenes 1 to 5 alone: `thoda-waqt-S1-S5-qafix.mp4` (+30fps; `JOIN_SUFFIX=-qafix`; S1 v12 / S3 v5f, not rebuilt).

| Scene | File | In the film (24 fps) |
|---|---|---|
| 1 Rain breakup | `S1/S1-motion-v13.mp4`, frames 0 to 874 | 0:00.00 to 0:36.46 |
| 2 Morning with Mother | `S2/S2-slideshow-v14.mp4`, frames 0 to 662, then its tail under the dissolve | 0:36.46 to 1:04.42 |
| 3 Passing days | `S3/S3-slideshow-v5g.mp4`, its clock 0 = the dissolve centre | 1:04.42 to 1:50.02 |
| 4 Months pass | `S4/S4-v5.mp4`, its file from its -0.35 to its frame 173 (file 7.25) | 1:49.67 to 1:56.92 |
| 5 The tea stall | `S5/S5-v6.mp4`, its file from its -0.35 to its frame 287 (its t 11.65; file 12.0) | 1:56.92 to 2:08.92 |
| 6 Homecoming | `S6-S7/S6S7-v6.mp4`, its whole file (its t'' -0.35 to 17.59; the S5 > S6 dissolve is inside it, drawn from Scene 5 v5, identical to v6 there: reel vs files 1.82) | 2:08.92 to 2:16.66 |
| 7 The kitchen ending | the same file from its t'' 7.39 (kitchen) | 2:16.66 to 2:26.83 |

## The joins

| # | Film time (24 fps) | Kind | Length | Seen | Heard |
|---|---|---|---|---|---|
| 1 | 0:36.458 (frame 875) | Hard match cut | 1 frame | Scene 1's push into his hair (tear falling), cut at the same framing to S2-10's hair, which zooms out to the morning room | Scene 1's rain stops on the cut (30 ms equal-power tail, no click); Scene 2's quiet room with sparse after-rain drips. No music: the 3 s music fade across this cut belongs to the Edits tracks (masters carry no licensed music) |
| 2 | 1:04.067 to 1:04.767, centre 1:04.417 | Dissolve (time passes) | 0.7 s (17 frames) | Mom holding him (S2-16c, v12's own push carrying on) dissolves into the next day's wide at the grille (S3-01) | Scene 2's room fades over its last 0.35 s (qsin); Scene 3 comes in from the dissolve centre with its night/room bed |
| 3 | 1:49.667 to 1:50.367, centre 1:50.017 | Dissolve (months pass) | 0.7 s (17 frames) | The dry evening street (S3-12, pull-back easing to rest) dissolves into his window (Scene 4's corner camera) | Simple Duet carries straight through (the same passage, no re-entry); Scene 3's street tail is in Scene 4's file; 0.2 s crossfade |
| 4 | 1:56.917 to 1:57.617, centre 1:57.267 | Dissolve (into the stall) | 0.7 s (17 frames) | His window with "kuch mahine baad" dissolves into the three friends on the bench at the tea stall after rain (S5-01); the title exits before the centre (as the approved `S5/S4S5-join-v2.mp4`) | Scene 4 to its file 7.25, then a 0.2 s linear crossfade into `S5-FINAL-music.wav`: Simple Duet carries on into Scene 5's lift, no jump |
| 5 | 2:08.917 to 2:09.617, centre 2:09.267 | Dissolve (home) | 0.7 s (17 frames) | The three friends laughing at the stall (S5-04) dissolves into the wet lane at night, him walking to the gate (S6-01). v5: the walk as v3 frame for frame, cut on walk-13 (his hand on the shut gate, latch click, 2:10.60) to the feet | Scene 5 to its file 12.0, then a 0.2 s linear crossfade into `S6S7-v7-E1walk.wav` (head = Scene 5 v5's stems; S5 v6 audio is bit-identical to v5). Residual under the crossfade -20.1 dB relative (the lane bed coming in, by design); the largest sample step (0.16) is Scene 5's own laugh 29 ms before the handover, as before |
| end | 2:26.83 (last frame 3523) | The film ends on the picture | the scene's own 6-frame fade | P4 > P5 hard cut on her laugh (2:20.92), P5 > house, the stop on the final C chord (2:24.28), the still last hold (drips, rings, window alive; freezedetect sees 1.9 s, designed); last frame luma 6.5, no black | Simple Duet's final C chord ringing out (-55 dB in the last 50 ms) |

30 fps: the same joins at 0:36.433 (frame 1093), 1:04.367 (centre), 1:49.983 (centre), 1:57.217 (centre), 2:09.217
(centre); the end at 2:26.800 (frame 4403). Where a designed offset is not a whole frame the later scene moves by under
half a frame with its sound (24 fps: Scene 3 +12 ms on Scene 2; 30 fps: Scene 3 -13 ms on Scene 2, Scene 4 +17 ms on
Scene 3, Scene 5's picture 1/60 s before its sound). Scene 6 starts on a whole Scene 5 frame at both rates (288 / 360),
so at 30 fps Scenes 6 and 7 keep Scene 5's 1/60 s (17 ms, sound late, measured 20 ms), inside lip sync.
At 30 fps the S5 file's dissolve picked Scene 4 frames by round() (a doubled frame every second frame); the join
re-renders those 21 dissolve frames live with `build_s5_v2` and Scene 4 frames 217, 218, 219 ... in order.

## What was rebuilt (and why)

- **S2 > S3:** Scene 3's own file opens mid-dissolve and its first 0.35 s carries a Scene 2 picture drawn by Scene 3's
  builder from Scene 2 **v8** (an older S2-16c drawing at v8's framing): played after v12 it would jump to a different
  drawing halfway through. The whole dissolve is rebuilt: Scene 2 v12's own frames (6 frames past its file end rendered
  by `build_slideshow_v12.live`) under Scene 3's first shot rendered live by its v5c builder.
- **S3 > S4:** as `build_s4_v4.py join_final()` (the approved `S3S4-join-final.mp4`): S3-12 rendered live past 45.6.
- **S5 > S6:** nothing rebuilt: Scene 6+7's file draws the dissolve from Scene 5 v2's builder at the same times as
  Scene 5's file (Scene 6 frame 0 against Scene 5 frame 288: 2.1, encode level; one frame step is 5.0).
- **No-music master:** Scene 1's and Scene 2's mixes rebuilt from their own stems and chain without the scratch
  reprise (residual of the with-music rebuild against the approved files: -112 and -117 dB).
