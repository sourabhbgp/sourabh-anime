# r14 shoes v3 (ART-R14-SHOES-V3-BRIEF.md), 2026-12-08: true size, measured

- Gate measured by `measure.py` (shoe mask, laces removed, extent along the sole line): S2-04b school shoe 366 px;
  c1 sneaker 584 px = **1.60x** (top edge of 1.45-1.60). Draws: c1-A 1.71, c1-B 1.60 (kept), retries A2 1.42, B2 1.39
  (Codex overshoots any "x percent smaller" edit; a size guide image `guide-c1.png` with outlines worked for placement).
- c1 = in-place edit of S2-04b (refs S2-04b, guide, S3-01a sneaker), pasted with `../r14/paste.py` (affine 0.45 px,
  0 px changed outside the shoe box). Pair now side-on (toes left to the doorway) so the length reads true.
- c2 = edit of c1: he stands in them, seen from his left side; at true scale the frame shows floor to knee. Legs came
  out skinny twice; two same-chat widen edits gave near-leg hem about 260 px = 0.45 of the shoe (Codex resists more).
  Far sneaker fix (was 10% short): now 490 px vs c1 460 (+6%), toe 45 px left. Near sneaker 585 = c1. Pasted with
  `../r14v2/paste2.py` (homography 1.8 px under the object only, 0 px outside).
- c3 = edit of c2: near (left) heel up about 120 px, toe box flat on the tile, shin leaning to the door; `paste_jeans.py`
  (all denim from the edit, no old leg edge left), `fix_door.py` (door between the legs from c1: Codex drew it ~30 px
  right). Trolley left part revealed between the legs is Codex's (consistent with c2's hidden part).
- `denim_smooth.py`: faint printed rosette pattern in the jeans (c2, c3) smoothed with a bilateral filter on denim only;
  a trace remains in deep shadow (visible only brightened).
- Open: trolley right edge about 96% of the width in c2/c3 (right-button zone). Build must upscale c1-c3 to -hd.
- Codex weekly use after this job: 6.0%.
