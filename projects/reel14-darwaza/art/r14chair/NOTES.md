# r14 chair shot S4-03r, redrawn from scratch (ART-R14-CHAIR-BRIEF.md), 2026-12-08

Method (hand-action: one plate, only the limb changes):
1. `raw/plate.png`: the S4-03 room with Mummy removed (Codex edit of S4-03c; the output has no person, so none of
   the old faults came along as a reference).
2. Fresh key, refs = that plate + `board/frames/S0-mummy48.png` only (`jobs-key.json`, 3 variants, C picked). It came
   out wider than the old MCU, so C was cropped 1.25x (photo kept fully in frame) and redrawn sharp (`jobs-keyR.json`) = `K.png`.
3. Every move = a Codex in-place edit of K changing only her right arm (`jobs-edits*.json`); faces = in-place edits
   changing only eyes, brows and mouth.
4. `comp.py`: ECC affine registration to K (max shift 0.2 to 0.9 px), then:
   - `plate0.png` = K + the d5 edit (right arm out of frame): one armless plate, so the saree and braid never redraw;
   - each arm = only its skin + gold bangle + its own ink outline (`arm2`), pasted on plate0;
   - faces = eyes+brows box and mouth box, feathered, the phone hand masked out; the tear = a thin strip from rltA.
   Checked: 0 px changed outside the masks; the phone hand is pixel-identical in c1 to d4 (w has the right hand over it);
   the room (x>600) is pixel-identical in c1 to d4.

| id | source | what |
|---|---|---|
| S4-03r-w | a-w2 | worried, both hands at the phone |
| S4-03r-c1..c3 | c1cB, c2, c3 | hand to chest (wrist path 379,966 > 191,1158 > 195,1113 > 170,1163 > 149,1237) |
| S4-03r-c4 | K | hand on chest, worried |
| S4-03r-rl | rlB | relief, light wet shine, small closed smile |
| S4-03r-rlt | rlB + tear(rltA) | rl + one thin tear line |
| S4-03r-d1..d4 | d1, dmB, d2, d3 (+ rlt face) | hand down to her lap |

Build suggestion: w held; c1-c4 on threes (0.4 s); features dissolve c4 > rl (8 frames), rl > rlt (tear in over
about 1.5 s); d1-d4 on threes (0.4 s) and hold d4 into the flare. No mouths: she only listens in this shot (no lip
flap in build_r8/r12 plate4_3); rl/rlt lips are closed.

Rejected or unused raw: key-A/B, keyR-B (same as A), w (w2 cleaner), c1 (fingers on her throat), c1bA/B (lower
than c2), c1cA, dmA, d4/d5 (hand leaving frame; d5 used only as the armless plate), rlA, rltB.
Open: (1) framing is a little wider than old 03c (head about 87%), no ceiling or curtain rod at the top: the match
cut to S5-01 (being redrawn) should take this framing. (2) The end pose is the hand resting on her lap IN frame
(old d3 had it out of frame); if S5-01 needs it out of frame, d5 (armless) exists, but the d4 > d5 step would pop.
