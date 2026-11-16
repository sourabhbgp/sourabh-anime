# Scene 2 slideshow v7 (2026-11-17)

v6 with the rain-free frames and the door opening in drawn steps. Builder `build_slideshow_v7.py`, numbers in
`timing-shots-v7.json`.

- **New frames.** The art agent redrew 10 frames: S2-11a/b/c, 12b, 14a/b/c and 16a/b/c no longer show rain outside
  the window, and her door-edge hand is removed in 11b and 11c.
  - S2-10, 12a and 13a/b are unchanged, so S2-10's Real-ESRGAN plate is still valid.
  - S2-12a still registers inside the new S2-12b at the same box (0.967). No seam (`work/check7/eyes-seam.jpg`).
- **The door: hard swaps, no dissolve.** The sequence is 13a, then a1 (two thirds open) at 14.125, a2 (a thin strip)
  at 14.25, and 13b at 14.375. Each holds 3 frames at 24 fps (4 at 30), around the hinge 14.26 and before the bangle
  14.48. Checked frame by frame at 24 and 30 fps (`work/check7/door.jpg`, `door30.jpg`): there is no ghost door.
  - a1 and a2 are drawn on S2-13a (match 0.995, zero offset) with her 13b pose. Her arm leaves the door edge with the
    door's movement.
  - Both had a visible paste patch on the corridor ceiling. `work/fix_door_ceiling.py` replaced that strip with 13a's
    and 13b's own clean ceiling into `plates/S2-13a1-fix.png` and `-a2-fix.png`. The originals in board/work are
    untouched.
- **Count.** 15 changes, one every 2.05 s; the three door swaps are one movement. Mid-blend is 9.8%.
- **Unchanged from v6.** The match cut from Scene 1 v10 (`work/check7/match.jpg`, hair on hair) and the no-rain audio.
- **The join.** `S1S2-join.mp4` is rebuilt (v10's frames 731 to 874, then v7).
- **Checks.** No frozen stretch over 1 s and no black in all three files. Stills across every shot are in
  `work/check7/shots.jpg`.
