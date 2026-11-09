# Scene 5 walk fix (FINAL5 -> film-FINAL5-walk.mp4)

Picture only. Audio is FINAL5's stream copied (packet md5 identical). 4979 frames, 1080x1920, 30 fps, same timestamps.
Scripts: build/fix-walk/ (footfalls.py, fit_colour.py, fit_paths.py, make_walk.py, assemble.py, checks.py).

## Replaced frames
- A: 2627..2736 (87.567..91.233 s) -> render/fix-walk/walk-f2627-2736.mp4 (110 frames)
- B: 2883..2921 (96.100..97.367 s) -> render/fix-walk/walk-f2883-2921.mp4 (39 frames)
- Re-encoded but unchanged: the rest of the GOPs 2588..2926 (min 45.9 dB, mean 54.8 dB vs FINAL5). Everything else is bit-exact.

## Footfalls -> picture
Footfall times are from the S4S5v10 cue sheet, checked against FINAL5's own audio with a matched filter on the real step sounds.

| Footfall (FINAL5 s) | Frame | Picture beat | Fastest settle (frame) |
|---|---|---|---|
| 87.062 | 2612 | N5-01 hall wide, unchanged (he is far away in the doorway, so no bob) | - |
| 87.702 | 2631 | FEET: hard cut at 2627 to a tight crop on his feet (N5-02); the image drops 16 px and the foot lands | 2630.5 |
| 88.340 | 2650 | N5-02 on him: 9 px settle; push in, step 1 | 2650.5 |
| 88.984 | 2670 | N5-02: settle; push in, step 2 (850 -> 740 px wide over the shot) | 2669.5 |
| 89.622 | 2689 | N5-03 (cut at 2686, as before): 8 px settle while the camera pans with him | 2688.5 |
| 90.267 | 2708 | N5-03: half settle (4 px) as his shoe clears; bob is gone by 2718, door holds still | 2707.5 |
| 96.173 | 2885 | N5-08 (after the N5-07 dissolve): 8 px settle; push in, step 1 | 2884.5 |
| 96.817 | 2905 | N5-08: settle; push in, step 2 (832 -> 760), then the dip to black as before | 2904.5 |
