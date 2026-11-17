# Thoda Waqt: the full film, Scenes 1 to 7

**FINAL (worker final, 2026-11-18, `FINAL-BRIEF-EDITS-FULL.md`; everything approved).** Scene 1 is now
`S1/steps/S1-motion-v14-steps(.mp4|-30fps.mp4)` (the approved footsteps fix) with the approved **E3 ending**
(`audio/edits-s1s2/LOOP.md`): the S1 > S2 cut moves 37.000 > **40.300** (30 fps, frame 1209, in the middle of the song's loop
repeat) / **40.292** (24 fps, frame 967, the nearest frame: 8 ms early; the 24 fps file has no licensed music). Scene 1's
file ends at 39.633 / 39.625; the extra frames (30 fps 1190..1208, 24 fps 952..966) are rendered by S1's own renderer
`build_motion_v13.frame` (`join_s1_s5.worker_s1` -> `work/live<fps>/s1x_*.png`): the last shot's slow creep push and the
falling rain keep running (renderer vs file at its last frame 2.9, encode level; 30 fps frames vs the approved
`S1S2-master-cut-endE3-30fps.mp4` blurred 1.07, the same frame). Sound: `join_s1_s5.scene1_long` (copied from
`make_echo_cuts.scene1`, the E3 builder): the rain runs on past 39.17 with a second splice from 7 s back, stops on the cut
(30 ms); Scene 1's sound up to the cut equals E3's to -101 dB (wav vs wav). Then S2 v14, S3 v5g, S4 v5, S5 v6, S6+7 v6
unchanged: **every later time +3.300 s (30 fps) / +3.292 s (24 fps)**. Now **4520 frames** (30) / **3616 frames** (24),
both **2:30.667**. Joins at 30 fps: **0:40.300** (cut), **1:08.233**, **1:53.850**, **2:01.083**, **2:13.083** (dissolve
centres), end **2:30.667** (frame 4519). 24 fps: 0:40.292, 1:08.250, 1:53.850, 2:01.100, 2:13.100, end 2:30.667 (frame 3615).
The pre-final film (hold57, cut 37.0) is kept as `thoda-waqt-FULL-pre-final(.mp4|-30fps.mp4)`, its JSONs, docs and
scripts in `work/pre-final/`. Re-run: `work/run-final.sh` (both fps + QA, takes the render lock). The tables below are the
hold57 (pre-final) times: add +3.292 (24) / +3.300 (30) to everything after 0:37.0.


**Hold (worker hold57, 2026-11-18, `BUILD-BRIEF-S1-HOLD.md`, Sourabh approved `audio/edits-s1s2/AUDIO-QA.md`):** the S1 > S2
match cut moves from Scene 1's 36.42 to **37.0**, so it lands on Dil Ki Khamoshi's tonic downbeat (Edits song 145.967). No new
drawing: S1 v13 already runs to 39.67 and its push into his hair carries on through the extra frames, easing (frame step 7.2
to 5.6 at 30 fps; strip `work/hold57/s1-end-cut-{24,30}fps.jpg`). `join_s1_s5.py` `S1_CUT = 37.0` (24 fps 888 frames, 30 fps
1110: both exactly 37.000); Scene 1's no-music sound: the rain splice end `NEW` follows the cut (the main rain stem ends at
36.67, so past it the main rain carries on with its own rain from 2.5 s earlier, 0.3 s equal-power crossfade; level steady
-43 dB to 36.9, then it thins into the cut exactly as before; the with-music check against the approved 36.42 file is still
built at 36.42: residual -113.8 dB). Every later time moves **+0.542 s (24 fps) / +0.567 s (30 fps)**; nothing else changed
(per-join frame steps, clicks, sync, loudness identical to the pre-hold film). Now **3537 frames, 2:27.375** (24) and **4421
frames, 2:27.367** (30). The pre-hold film is kept as `thoda-waqt-FULL-pre-hold.mp4` / `-pre-hold-30fps.mp4`, its JSONs and
docs in `work/pre-hold/`. Re-run (e.g. when S2 v15 lands): `work/run-hold57.sh` (both fps + QA, takes the render lock).

