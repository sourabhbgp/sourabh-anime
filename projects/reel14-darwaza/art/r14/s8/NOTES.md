# r14 scene 8 shoe beat (ART-R14-S8-BRIEF.md), 2026-12-09

## Step 1: prop ref `S0-schoolshoes-old` (board/frames, needs_approval; konte S0-REF panel added, gates S8 + S10)
- Refs: `S2-04.png` (the shoe design), `S0-mummy68-lost.png` (her hand, sleeve, grey rubber slipper). `S0-shoes-dusty`
  (adult shoe shrunk) NOT attached.
- v1 (jobs-ref.json): pairs good; strip shoe 0.53x her hand, slipper 1.7x the shoe. FAIL.
- v2 (resume edit): shoe 1.33x hand, slipper 0.97x shoe. FAIL.
- v3 (fresh edit, shoe ON the palm, shoe ON the slipper): 0.87x hand. v4 (shrink the hand): 0.90x. The model rescales
  hand and shoe together; it will not draw a shoe longer than the hand.
- v5 = v2 with the lone strip shoe shrunk to 84% locally (plain uniform background, no contact, invisible fix), heel on
  the wrist crease. Measured: shoe 423 px, hand wrist crease to middle fingertip ~385 px = 1.10x; slipper 493 px =
  1.17x the shoe. Pairs (dusty / toes wiped) untouched from v2.
- Note for step 2: Codex draws hands too big next to small props: state the ratio AND an overlap landmark (fingertips
  end under the toe cap), and measure every frame.
- Sole: S2-04's shoe has a lug-tread rubber sole; the plan asks "thin flat sole". The ref keeps S2-04's design (cap toe,
  4 eyelets) with a LOW sole and low heel, so it matches scene 2 and still reads child.

## Step 2: the 15 drawings + 2 mouths (after his yes on the ref, 2026-12-09 00:32)
Plates (keys first, each the shot's ONE locked plate; every other drawing an in-place Codex edit of it, registered
(ECC affine, max shift < 1 px) and pasted only inside its box with a diff mask: 0 px changed outside the boxes):
- Shot 1 plate `S8-01b` = k1B2 (k1B redrawn so the shoes hang steeply: hooked by the heels, toes fall). Moves m1A,
  m1i1, m1i2. The edits redrew the lid a shade lighter: the plain paste showed the mask as a pale ghost, so shot 1 uses
  `paste_tone.py` (smooth tone field fitted on unchanged pixels, calm < 12) and a box from x 140 (a narrower box left
  pieces of the plate's hanging shoes).
- Shot 2 plate `S8-02a` = k2A2 (k2A fixed: pallu off the near LEFT shoulder, laces tied, second shoe moved up out of the
  bottom 20 %). First rub edits rotated the shoe ~20 deg (wobble): redone with "the shoe is a LOCKED object" -> v2a.
  Key C from rub pose B (fist at the heel) so the toe goes clean while the fist is on it (A -> blink -> C). The
  shot-2 bump read purple: bump-only edits pasted in a small box on every shot-2 frame (red, as S8-04).
- Shot 3 plate `S8-03c` = k3C (S2-04 camera, dusk, toes wiped, slipper + hem at the corner). Moves m3a, m3b (near heel
  a finger out of parallel), m3n (fingertip on the heel), m3d.
- Gate `S8-04` = k042 (edit of the old S8-04 camera from S0-mummy68-lost; eyes moved level-down past the boys; bump red).
  Mouths pasted in the mouth box only; the first 'o' was pursed and pink (a kiss): redrawn as a soft open oval.
Scale (px, measured on the frames): S8-01b shoe 340 vs hand wrist crease to middle fingertip (straightened) ~310 =
1.10x. S8-02 shoe ~212 vs hand ~200 (fist width 110 x 1.85; the hand is inside the shoe) = ~1.05x. S8-03a far shoe
~380 vs her hand ~368 (foreshortened) = ~1.03x; slipper 520 px vs near shoe 405 px = 1.28x but the slipper is nearer
the camera, so at the same depth it is about 1.15 to 1.2x.
- finish14's note (C's irises point picture right): at full size and phone size they already sat on the picture-LEFT
  side of the whites; still made one eyes-only edit (wider, brighter, irises clearly left, level) pasted in the eye box
  (y 615-700, x 470-665) on the bump-fixed C, then the blink pasted in the same box on that C.
- Superseded, not in konte (left in board/frames as Unplaced; the r14d build may still read them): S8-01i, S8-02,
  S8-02-th, S8-03i.
