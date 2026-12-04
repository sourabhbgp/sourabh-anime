# r5 own check (BUILD-R5-BRIEF.md, 2026-12-05)

**Output: `video/r5/hook-s2-s3-r5b.mp4`**, 49.33 s (1480 frames, 1080x1920, 30 fps), audio = r4's mix unchanged
(`sound/r4/hook-s2-s3-r4.wav`: same clock, lines, score). Build `build_r5.py` (imports `video/r4/build_r4.py`,
untouched), check `check_r5.py`, sheets in `work/check-hook-s2-s3-r5b/` (camera.png, strips.jpg, safezone.png).
The first render (r5) failed the camera check (see Fix) and was deleted.

## Camera (scale per frame, logged from the build's actual crop boxes)
Every shot: one linear push across everything it is on screen, dissolve tails included. Speeds are in 1e-4 scale/frame.
| shot | frames | push | speed min..max | max frame-to-frame jump |
|---|---|---|---|---|
| H1 / H3 | 0-16 / 17-37 | 1.030 / 1.030 | 18.7 / 15.0 constant | 0.01 |
| H4 fall (KEPT, approved action) | 38-46 | 1.069 | 26..147 accelerating | |
| H5 thud (KEPT, approved: jolt + Sourabh's pull-out 1.18 > 1.00) | 47-94 | 0.872 | -140..-14 | |
| H9f (one linear push to the bloom; r4's creep removed) | 95-222 | 1.040 | 3.1 | 0.01 |
| S2 A / 02a-b / 03a-b / 02c-d | 223-491 | 1.035 / 1.040 / 1.040 / 1.039 | 6.8 / 5.0 / 10.5 / 4.5 | 0.01 |
| jump (04b > b1 > b2 > b3, centred 0.47) | 471-708 | 1.040 | 1.6..1.7 | 0.01 |
| 01a, 02f, 02b-c, 03a, 03c-cu, 03b, 04f-g, 04c, 05a, 05b-cu/05c-cu | 709-1449 | 1.035-1.040 | 2.2..6.0 | 0.02 |
Scene 3 boxes move every edge at a fixed px/frame, so the scale speed drifts smoothly by ~8 % across a shot (scale =
1/width); no steps. Long shots move slowest (the jump 7.9 s, 05 cu 5.9 s).

## Transitions
Dissolves, all 21 frames (0.7 s), per-frame diffs even (max/median 1.1-1.4; 04c > 05a 1.8 = the cab still rolling
away inside it): S2 > shoes 471, 04b > b1 576, 01a > 02f 780, 02f > 02b 840, 02c > 03a 900, 03a > 03c-cu 985 (starts ON
the slam), 03c-cu > 03b 1049 (03b past 50 % when her tease starts, 1060), 03b > 04f 1141, 04f > 04c 1181, 04c > 05a
1223 (05a full on "ungli"), 05a > 05b-cu 1273 (after "hataunga!"), 05b-cu > 05c-cu 1323 (features), to black 1429.
Hard cuts: hook action cuts 17, 38, 47 (THUD), 95; scene 2's approved r3 cuts 223, 283, 364, 403; b3 > 01a 709 (the
cab's sound cuts in). Same-framing action changes kept from r4: b1 > b2 (6 f), b2 > b3 (4 f), 02b > 02c touch (867).
Gone: both zoom-throughs and the pull-out, the medium 03c, the medium 05b, both catch frames.

## Checks
- Frames: no frozen frames, black only at the end (1448-1479); every cut a single step, every dissolve even (strips.jpg).
- Safe zone: no face in red; the side-lying sneaker toe in the right-button zone on b1/b2 as approved in r4.
- Loudness (MP4 after AAC): -14.1 LUFS, true peak -1.8 dBTP, LRA 10.5 LU (r4 mix unchanged).
- Length 49.33 s, video and audio 49.333 s.

## Fix made (one round)
- The plates are 1-3 px short of 9:16, so z 1.000 clamped: H1, H3, S2 02a and S2 03a stood still for 1-2 frames at
  their start. Those pushes now start at 1.002.

## Note
- Scene 2's hard cuts and the hook's fall/thud moves are kept because Sourabh approved them in r3. If he wants scene
  2's cuts as dissolves too, change them in `S2.SHOTS` with the same dissolve code.
