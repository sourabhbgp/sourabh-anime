# Thoda Waqt S1: slideshow version A timing (round 2: his two notes on vA)

Video: `S1-slideshow-vA.mp4` (1080x1920, 24 fps, 39.67 s = the final audio; scene cut 34.67 s, last frame held under the music ring-out).

End trim (2026-11-16, `ANIM-BRIEF-S1-END-TRIM.md`, his "cut the last 2 seconds"): the scene ends at 34.67 (was 36.67). Nothing redrawn. The last push now runs 31.95 to 34.17 (2.2 s, was 3.2 s; 1.45 times the old speed) because the join into it moved 1 s earlier (33.4 to 32.4, shot 14 one second shorter; its grip is done at 31.77, before the dissolve). The audio is the new final (his held-in cry louder, a second small catch at 33.6 on the bowed head). Built by `build_slideshow_vA.py` (also writes `timing-shots-vA.json`). Briefs: `ANIM-BRIEF-S1-VERSION-A.md`, then `ANIM-BRIEF-S1-VERSION-A2.md`. v2 files kept for comparison.

Round 2 (A2) changes:

- **Shot 5** holds ONE plate, S1-03ha (hand hanging), for the whole shot under its slow push. The a to b hand lift is dropped. A barely visible tremble may be added in the motion step.
- **The fall lands on its sound.** Shot 12 (knees give) now ends at the join 24.445: a to b is a quick 8 frame dissolve (23.92 to 24.25, around knees_give 24.17), b holds a beat, then a SHORT 0.25 s dissolve (24.32 to 24.57) into the top view S1-07t, fully in on the knee splash 24.57. The audio is unchanged. S1-07t runs from 24.445 to the join at 29.0 (4.56 s), its push 1.00 to 1.20 easing to a stop at 29.0.
- Checked: frame at 24.57 (and 24.58) shows him knelt, top view fully in; frames 23.5 to 24.6 go standing, knees softening, down; shot 5 frames 9.25 to 11.5 show no hand change.

Earlier vA changes (kept): shot 3 holds S1-02a only; the ending is four long shots (S1-07, S1-07t, S1-08g, S1-08r); S1-08a and S1-08da dropped.

## Rebuild of the joins (2026-11-16, `docs/research/smooth-shot-changes-2026-11-16.md` Part 3)

The smoothing pass before it (0.8 to 1.0 s dissolves everywhere, gamma 1.6 mixing, 14 to 16 frame swaps) made 49% of
the scene a double exposure; kept as `S1-slideshow-vA-long-dissolves.mp4`. 30 fps copy: `S1-slideshow-vA-30fps.mp4`.

**Scene numbers:** 23 changes (14 joins + 9 pose swaps) = 0.663 per second
(one every 1.51 s; research target at most one per 2.5 s: not met, the next lever is dropping a
shot, his call). Mid-blend share 23.5% (was 49%; target 20%). Shortest clean stretch
0.3 s (23.68 to 23.99, inside the fall, which the in-betweens replace);
outside the fall the shortest is 0.5 s (the 0.5 s clear rule). Clean stretches under 1 s: [[9.03, 9.55], [11.25, 11.85], [12.19, 12.78], [18.66, 19.16], [19.5, 20.0], [20.3, 20.97], [21.3, 21.8], [22.1, 22.6], [22.93, 23.43], [23.68, 23.99], [31.43, 32.15], [34.17, 34.67]].

| Join | Kind | Length s | Span | Why |
|---|---|---|---|---|
| 2.0 | soft | 0.30 | 1.85 to 2.15 | her line runs across it |
| 3.8 | soft | 0.30 | 3.65 to 3.95 | his face fully in at 3.95 on 'Bhool jao' (3.872) |
| 6.35 | registered | 0.33 | 6.183 to 6.517 | two drawings of his face: eyes on eyes, place and size; in before his line 6.708 |
| 9.7 | soft | 0.30 | 9.55 to 9.85 | his last words carry it |
| 11.1 | soft | 0.30 | 10.95 to 11.25 | back to the shot-3 setup; in before 'Kaha tha to?' 11.42 |
| 12.9 | registered | 0.25 | 12.775 to 13.025 | cut-in to his eyes: eye midpoint on the same screen point; in before 'Ab' 13.22 |
| 17.1 | meaning | 0.45 | 16.875 to 17.325 | his eyes, then what he loses; in before her first step 17.47 |
| 18.51 | soft | 0.30 | 18.36 to 18.66 | 0.5 s clear of the boot swap (19.16) |
| 20.15 | soft | 0.30 | 20.0 to 20.3 | in before the drip 20.48 |
| 21.95 | soft | 0.30 | 21.8 to 22.1 | 0.5 s after shot 10's swap, 0.5 s before shot 11's (22.6) |
| 23.56 | registered | 0.25 | 23.435 to 23.685 | pull-out to the full figure: his head on the same screen point |
| 24.445 | impact | 0.25 | 24.32 to 24.57 | complete on the knee splash 24.57 |
| 29.0 | meaning | 1.00 | 28.5 to 29.5 | time: the top view hold, then his hands |
| 32.4 | soft | 0.50 | 32.15 to 32.65 | 32.15 to 32.65, the grip settled first |

