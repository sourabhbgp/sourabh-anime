# r14 shoes v2 (ART-R14-SHOES-V2-BRIEF.md), 2026-12-08: from scratch, no edit of b1/b2/b3r/b4

- Sequence sheet `raw/seq-A.png` (S2-04b + S3-01a as refs): level, gravity and shoes OK; its K3 had the foot fully
  off the floor, so it was NOT attached for K3 (words only).
- c1 = in-place Codex edit of S2-04b (school shoes out, sneaker pair in, the sheet's K1 as design ref), pasted back
  with `../r14/paste.py` (ECC affine, 0.89 px, 0 px changed outside the shoe box): the S2-04b > c1 dissolve registers.
- c2 = edit of c1 (`raw/c2-A`), then two same-chat fixes: plain denim (A had a paisley texture), legs about 50% wider
  (B's hem was 0.47 of the shoe length = skinny; C about 0.6 = regular straight-leg). Pasted on c1 with `paste2.py`
  (object-only diff mask, feathered, no box clip; homography 2.6 px under the object only, 0 px outside).
- c3 = edit of c2 (left heel up, toe on the tile where c2's toe was, knee forward), pasted on c2 (1.0 px); the door
  jamb the moved leg uncovers was drawn ~85 px off by Codex, so everything non-jeans in that area comes from c1
  (`fix_jamb.py`). Right foot and trolley pixel-identical to c2.
- Choices: trolley stays upright on its four spinner wheels in c3 (not tilted: a spinner rolls upright, and a tilt
  invites his "everything tilted" note). Light is S2-04b's warm sun (brief), not the old b-frames' cool tone.
- Open: trolley's right edge reaches ~99% of the width in c2/c3 (right-button zone; nothing to read there, push must
  stay centred or left). Build must upscale c1-c3 to -hd, replace b1/b2/b3r/b4 with c1 > c2 > c3, and drop legs_enter.
- Rejected r14 patches of b1/b2 moved to `art/r14/rejected/`. Codex weekly use after this job: 5.0%.
