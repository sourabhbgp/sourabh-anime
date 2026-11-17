# Thoda Waqt: the full film, Scenes 1 to 7

`thoda-waqt-FULL.mp4` (24 fps, 3606 frames, 2:30.25) and `thoda-waqt-FULL-30fps.mp4` (4506 frames, 2:30.20), built by
`join_s1_s7.py` from the approved finals (Scene 2 = v12, Scene 5 = v2, Scenes 6+7 = v1, 2026-11-17). Edits imports the
30 fps file (`thoda-waqt-FULL-for-edits.md`). Watch: `watch.html` (a button 3 s before each join and the ending). QA:
`REPORT.md`. Joins 1 to 4 are frame-identical to the S1 to S5 draft (`thoda-waqt-S1-S5*.mp4`, `join_s1_s5.py`, kept;
`join_s1_s7.py` imports it).

| Scene | File | In the film (24 fps) |
|---|---|---|
| 1 Rain breakup | `S1/S1-motion-v10.mp4`, frames 0 to 874 (to the 36.42 cut) | 0:00.00 to 0:36.46 |
| 2 Morning with Mother | `S2/S2-slideshow-v12.mp4`, frames 0 to 662, then its tail under the dissolve | 0:36.46 to 1:04.42 |
| 3 Passing days | `S3/S3-slideshow-v5c.mp4`, its clock 0 = the dissolve centre | 1:04.42 to 1:50.02 |
| 4 Months pass | `S4/S4-v4.mp4`, its file from its -0.35 to its frame 173 (file 7.25) | 1:49.67 to 1:56.92 |
| 5 The tea stall | `S5/S5-v2.mp4`, its file from its -0.35 to its frame 287 (its t 11.65; file 12.0) | 1:56.92 to 2:08.92 |
| 6 Homecoming | `S6-S7/S6S7-v1.mp4`, its whole file (its t -0.35 to 20.99; the S5 > S6 dissolve is inside it) | 2:08.92 to 2:18.47 |
| 7 The kitchen ending | the same file from its t 9.2 (S7-01) | 2:18.47 to 2:30.25 |

## The joins

| # | Film time (24 fps) | Kind | Length | Seen | Heard |
|---|---|---|---|---|---|
| 1 | 0:36.458 (frame 875) | Hard match cut | 1 frame | Scene 1's push into his hair (tear falling), cut at the same framing to S2-10's hair, which zooms out to the morning room | Scene 1's rain stops on the cut (30 ms equal-power tail, no click); Scene 2's quiet room with sparse after-rain drips. No music: the 3 s music fade across this cut belongs to the Edits tracks (masters carry no licensed music) |
| 2 | 1:04.067 to 1:04.767, centre 1:04.417 | Dissolve (time passes) | 0.7 s (17 frames) | Mom holding him (S2-16c, v12's own push carrying on) dissolves into the next day's wide at the grille (S3-01) | Scene 2's room fades over its last 0.35 s (qsin); Scene 3 comes in from the dissolve centre with its night/room bed |
| 3 | 1:49.667 to 1:50.367, centre 1:50.017 | Dissolve (months pass) | 0.7 s (17 frames) | The dry evening street (S3-12, pull-back easing to rest) dissolves into his window (Scene 4's corner camera) | Simple Duet carries straight through (the same passage, no re-entry); Scene 3's street tail is in Scene 4's file; 0.2 s crossfade |
| 4 | 1:56.917 to 1:57.617, centre 1:57.267 | Dissolve (into the stall) | 0.7 s (17 frames) | His window with "kuch mahine baad" dissolves into the three friends on the bench at the tea stall after rain (S5-01); the title exits before the centre (as the approved `S5/S4S5-join-v2.mp4`) | Scene 4 to its file 7.25, then a 0.2 s linear crossfade into `S5-FINAL-music.wav`: Simple Duet carries on into Scene 5's lift, no jump |
| 5 | 2:08.917 to 2:09.617, centre 2:09.267 | Dissolve (home) | 0.7 s (17 frames) | The three friends laughing at the stall (S5-04, Scene 5 v2's own pull back still running) dissolves into the wet lane at night, him walking to the gate (S6-01, Scene 1's high wide). One drawing each side, no face over a face (`work/qa-s7-24/join-S5-S6.jpg`) | Scene 5 to its file 12.0, then a 0.2 s linear crossfade into `S6S7-FINAL-music.wav`, whose head carries Scene 5's stems sample-exact (lag 0; the sum moves at most +0.18 dB, the S6S7 limiter settling in its first 120 ms); the stall hands over to the lane under the dissolve, Simple Duet carries on, no click (0.049 against the file's 99.9th percentile 0.136) |
| end | 2:30.25 (last frame 3605) | The film ends on the picture | none added | Scene 7's slow pull back from the lit window to the house from across the lane (wide at the cadence 2:28.46), crawl to the last frame. No black, no hold | Simple Duet's last chord ringing; only the scene's own 6-frame fade ending on the last frame (-25 dB until 0.1 s before the end, -41 dB in the last 50 ms) |

30 fps: the same joins at 0:36.433 (frame 1093), 1:04.367 (centre), 1:49.983 (centre), 1:57.217 (centre), 2:09.217
(centre); the end at 2:30.200 (frame 4505). Where a designed offset is not a whole frame the later scene moves by under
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
