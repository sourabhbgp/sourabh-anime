# Thoda Waqt S3: slideshow v1 timing (Step 1: cut, camera, joins)

Video: `S3-slideshow-v1.mp4` (1080x1920, 24 fps, 960 frames, 40.00 s = `audio/S3/S3-FINAL.wav`); 30 fps copy
`S3-slideshow-v1-30fps.mp4`. Built by `build_slideshow_v1.py` (also writes `timing-shots-v1.json`), from Scene 2 v8's
builder. Clock: `audio/S3/timing.json` (0 = the centre of the dissolve from S2-16c). Shot times are the konte's except
two cuts moved for the rules (5.5 to 5.3, 12.0 to 12.2; below). Step 1 only: no lip sync, no in-betweens, no motion
design.

**Numbers:** 16 changes in the scene (12 joins + 4 swaps; the dissolve in from Scene 2 not counted, as in Scene 2) =
one per 2.50 s (limit 2.5). Mid-blend 14.6% (limit 20%). Pushes 2.0 to 2.9% a second, one pull back (2.2%).

One line per shot: number, frames, start (join centre), length, join in, move, events.

- **1** S3-01: 0.00, 3.00. In: DISSOLVE 0.7 s (-0.35 to 0.35) from S2-16c, whose push (1.9% a second) carries on
  under it. Push 1.04 to 1.15 (2.9%/s) toward him at the window. Her line off screen 1.00 to 2.39.
- **2** S3-01b: 3.00, 2.30. Soft cut 6 fr. Push 1.10 to 1.17 (2.4%/s) on his profile. His line 3.35 to 4.66.
- **3** S3-02a, 02b: 5.30, 2.70. Soft cut 6 fr (was 5.5: moved so the hands swap is 0.5 s clear of the join AND 02b
  has 1.5 s clean before the dissolve). Push 1.00 to 1.07 (2.1%/s). Clink 5.78 on a; a to b (her hands gone) 5.95 to
  6.12 (4 fr, registered plate); her steps away 6.55 on b.
- **4** S3-03: 8.00, 2.50. DISSOLVE 0.7 s (another night). Push 1.00 to 1.07 (2.3%/s). Message 8.56 to 10.9.
- **5** S3-04: 10.50, 1.70. Soft cut 6 fr. Push 1.03 to 1.08 (2.5%/s) on his thumb. The tap 10.9.
- **6** S3-05: 12.20, 1.80. 4-fr cut, fully in 12.28 on the phone onto the tiles 12.30 (was 12.0: the insert now
  holds 1.7 s). Push 1.03 to 1.09 (2.5%/s). Head back 12.7, long breath 12.75.
- **7** S3-06: 14.00, 3.00. DISSOLVE 0.7 s (another day). Push 1.00 to 1.08 (2.2%/s) drifting with his walk.
  Scooter 14.45.
- **8** S3-07a, b, c: 17.00, 6.50. Soft cut 8 fr, fully in 17.17 before the glass slides 17.3. Push 1.00 to 1.17
  (2.2%/s), his face drifting left toward his place in the next three-shot. A's line 17.55 to 20.73. a to b HARD at
  20.60 (eyes lift to A). b to c HARD at 21.85 (fingers close, eyes drop; the finger sound 22.0).
- **9** S3-08a, 08b: 23.50, 5.00. DISSOLVE 0.7 s (another morning). Push 1.00 to 1.12 (2.0%/s) toward him. Laugh
  burst 25.87; a to b (the ONE smile) HARD at 26.04 (4 fr after); the smile holds 2.1 s into the dissolve (no return
  to a).
- **10** S3-09: 28.50, 2.50. DISSOLVE 0.7 s (that night; rain starts). Push 1.00 to 1.07 (2.2%/s) toward his hair.
  Memory line 29.55 to 30.48.
