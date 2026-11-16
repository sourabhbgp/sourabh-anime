# Thoda Waqt S2: slideshow v3 timing (current)

v3 = v2 with shot 1 rebuilt for the match cut (Round 3). Video `S2-slideshow-v3.mp4` (24 fps) and `-30fps`, audio
`S2-FINAL-R2-nomusic.wav`; builder `build_slideshow_v3.py`, numbers `timing-shots-v3.json`. Shots 2 to 7 as v2 below.

- **1** S2-10: frames 0 to 88, 0.00 s, 3.55 s. HARD match cut on his head outline (box 5.73, 5.46, 86.14 = zoom 1.161,
  registered on Scene 1 v6 at 34.67). Scene 1's creep in (0.74%/s, top-left anchor) continues to 1.2 s (zoom 1.171),
  eases through zero 1.2 to 2.4 s, then pulls back at about 5%/s to 1.07 at the soft cut. Her steps from 2.4.

# (previous) Thoda Waqt S2: slideshow v2 timing

Video: `S2-slideshow-v2.mp4` (24 fps, 738 frames, music proposal M1) and `-30fps`; `-M2`, `-M3` = the same picture with
the other music proposals. Builder `build_slideshow_v2.py`, numbers in `timing-shots-v2.json`. 13 changes (6 joins and
7 swaps), one every 2.37 s (a little over the 2.5 s guide: the head lift is a story beat); mid-blend 10.8%; shortest shot 1.64 s.

- **1** S2-10: frames 0 to 88, 0.00 s, 3.55 s. Hard match cut; still 0.4 s, then the pull back 1.20 to 1.00.
- **2** S2-11a, 11b, 11c: frames 82 to 204, 3.55 s, 4.81 s. Soft cut 6 fr; pull back 1.10 to 1.00; the door half open
  4.66 to 5.08 (10 fr); her line 5.70 to 7.51; no answer; HIS HEAD LIFTS 7.80 to 7.88 (2 fr), 11c held 0.36 s, then the
  cut on the action into his eyes.
- **3** S2-12a in 12b: frames 198 to 314, 8.36 s, 4.54 s. Cut on his turn into his eyes; one steady zoom out 3.00 to
  2.30 (5.5%/s), the eyes drifting up to 45%.
- **4** S2-13a, 13b: frames 306 to 365, 12.90 s, 2.16 s. Soft cut 8 fr; push 1.06 to 1.14; door fully open 14.06 to
  14.39 (8 fr).
- **5** S2-12b: frames 357 to 405, 15.06 s, 1.64 s. Soft cut 8 fr back to his face as her steps come; push 1.25 to
  1.30.
- **6** S2-14a, 14b, 14c: frames 397 to 553, 16.70 s, 6.22 s. Soft cut 8 fr, fully in on she_sits 16.87; push 1.06
  to 1.29; hand 19.26 to 19.43 (4 fr); fingers 20.14 to 20.30 (4 fr); holds through the swallow.
- **7** S2-16a, 16b, 16c: frames 547 to 738, 22.92 s, 7.84 s. As v1 (registered 6 fr join; lean 24.21 to 24.46 and
  24.83 to 25.00; push 1.00 to 1.16 to the end).

Eye trace (jump, % of frame): 3.55: 9.5; 8.36: 15.3; 12.90: 25.3; 15.06: 22.9; 16.70: 21.3; 22.92: 0.1.

# (previous) Thoda Waqt S2: slideshow v1 timing (Step 1: cut, camera, joins)

Video: `S2-slideshow-v1.mp4` (1080x1920, 24 fps, 738 frames, 30.76 s = `audio/S2/S2-FINAL-A.wav`); 30 fps copy
`S2-slideshow-v1-30fps.mp4`. Built by `build_slideshow_v1.py` (also writes `timing-shots-v1.json`). Times follow the
BEATS in `audio/S2/timing.json` (its old `cuts` list is not used). Step 1 only (Sourabh 2026-11-16): no lip sync, no
in-betweens, no motion design.

