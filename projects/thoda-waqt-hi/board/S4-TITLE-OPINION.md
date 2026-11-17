# S4 title: director's opinion (dirt, 2026-11-17)

**Verdict: B toned down.** Keep B's choices (Eczar, centred, one rule, English under it), but as it stands B is too much.
**Why:** (1) The bloom in the window is the scene's whole point (months passed, he healed). B's Hindi line is about 80% of the frame width and sits right on the window, and the band shade and 10% dim grey out the pink, so the text becomes the hero instead of the tree. (2) Tone: the gold glow and the 700 weight read as a festival or YouTube chapter card. This is the only title in a quiet film, so it should feel like a breath, not an announcement. (3) Phone: B is far more than readable. Text half this size is still clear at phone size, and v2 failed for being thin and low, not for being small.
**Exact changes to B (make_title_v3.py "B"):**
- Line 1 size s1 170 to 125 (74%, about 60 to 65% of the frame width); weight w1 700 to 600.
- Block centre CY 960 to 1010, so the top two thirds of the window (the densest bloom) stay clean above the text.
- English stays large: about 60 px (r2 0.45 to 0.48), w2 600, tracking 0.16em, opacity 0.97. Do not shrink it with line 1.
- Glow: warm white (255, 225, 190) instead of gold, radius 24 to 16, strength 0.38 to 0.15.
- Band shade k 0.55 to 0.30, hh 330 to 260; frame dim 0.10 to 0.04. Shadow stays (0.55, 10): it carries the contrast.
- Rule ornw 300 to 220 so it fits the smaller line. Timing stays as planned (fade, blur and rise, 1.8 s fully readable).
**Check:** at phone size the pink bloom should still read first, and the title second, within half a second.
