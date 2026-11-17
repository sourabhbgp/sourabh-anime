# Brief: kitchen in-betweens, LOCKED plate (worker "klock", Opus). Never call the advisor. Do not commit.
Sourabh (21:27) rejected `anim/S6-S7/kitchen/kitchen-ib-preview.mp4`: the counter/cabinet he sits on bends and "comes
out" (see the cabinet bottom edge near his feet), and the environment shakes. Cause: every drawing (P1, IB-r1, IB-r2,
P2-reg, IB-b1, IB-b2, P3-reg) carries its own redrawn counter, cabinets, legs and room. Work in `anim/S6-S7/kitchen/ib/`
(build_ib.py, chart.json, out/, frames24/).
Fix by LOCKING: P1 (`kitchen/frames/P1.png`) is the one plate. In EVERY frame these come from P1's pixels, unchanged:
the whole room, the counter top and its front edge, all cabinets and drawers, the floor, the stove, the saucepan, his
legs and shorts below the counter top, her body below her shoulders (saree), her left hand on the counter. Only these
may change per drawing, inside ONE fixed soft mask (the union of where they move): his right arm and hand (+ his
torso/shoulders above the counter top only if they lean), her right (ladle) arm and the ladle, the potato, and the
faces' mouths (lip sync) / features. Where a drawing's upper body meets P1's locked lower body, align it to P1 (fit
position/scale per drawing on the torso) and feather inside the jacket, so no seam and no jump. The kadhai: P1's, with
the potato pinched out only where the hand is.
Prove it: the difference of every frame to P1 outside the mask must be 0. Make `kitchen/kitchen-lock-preview.mp4`
(same timing, v4 audio `audio/S6-S7/S6S7-v4-short.wav` 9.0-12.6) and a 12 fps sheet. Time box 25 min. Report in 2 lines.
Another worker (kgrid) tries a different method in parallel; do not touch `kitchen/grid/`.
