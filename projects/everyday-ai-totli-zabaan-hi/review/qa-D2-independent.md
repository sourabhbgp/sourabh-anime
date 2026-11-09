# Independent QA: render/s1-s5-D2.mp4, re-check against qa-D1-independent.md (2026-11-05)

Scope: the nine D1 majors and any new fault from the fixes, film 49.00 to 111.00. Frames decoded fresh from D2 (frame number = film x 30). M7 (no tray in FEET) left alone: approved redraw. Sound is measured, not heard. Not run: QuickTime playback.

## Verdict: PASS by the skill's rule, with 1 new major to fix before Sourabh sees it

1 major (new), 5 minor (new or left over from a fix). All 8 D1 majors in scope are fixed, with minor residue on some; the 72.80 part of M1 became N1. No continuity break, no say-see change.

## MAJOR

| # | Time | Category | What is wrong | Exact fix |
|---|---|---|---|---|
| N1 | 72.67 to 72.97 (low point frame 2184, 72.80) | New, from the M1 fix | The C-B to C-C change is now a dark pulse. Mean luma goes 98, 74, 53, 36, 29, 36, 54, 75, 93 in 9 frames, inside the "one unbroken close", on a silent beat. Nothing else in the scene dips, so it reads as a flicker. The doubled face is still there at frame 2184, only darker. | Best: one edit of C-B with C-C's head position and only the pinching hand added, then a normal crossfade with the hand fading out. No art: drop the pulse for a slower, shallower dip, 18 frames to about 60%, so it reads as her eyes closing and not as a flicker. Keep the swallow at 73.00. |

## Minor

| # | Time | What is wrong | Exact fix |
|---|---|---|---|
| n1 | 81.50 to 81.85, 86.00 to 86.20 | Bindi and earring are single now, but two tear lines about 15 px apart and a pale second jawline show during the C-E to C-F and C-F to C-G fades (frames 2449 to 2453, 2583). Faint at phone size. | Warp the tear layer with its plate so the lines meet. Pin the jaw edge on C-F, or accept. |
| n2 | 90.03 to 90.17, 91.33 to 91.47 | Brows still double for 4 to 5 frames (frames 2703, 2742). Drawn differently, so they cannot register; this is the fallback already taken. Reads as a quick morph. | Accept, or a brow-box fade 2 frames shorter than the face fade. |
| n3 | 101.03 to 101.30 | N5-03: he now leaves by the pan. Only the front shoe and its reflection fade, at the frame edge (frames 3035 to 3038). Small. | Him 50 px further left would remove it, as the notes say. Accept for now. |
| n4 | 58.20 to 61.00 | N4-04: the hall is dark as asked, but the wedge is a soft orange blob ending on a hard line at the threshold, and the room floor below it is pale and washed. | Lower the blob to a floor-shaped wedge as in N4-05. Small. |
| n5 | 101.43; 104.20 | Two calls for his ear. The club stops at 101.43 (-29 to -44 dB in about 0.1 s), while his steps carry on, with no picture cause. The thud is now near voice level (-12.3 RMS against -11.4 for the word), 7 dB over the hard click above 300 Hz, and the plan wants it small enough that she need not wake. | A 0.3 s tail on the club. Thud down 2 to 3 dB if he finds it big. |

Also: whole film -16.3 LUFS against a target of -14, with only 1.4 dB of headroom to -1 dBTP. Not a fail; it is his call.

## D1 majors

| # | Result | Evidence |
|---|---|---|
| M1 doubled faces | FIXED at 74.60, 81.7, 86.1, 90.1, 91.3 (residue n1, n2). Warp left no distortion: faces, tear and mouths intact, mouth edges match D1. 72.80 replaced by N1. | Frames 2236 to 2240, 2449 to 2453, 2580 to 2586, 2701 to 2705, 2740 to 2746 |
| M2 doubled hand | FIXED. 3 frames, 58.80 to 58.87. | Frames 1764 to 1766 |
| M3 ghost exit | FIXED. Head gone by about 100.95, body by 101.10, taken out by the pan. Residue n3. | Frames 3019 to 3040 |
| M4 glass | FIXED. Clean steel inside at day and night, no wedge, no straight edge. Pocket ring fits its pocket. | Frames 1520, 1650, 1640 |
| M5 N5-08 lens | FIXED. Pocket dark and empty. | Frame 3315 |
| M6 N5-01 bag | FIXED. Handle at about y 1430, above the caption zone, at x about 190. The added floor rows hold: the seam is hard to find even with gamma lifted. | Frames 2925, 2940, 2960 |
| M8 hall | FIXED. N4-04 near black, N4-12 a step darker. Residue n4. | Frames 1790, 2880 |
| M9 sound | FIXED, by measures below. | |

## Measures

| | D1 | D2 |
|---|---|---|
| Scenes 1 and 2 | -17.1 | -15.1 |
| Scene 4 | -19.8 | -17.3 |
| Scene 5 | -36.5 | -27.1 |
| Whole film | -18.2 | -16.3 |
| True peak | -2.3 | -2.4 |
| Club over room (RMS) | 5 dB | 12 dB |
| Thud above 300 Hz, against click | -28.4, -24.4 | -15.8, -22.4 |
| Bed under the name | -56 | -46, no silence flagged at -45 |

Thud onset 104.20 on cut frame 3126. Clicks 59.00, 59.40, 59.75, 60.50 unchanged. Torch 105.20. Lowest 20 ms -50 dB, no drop over 22 dB in 20 ms.
Scripted: 1080x1920, 30 fps, 3330 frames, 111.00 s. flicker_scan 0, dropout_scan 0, no freeze. Black only in the designed dips (49.87, 96.93 to 97.20, 110.87). flicker_scan does not catch N1: it is a 9 frame pulse, not a 1 to 2 frame flash.
Mouths re-stripped on C-F and C-G after the warp: timing, closed states and shapes as D1.
