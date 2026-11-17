# N2 (S1 > S2 match cut, film 36.458): note from qa1 (Scene 1) to qa23 (Scene 2)

The S1 side is unchanged in v12 and needs nothing: shot 15 (S1-08c4q) pushes in at ONE steady log-zoom rate to the
very cut, `build_motion_v10.py`: zoom 1.00 at 32.50 to Z_CUT 1.24 at the cut 36.42 (Scene 1 clock), so
RATE = ln(1.24) / 3.92 = **0.0549 per second (about 5.5% a second, zooming IN)**. Last S1 frame: f874 at 24 fps
(36.417), f1092 at 30 fps (36.400); box at the cut about `[4.68, 0, 80.65, 80.65]` (% of the plate, zoom 1.24 on CROWN 45, 27; REPORT-v10.md).

The QA problem is only Scene 2's side: S2 is nearly still for ~0.4 s after the cut before its pull-out starts, so the
motion stops dead on the cut. Fix on the S2 side: start the pull-out **on S2's frame 0**, already moving. A direct
reversal from +5.5%/s to a pull-out reads as a bump; what reads smoothest is S2 opening at a slow pull-out
(about 2-3% a second) that eases up to its own pull-out speed over ~0.5 s, never a hold at 0 speed. Keep S2's frame 0
framing exactly as it is (it is registered to S1's last framing, the hair match).

S1 v12 files: `anim/S1/S1-motion-v12.mp4` and `-30fps.mp4` (same length and same last frame as v11).
