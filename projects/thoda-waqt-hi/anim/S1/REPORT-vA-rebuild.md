# Thoda Waqt S1, version A: joins rebuilt from the research (2026-11-16)

This is the worker report for rebuilding version A to `docs/research/smooth-shot-changes-2026-11-16.md`, Part 3 (join by join).

- **Why:** the smoothing pass before it used long dissolves everywhere, light-space mixing and long pose swaps. That made 49% of the scene a double exposure, and every join got a brightness bump.
- **What was not touched:** nothing is committed, no frame is changed, and the audio and the version B files are as they were.

## Files

| What | File |
|---|---|
| New render | `S1-slideshow-vA.mp4` (24 fps, 952 frames, 39.67 s) |
| 30 fps copy | `S1-slideshow-vA-30fps.mp4` (1190 frames, same timing, for the phone comparison) |
| For comparison | `S1-slideshow-vA-long-dissolves.mp4` (the long-dissolve render) |
| Build | `build_slideshow_vA.py`, rewritten. Run `--fps 30 --out NAME` for other frame rates; times are written in 24 fps frames. |
| Data | `timing-shots-vA.json`: joins with kind and reason, metrics, eye trace, the fall hook. Numbers also in `S1-TIMING-vA.md`. |

`watch.html` now shows:
1. the new version A on top, with a link to the 30 fps copy;
2. "version A with long dissolves" below it;
3. v2.

"Before smoothing" was removed to keep the page short. `S1-slideshow-vA-prev.mp4` is still on disk.

`REPORT-vA-smooth.md` is marked as superseded.

## What changed

### Mixing

Plain sRGB.

### Joins

| Join | Kind | Length | Span | Why |
|---|---|---|---|---|
| 2.0 | soft cut | 0.30 s | 1.85 to 2.15 | her line runs across it |
| 3.80 | soft cut | 0.30 s | 3.65 to 3.95 | his face fully in at 3.95, on 'Bhool jao' (3.872) |
| 6.35 | registered | 8 fr | 6.18 to 6.52 | two drawings of his face: eyes on eyes, place and size; in before his line (6.708) |
| 9.7 | soft cut | 0.30 s | 9.55 to 9.85 | his last words carry it |
| 11.1 | soft cut | 0.30 s | 10.95 to 11.25 | back to the shot 3 setup; in before 'Kaha tha to?' (11.42) |
| 12.9 | registered | 6 fr | 12.78 to 13.03 | cut-in to his eyes; in before 'Ab' (13.22) |
| 17.1 | dissolve | 0.45 s | 16.88 to 17.33 | his eyes, then what he loses; in before her first step (17.47) |
| 18.51 | soft cut | 0.30 s | 18.36 to 18.66 | 0.5 s clear of the boot swap (19.16) |
| 20.15 | soft cut | 0.30 s | 20.00 to 20.30 | in before the drip (20.48) |
| 21.95 | soft cut | 0.30 s | 21.80 to 22.10 | 0.5 s after shot 10's swap, 0.5 s before shot 11's |
| 23.56 | registered | 6 fr | 23.44 to 23.69 | pull-out to the full figure; head on head |
| 24.445 | impact | 0.25 s | 24.32 to 24.57 | complete on the knee splash; kept |
| 29.0 | dissolve | 1.00 s | 28.50 to 29.50 | a time jump: top view, then his hands; kept |
| 32.4 | soft cut | 0.50 s | 32.15 to 32.65 | the grip settles first |

Two joins moved away from the times Part 3 gives:

- **The 23.4 join is at 23.56.** Shot 11's swap starts at 22.6 (as Part 3 says) and ends at 22.93. A 6-frame join at 23.4 would sit only 0.34 s after it, so I moved the join to keep the 0.5 s gap.
- **The 18.6 join is at 18.51.** This keeps it 0.5 s clear of the boot swap.

### The last shot (S1-08b to S1-08c)

- The push now runs from 1.18 to 1.35 (it started at 1.12).
- It eases out to land on the match frame at 34.17.
- The match frame comes in over 8 frames and holds to the cut at 34.67, then through the music ring-out.