**Numbers:** 12 changes (5 joins + 7 pose swaps) = one per 2.56 s (limit 2.5). Mid-blend 10.6% (limit 20%). No frozen
stretch over 1 s, no black (freezedetect/blackdetect on all three files).

One line per shot: number, frames (24 fps, visible incl. joins), start (join centre), length, move.

- **1** S2-10: frames 0 to 88, 0.00 s, 3.55 s. HARD match cut from Scene 1 (box 7, 7, 83.3 = S1-08c4q at 1.019: hair
  outline within about 2% of the frame). Still 0.4 s, then the one deliberate pull back 1.20 to 1.00 (eases out of
  rest, about 3% a second at the join). Her steps from 2.40.
- **2** S2-11a, 11b, 11c: frames 82 to 204, 3.55 s, 4.81 s. Soft cut 6 fr (3.43 to 3.68), fully in before her steps
  stop (3.70). Pull back 1.10 to 1.00 (1.9%/s), the same direction as shot 1. a to b (door half open, Mother in the
  gap) 4.66 to 5.08 (10 fr) inside the hinge 4.52 to 5.30, after the latch 4.40. Her line 5.70 to 7.51 on b; no answer.
  b to c (head lifts) 8.00 to 8.08 (2 fr), into the cut on action.
- **3** S2-12a inside S2-12b: frames 198 to 314, 8.36 s, 4.54 s. Cut on action, 6 fr (8.24 to 8.49), on his turn
  8.36: his eyes. One zoom out, eyes to face (3.00 to 1.25 in S2-12b's frame), slow out of the eyes, steady, slowing
  to the cut; the held breath 10.36 is mid-move. S2-12a is pasted at native size on its registered box in S2-12b
  (43.04, 22.73, 34.98; match 0.989), so the sharp eyes become the face with no swap. No blink.
- **4** S2-13a, 13b: frames 306 to 398, 12.90 s, 3.40 s. Soft cut 8 fr (12.73 to 13.07); her face fully in at 13.07
  (her_face 12.96). Push 1.06 to 1.14 (1.9%/s) on her face. a to b (door fully open) 14.10 to 14.43 (8 fr) on the
  hinge 14.26, in before the bangle 14.48. Her first step 14.76.
- **5** S2-14a, 14b, 14c: frames 384 to 553, 16.30 s, 6.62 s. Dissolve 0.6 s (16.00 to 16.60): time, she crosses the
  room under her steps; seated and fully in before the bed creak 16.86. Push 1.06 to 1.29 (2.8%/s), landing on
  S2-16a's framing. Silence. a to b (her hand rises) 19.26 to 19.43 (4 fr); b to c (hand on his shoulder, his fingers
  let go) 20.14 to 20.30 (4 fr), done on 20.26. c holds through the swallow 22.71.
- **6** S2-16a, 16b, 16c: frames 547 to 738, 22.92 s, 7.84 s. Registered soft cut 6 fr (22.80 to 23.05): the same
  two-shot a little closer, heads on the same screen points (scale 0.78; his head and hers each about 4% off, as she
  sits closer in 16a). Push 1.00 to 1.16 (1.9%/s) that never stops. a to b (he gives way, temple on her shoulder)
  24.21 to 24.46 (6 fr), on head_to_shoulder; b to c (head on her shoulder, her hand on his head) 24.83 to 25.00
  (4 fr), before his first catch 25.11. c holds under the catches 25.11, 25.91 and her breath 26.66 to the end 30.76.
  Scene 3 dissolves from S2-16c.

**Eye trace at the joins** (subject screen %, out to in): 3.55: 9.5; 8.36: 15.9; 12.90: 18.1; 16.30: 6.7; 22.92: 0.1
(limit 25).

Not used (Sourabh): S2-15a, S2-15b, S2-16d, S2-16e.