**Placement** (subject screen %; jump = distance between where the eye is just before and just after; "built" after
the drift cap of 3% of the frame per second):

| Join | Kind | Jump before | Jump built | Out (x, y) | In (x, y) |
|---|---|---|---|---|---|
| 2.0 | soft | 24.6 | 19.7 | (21.0, 49.6) | (29.5, 31.8) |
| 3.8 | soft | 11.7 | 1.8 | (34.6, 33.6) | (36.3, 34.3) |
| 6.35 | registered | 10.0 | 0.0 | (37.7, 31.4) | (37.7, 31.4) |
| 9.7 | soft | 39.1 | 24.0 | (24.5, 36.0) | (21.2, 59.7) |
| 11.1 | soft | 34.3 | 26.4 | (21.9, 58.4) | (40.2, 39.3) |
| 12.9 | registered | 23.9 | 6.3 | (46.3, 43.0) | (48.6, 48.7) |
| 17.1 | meaning | 20.6 | 4.7 | (44.9, 55.6) | (40.2, 55.6) |
| 18.51 | soft | 8.5 | 0.0 | (39.9, 55.3) | (39.9, 55.3) |
| 20.15 | soft | 34.1 | 23.3 | (43.3, 43.6) | (26.5, 59.7) |
| 21.95 | soft | 44.2 | 31.9 | (28.3, 57.0) | (35.3, 25.8) |
| 23.56 | registered | 3.1 | 0.0 | (41.2, 21.1) | (41.2, 21.1) |
| 24.445 | impact | 35.5 | 29.1 | (36.5, 26.4) | (34.6, 55.5) |
| 29.0 | meaning | 18.5 | 7.5 | (41.6, 62.7) | (49.1, 62.7) |
| 32.4 | soft | 27.1 | 18.6 | (51.4, 55.2) | (51.4, 36.6) |

6.35 is registered in size too (eye spacing 16.3% of the frame on both sides: S1-02a at 1.15, S1-03c at 1.119).
12.9 is a cut-in (eyes 3.8 times bigger): the eye midpoint is within 6.3%. Face to hand joins stay 23 to 32%: the
plates leave no more crop room.

**Mixing:** plain sRGB. Mid-blend brightness minus the average of the two ends, per join: within -1.0 to +1.7 levels
(target 2). Largest frame-to-frame step 4.1 (12.88, inside the 6 frame cut-in to the eyes: the two shots differ by
about 28% in brightness).

**Camera:** steady through every join (moving to moving); ease only at the first 0.6 s and onto the match frame.
Push %/s / drift %/s per shot: 1: 2.3/1.6, 2: 4.0/3.1, 3: 3.1/0.9, 4: 2.2/2.7, 5: 2.1/1.3, 6: 4.8/3.4, 7: 1.8/1.5, 8: 1.7/0.2, 9: 1.5/2.5, 10: 3.5/2.0, 11: 3.7/3.0, 12: 3.3/3.0, 13: 3.9/1.8, 14: 1.4/1.4, 15: 8.4/1.6. Shots 2 and 6 drift 3.1 and 3.4 (the plate edge stops the cap); the last push
is 8.4%/s (1.18 to 1.35 in 2.0 s, as Part 3 set it).

**Pose swaps:** 8 frames, none within 0.5 s of a join (checked in the build); shot 8's dropped (holds S1-05ta); shot
10's ends on 'her gone' 21.32; shot 11's starts 22.60. The fall's own swap (23.99 to 24.32) is the action, exempt.