### Pose swaps

All are 8 frames, and none sits within 0.5 s of a join. The build checks this and refuses to render if one does.

| Shot | Swap | When |
|---|---|---|
| 4 | c to d | 8.70 |
| 6 | a to b | centred on the shrug, 12.02 |
| 7 | a to b | 14.50 |
| 8 | dropped | holds S1-05ta; the umbrella slide is a later layer |
| 9 | the boot | 19.16 to 19.50 |
| 10 | b to c | 20.97 to 21.30, ending on 'her gone' (21.32) instead of being centred on it, so the 21.95 join stays 0.5 s clear |
| 11 | a to b | from 22.60 |
| 12 | the fall | 23.99 to 24.32 (exempt: it is the action itself) |
| 14 | the grip | 31.10 to 31.43 |
| 15 | to the match frame | 33.84 to 34.17 |

### Kept from the smoothing pass

- Every camera moves at one steady speed through its joins: no stop, no restart.
- The only eases are the scene's first 0.6 s and the landing on the match frame.
- Every shot pushes in.
- Eye-trace placement at all the other joins, now solved for the closest reachable screen points.

### Added: a cap on sideways drift

Sideways camera drift is capped at 3% of the frame per second, the research checklist's limit. Where the placement asked for more, the end of the shot at the less important join gives way.

## Scene numbers

| Number | Now | Before | Target |
|---|---|---|---|
| Picture changes | 23 (14 joins + 9 swaps) | | |
| Changes per second | 0.663 (one every 1.51 s) | | at most one per 2.5 s: **not met** |
| Share of the scene mid-blend | 23.5% | 49% | about 20% |
| Shortest clean stretch | 0.30 s (23.68 to 23.99, inside the fall) | | |
| Shortest clean stretch outside the fall | 0.50 s | | |

The fall's short stretch goes away when the in-betweens replace it.

Clean stretches under 1 s:

| From | To |
|---|---|
| 9.03 | 9.55 |
| 11.25 | 11.85 |
| 12.19 | 12.78 |
| 18.66 | 19.16 |
| 19.50 | 20.00 |
| 20.30 | 20.97 |
| 21.30 | 21.80 |
| 22.10 | 22.60 |
| 22.93 | 23.43 |
| 23.68 | 23.99 |
| 31.43 | 32.15 |
| 34.17 | 34.67 |

On the changes target, Part 3 itself says the next lever is dropping shot 9 or shot 11, not more softness. That is Sourabh's call.

## Placement across the joins

All values are in screen percent. "Jump" is the distance between where the eye is just before the join and just after it. "Built" is after the drift cap.

| Join | Kind | Jump before | Jump built |
|---|---|---|---|
| 2.0 | soft cut | 24.6 | 19.7 |
| 3.8 | soft cut | 11.7 | 1.8 |
| 6.35 | registered | 10.0 | **0.0** |
| 9.7 | soft cut | 39.1 | 24.0 |
| 11.1 | soft cut | 34.3 | 26.4 |
| 12.9 | registered | 23.9 | **6.3** |
| 17.1 | dissolve | 20.6 | 4.7 |
| 18.51 | soft cut | 8.5 | 0.0 |
| 20.15 | soft cut | 34.1 | 23.3 |
| 21.95 | soft cut | 44.2 | 31.9 |
| 23.56 | registered | 3.1 | **0.0** |
| 24.445 | impact | 35.5 | 29.1 |
| 29.0 | dissolve | 18.5 | 7.5 |
| 32.4 | soft cut | 27.1 | 18.6 |

- **6.35** also matches in size. The eye spacing is 16.3% of the frame on both sides: S1-02a at zoom 1.15 (eye spacing 14.2% of the plate), S1-03c at zoom 1.119 (14.6%). In the frame strip the two drawings mix as one face.
- **12.9** is a straight cut-in. The eyes are 3.8 times bigger, so only their midpoint is matched. Shot 6 pushes toward his eyes for this (zoom 1.08 to 1.18), and shot 7 starts at 1.10.
- **23.56:** the head is matched on the head. The head is half the size in the full figure.