Before the hold: `thoda-waqt-FULL.mp4` (24 fps, 3524 frames, 2:26.83) and `thoda-waqt-FULL-30fps.mp4` (4404 frames, 2:26.80), built by
`join_s1_s7.py` (2026-11-18 01:2x, worker build6) from the final-QA-fixed scenes: Scene 1 = v13, Scene 2 = v14, Scene 3 =
v5g, Scene 4 = v5, Scene 5 = v6, Scenes 6+7 = v6 (kitchen shoulder2 + QA #4/#6, `S6-S7/REPORT-v6.md`) with audio
`S6S7-v7-E1walk.wav`. Same clock, joins and length as the v5 film. The changes against it are only the five QA-FULL-FINAL
fixes and the kitchen (`REPORT.md` top). The v5 film (join8) is kept as `thoda-waqt-FULL-v5film.mp4` / `-v5film-30fps.mp4`, its JSONs in
`work/join8/*-v5film.json`. The build before that is `thoda-waqt-FULL-prev.mp4` / `-prev-30fps.mp4`. Edits imports the 30 fps
file (`thoda-waqt-FULL-for-edits.md`). Watch: `watch.html`. QA: `REPORT.md`. Joins 1 to 4 are `join_s1_s5.py`'s
(imported, now S1 v13 / S3 v5g). Scenes 1 to 5 alone: `thoda-waqt-S1-S5-qafix.mp4` (+30fps; `JOIN_SUFFIX=-qafix`; S1 v12 / S3 v5f, not rebuilt).

| Scene | File | In the film (24 fps) |
|---|---|---|
| 1 Rain breakup | `S1/S1-motion-v13.mp4`, frames 0 to 887 (hold: was 874) | 0:00.00 to 0:37.00 |
| 2 Morning with Mother | `S2/S2-slideshow-v14.mp4`, frames 0 to 662, then its tail under the dissolve | 0:37.00 to 1:04.96 |
| 3 Passing days | `S3/S3-slideshow-v5g.mp4`, its clock 0 = the dissolve centre | 1:04.96 to 1:50.56 |
| 4 Months pass | `S4/S4-v5.mp4`, its file from its -0.35 to its frame 173 (file 7.25) | 1:50.21 to 1:57.46 |
| 5 The tea stall | `S5/S5-v6.mp4`, its file from its -0.35 to its frame 287 (its t 11.65; file 12.0) | 1:57.46 to 2:09.46 |
| 6 Homecoming | `S6-S7/S6S7-v6.mp4`, its whole file (its t'' -0.35 to 17.59; the S5 > S6 dissolve is inside it, drawn from Scene 5 v5, identical to v6 there: reel vs files 1.82) | 2:09.46 to 2:17.20 |
| 7 The kitchen ending | the same file from its t'' 7.39 (kitchen) | 2:17.20 to 2:27.38 |

## The joins

| # | Film time (24 fps) | Kind | Length | Seen | Heard |
|---|---|---|---|---|---|
| 1 | 0:37.000 (frame 888; hold, was 0:36.458) | Hard match cut | 1 frame | Scene 1's push into his hair (tear falling), cut at the same framing to S2-10's hair, which zooms out to the morning room | Scene 1's rain stops on the cut (30 ms equal-power tail, no click); Scene 2's quiet room with sparse after-rain drips. No music: the 3 s music fade across this cut belongs to the Edits tracks (masters carry no licensed music) |
| 2 | 1:04.608 to 1:05.308, centre 1:04.958 | Dissolve (time passes) | 0.7 s (17 frames) | Mom holding him (S2-16c, v12's own push carrying on) dissolves into the next day's wide at the grille (S3-01) | Scene 2's room fades over its last 0.35 s (qsin); Scene 3 comes in from the dissolve centre with its night/room bed |
| 3 | 1:50.208 to 1:50.908, centre 1:50.558 | Dissolve (months pass) | 0.7 s (17 frames) | The dry evening street (S3-12, pull-back easing to rest) dissolves into his window (Scene 4's corner camera) | Simple Duet carries straight through (the same passage, no re-entry); Scene 3's street tail is in Scene 4's file; 0.2 s crossfade |
| 4 | 1:57.458 to 1:58.158, centre 1:57.808 | Dissolve (into the stall) | 0.7 s (17 frames) | His window with "kuch mahine baad" dissolves into the three friends on the bench at the tea stall after rain (S5-01); the title exits before the centre (as the approved `S5/S4S5-join-v2.mp4`) | Scene 4 to its file 7.25, then a 0.2 s linear crossfade into `S5-FINAL-music.wav`: Simple Duet carries on into Scene 5's lift, no jump |
| 5 | 2:09.458 to 2:10.158, centre 2:09.808 | Dissolve (home) | 0.7 s (17 frames) | The three friends laughing at the stall (S5-04) dissolves into the wet lane at night, him walking to the gate (S6-01). v5: the walk as v3 frame for frame, cut on walk-13 (his hand on the shut gate, latch click, 2:11.14) to the feet | Scene 5 to its file 12.0, then a 0.2 s linear crossfade into `S6S7-v7-E1walk.wav` (head = Scene 5 v5's stems; S5 v6 audio is bit-identical to v5). Residual under the crossfade -20.1 dB relative (the lane bed coming in, by design); the largest sample step (0.16) is Scene 5's own laugh 29 ms before the handover, as before |
| end | 2:27.375 (last frame 3536) | The film ends on the picture | the scene's own 6-frame fade | P4 > P5 hard cut on her laugh (2:21.46), P5 > house, the stop on the final C chord (2:24.82), the still last hold (drips, rings, window alive; freezedetect sees 1.9 s, designed); last frame luma 6.5, no black | Simple Duet's final C chord ringing out (-55 dB in the last 50 ms) |

30 fps: the same joins at 0:37.000 (frame 1110), 1:04.933 (centre), 1:50.550 (centre), 1:57.783 (centre), 2:09.783
(centre); the end at 2:27.367 (frame 4420). (Pre-hold: 0:36.433, 1:04.367, 1:49.983, 1:57.217, 2:09.217, 2:26.800.) Where a designed offset is not a whole frame the later scene moves by under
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
