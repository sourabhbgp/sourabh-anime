# r14 shoes (ART-R14-SHOES-BRIEF.md), 2026-12-08

- His frame: r13 0:16 = frames ~483-491, the `legs_enter` slide (video/r12/build_r12.py jump12, used unchanged by r13):
  b2's diff mask (leg + trolley + the redrawn upright shoe) slides down from the top OVER b1's own upright shoe, so the
  same sneaker shows twice (the "two soles") and the trolley floats in mid-air. That is the build, not a drawing; the
  redraw cannot remove it. Splice fix: drop legs_enter, hard cut (or 0.2 s dissolve) b1 > b2 as in r8.
- Drawing faults fixed (key = b2, Codex in-place edit `raw/b2-keyA.png`; b1 from the key): upright sneaker foot
  inside (collar hugs the ankle, thin sock band, hem on the collar), laces criss-crossed + bow, no lace to the floor;
  lying sneaker criss-crossed + bow (b1's lying sneaker = b2's pixels, so b1 > b2 does not pop).
- Registration: ECC affine max shift 0.42 px (b2), 0.69 px (b1); 0 pixels changed outside the shoe boxes.
- b3r, b4 unchanged: one sole, hem on the collar, laces tied; no lace fault. Trolley in b2 already whole at the
  bottom (two wheel pairs on the floor, straight body); its top stays cut by the locked camera (showing more would
  move the camera or shrink the shoes).
- Pasted with `paste.py`; originals in `orig/`; rejected variants `raw/b2-keyB.png`, `raw/b1-B.png` (broken sole line).