**Fall hook:** `fall/chart.json` (frames with times) makes shot 12 show the held in-between drawings; then re-plan the
join out of shot 12 (see the build's docstring).

**The fall (S1-07c, 2026-11-16):** one new frame, `s1-recut/frames/S1-07c.png` (knees halfway to the road). a to b 23.83 to 24.17 (8 fr), b to c from 24.35 (3 fr), then a cut on action into the top view: 4 frames, 24.40 to 24.57, fully in on the splash; his body lands on the same screen spot (jump 1.3%). anim/S1/fall/ frames are not used; the hook is removed. Now 24 changes (one every 1.44 s), mid-blend 23.4%. Before: `S1-slideshow-vA-before-fall.mp4`.

One line per shot: number, frames, join-centre start, length.

- **1** S1-00w: 0.00 s, 2.00 s. Wide. Slow push 1.00 to 1.05 (eases in at the very start only). Her line 1 starts at 0.35.
- **2** S1-01: 2.00 s, 1.80 s. Over her shoulder, push toward his face. Her line 1 ends 2.38 on this shot.
- **3** S1-02a: 3.80 s, 2.55 s. 'Bhool jao mujhe' 3.87 (fully in 3.95). ONE plate, S1-02a, held still under the slow push.
- **4** S1-03c, S1-03d: 6.35 s, 3.35 s. His line from 6.71. Comes in on S1-02a's eyes (registered, 8 fr). c to d at 8.70 (8 fr) on 'kabhi chhodkar'.
- **5** S1-03ha: 9.70 s, 1.40 s. His line's last words run over it. ONE plate, S1-03ha (hand hanging), clean 9.85 to 10.95.
- **6** S1-04sa, S1-04sb: 11.10 s, 1.80 s. 'Kaha tha to?' 11.42. a to b centred on the shrug 12.02 (8 fr). The push heads for his eyes, so the cut-in at 12.9 lands eyes on eyes.
- **7** S1-04ea, S1-04en: 12.90 s, 4.20 s. 'Ab mann badal gaya' 13.22. One steady push. a to b at 14.50 after 'gaya' (8 fr).
- **8** S1-05ta: 17.10 s, 1.41 s. Her exit, dissolving in from his eyes (0.45 s). ONE plate, S1-05ta: the umbrella swap is dropped (the umbrella slide is a later layer).
- **9** S1-05ja, S1-05jb: 18.51 s, 1.64 s. Her boot breaks his reflection: a to b 19.16 to 19.50, half way at 19.33 (the step 19.27 sound leads).
- **10** S1-05pb, S1-05pc: 20.15 s, 1.80 s. The drip 20.48 on the shot fully in. b to c (the dark takes her, the hand closes) 20.97 to 21.30, done on 'her gone' 21.32.
- **11** S1-06a, S1-06b: 21.95 s, 1.61 s. His gaze follows, then drops: a to b from 22.60 (8 fr).
- **12** S1-07a, S1-07b, S1-07c: 23.56 s, 0.93 s. The fall (an action beat): comes in with his head matched (6 fr). a holds; a to b (knees give) 23.83 to 24.17 (8 fr, half way at 24.0); b to c (knees halfway to the road) from 24.35 (3 fr, fast); then a CUT ON ACTION into the top view: 4 frames, 24.40 to 24.57, fully in on the knee splash.
- **13** S1-07t: 24.49 s, 4.51 s. Top view, him knelt small in the wet lane, fully in on the splash 24.57. One steady push IN toward him that keeps moving through the join out.
- **14** S1-08ga, S1-08gb: 29.00 s, 3.40 s. Close on his hands on his thighs (the tear lands 30.37). The grip: ga to gb 31.10 to 31.43 (8 fr), after his cry starts 30.52; settled 0.7 s before the join.
- **15** S1-08b, S1-08c: 32.40 s, 2.27 s. The one final view: the board's push, now 1.18 to 1.35, to his bowed head, moving as it comes in and easing out to land at 34.17 as the drawn match frame c comes in (8 fr); c still to the cut 34.67 and held under the music ring-out to 39.67. His second small catch (33.6) is on this view.

Dropped (he can bring any back): S1-01f (her hand tightens on the umbrella); S1-03f (his half step (feet)); S1-06w (him alone, wide); S1-07i1 (knee impact insert); S1-08i2 (the drop in the puddle); S1-08a (kneel medium close (vA: the four ending shots are long enough without it)); S1-08da (chin close-up for the first tear (vA: the tear lands on the hands close-up instead)).
Plates not used: S1-03hb (shot 5 hand lifted (A2: no hand movement, holds ha)); S1-02b (shot 3 eyes and brows plate (vA holds a)); S1-02c (shot 3 mouth and shoulders plate (vA holds a)); S1-04sc (shot 6 settle after the shrug); S1-05pa (shot 10 first plate (her nearer)).

Open: S1-08ga and S1-08gb already have the tear drop painted on the right hand, so it is visible from 29.5, before the 30.37 tear layer would land. The drop layer needs the drop painted out of ga/gb (or the layer starts from the painted drop).