Eye and head points used (plate percent, measured on the plates):

| Plate | Point |
|---|---|
| S1-02a | eyes at (39.6, 38.0) |
| S1-03c | eyes at (39.0, 30.4) |
| S1-04sb | eyes at (39.2, 36.4) |
| S1-04ea | eyes at (53.3, 53.4) |
| S1-06b | head at (39.3, 25.3) |
| S1-07a | head at (41.7, 22.7) |

## Brightness (plain sRGB)

This is the mid-blend brightness minus the average of the two ends, in levels out of 255. The target is within 2.

| Join | 2.0 | 3.8 | 6.35 | 9.7 | 11.1 | 12.9 | 17.1 | 18.51 | 20.15 | 21.95 | 23.56 | 24.445 | 29.0 | 32.4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Difference | 0.0 | +0.4 | -0.3 | +0.5 | +1.2 | +1.7 | +0.7 | -0.2 | -1.0 | +0.1 | +0.3 | +0.2 | +0.4 | +0.5 |

So there is no bump and no dip at any join.

The largest frame-to-frame brightness step is 4.1, at 12.88, inside the 6-frame cut-in to the eyes: the two shots differ by about 28% in brightness. Part 3 suggests grading such a plate darker rather than redrawing it; that is not done yet.

## Camera speed per shot

| Shot | Push (%/s) | Sideways drift (%/s) |
|---|---|---|
| 1 | 2.3 | 1.6 |
| 2 | 4.0 | 3.1 |
| 3 | 3.1 | 0.9 |
| 4 | 2.2 | 2.7 |
| 5 | 2.1 | 1.3 |
| 6 | 4.8 | 3.4 |
| 7 | 1.8 | 1.5 |
| 8 | 1.7 | 0.2 |
| 9 | 1.5 | 2.5 |
| 10 | 3.5 | 2.0 |
| 11 | 3.7 | 3.0 |
| 12 | 3.3 | 3.0 |
| 13 | 3.9 | 1.8 |
| 14 | 1.4 | 1.4 |
| 15 | 8.4 | 1.6 |

- **Shots 2 and 6** drift slightly over the 3% cap (3.1 and 3.4), because the edge of the plate stops the crop.
- **Shot 15** is the fastest move in the scene: 1.18 to 1.35 in 2.0 s, as Part 3 set it.
- **Shots 2 and 6** push faster than the research's 2 to 3.5%/s range.

## What was checked

- A 7-frame strip across every join, from just before it to just after. All read as clean soft cuts or dissolves:
  - 6.35 reads as one face;
  - 23.56 has the head on the head;
  - 12.9 is a cut-in on the eyes.
- The brightness curve of the whole film.
- The build's own checks: every shot pushes in, and no swap is near a join.
- Both renders: frame counts and durations.

## Still open

- **Changes per second:** one every 1.51 s, against a target of one per 2.5 s. Dropping shot 9 or shot 11 is Sourabh's call.
- **Face-to-hand joins** (9.7, 11.1, 20.15, 21.95) and the impact join still move the eye 23 to 32% of the screen. The plates leave no more crop room.
- **The 12.9 brightness step:** the eyes shot could be graded about 15 to 25% darker to soften it. Not done; frames stay as they are.
- **From Part 3, not in this job:**
  - a rain layer, and one small movement just after each join (a blink, a drip), before smoothness is judged again;
  - at 6.35, a blink at about 6.2 with the join on the blink (the motion step).
- **The fall hook:** when `anim/S1/fall/chart.json` exists (`{"frames": [{"file": "f01.png", "t": 23.6}, ...]}`, full-size drawings in the S1-07a camera), shot 12 shows those drawings held, with no crossfades, from the first time on. The join out of shot 12 must then be re-planned: he lands inside this camera, so the change to the top view becomes a slow dissolve while he is still, not the 0.25 s impact join. The build's docstring says this.