- **11** S3-10: 31.00, 3.00. Soft cut 8 fr. Push 1.03 to 1.11 (2.3%/s) on his eyes. Held breath 31.75.
- **12** S3-11: 34.00, 2.00. Soft cut 6 fr. Push 1.02 to 1.08 (2.3%/s) on the fist. Blanket 34.25, catch 34.55.
- **13** S3-12: 36.00, 4.00. DISSOLVE 0.7 s (another day, dry dusk). PULL BACK 1.10 to 1.00 (2.2%/s), easing a
  little into the full framing at 40.0. Scooter 37.4.

**Eye trace at the joins** (subject screen %, jump out to in; limit 25 on cuts): 3.00: 22.2; 5.30: 16.8; 10.50:
6.3; 12.20: 25.2; 17.00: 21.5; 31.00: 18.9; 34.00: 12.3. Dissolves: 8.00: 22.0; 14.00: 41.4; 23.50: 24.5; 28.50:
62.1; 36.00: 23.3.

**Clean time before each dissolve** (rule 1.5 s): 02b 1.53, S3-05 1.37, S3-07c 1.30, S3-08b 2.11, S3-11 1.52.

## v1c (2026-11-17): the flashback

`S3-slideshow-v1c.mp4` (+ 30 fps), 41.50 s, builder `build_slideshow_v1c.py`, numbers `timing-shots-v1c.json`,
audio the new `audio/S3/S3-FINAL.wav` (timing.json now 41.5 s). Shots 1 to 9 as v1. Then:
- **10** S3-09: 28.50 to 30.00. Dissolve in (that night). Push 1.00 to 1.05 (2.6%/s).
- **11** FLASHBACK S1-04en (memory grade: cold blue, desaturated): 30.00, 0.80. Hard cut, 2-frame edge. Push 1.03 to
  1.06. Her line (Scene 1 stems, with the lane rain) 30.14 to 31.37.
- **12** FLASHBACK S1-05ta (same grade): 30.80, 0.70. Hard cut, 2-frame edge. Push 1.03 to 1.055.
- **13** S3-10: 31.50, 4.00. Hard cut back, 2-frame edge. Push 1.14 to 1.24 (2.0%/s), x never under 12% (the
  art's left-edge strip). Held breath 33.25.
- **14** S3-11: 35.50, 2.00. Soft cut 6 fr. Blanket 35.75, catch 36.05.
- **15** S3-12: 37.50, 4.00. Dissolve. Pull back 1.10 to 1.00 to 41.5. Scooter 38.9.

18 changes in 41.5 s (one per 2.31 s: the two extra flashback cuts, Sourabh's call); mid-blend 13.9%.
v1 is still reproducible: `build_slideshow_v1.py` now reads `audio/S3/timing-v1.json` and `S3-FINAL-v1.wav`.

## v1d (2026-11-17): no memory line (CURRENT)

`S3-slideshow-v1d.mp4` (+ 30 fps), 40.00 s, builder `build_slideshow_v1d.py`, numbers `timing-shots-v1d.json`.
Picture and timing = v1 (the v1 section above), except S3-10: push 1.14 to 1.22, x never under 12% (the art's
left-edge strip). Audio: `audio/S3/S3-FINAL.wav` from mix_s3.py with FLASHBACK = False and no memory line; it equals
v1's mix except 29.5 to 32.8 s (the line removed; the rain unchanged, no dip). The v1c flashback is dropped.

## v2 (2026-11-17): 3B option A, 45.6 s (CURRENT)

`S3-slideshow-v2.mp4` (+ 30 fps), builder `build_slideshow_v2.py`, `timing-shots-v2.json`, report `REPORT-v2.md`.
Shots 1 to 3 as v1. 3B: S3-03 8.00 (dissolve), S3-03c 10.00 (soft 8 fr), S3-04 14.00 (soft 6 fr), S3-05 15.76
(4 fr on the knock 15.85, glow layer dies 17.6). After 3B every v1d time + 5.6: S3-06 19.6, S3-07 22.6 (swaps 26.20,
27.45), S3-08 29.1 (smile 31.64), S3-09 34.1, S3-10 36.6, S3-11 39.6, S3-12 41.6 to 45.6.
