# Judge, waist up, round w3 (independent)

Inputs: `shots/w3-waist.png`, `w3-waistq34.png`, `w3-waistside.png`, `w3-waistback.png`, `w3-waist_pose_armup.png`,
`w3-waist_pose_wave.png`, `w3-waist_pose_across.png`, `hand-sheet.png`, `hand-sheet-sides.png`, `hand-phone.png`, with w1
files for comparison, and commit `0ea5560`, `notes/body.md`, `notes/hands.md`. Crops at 2x and 3x, phone size 360 px.
Coordinates are in the 1080x1920 frame. Numbers are pixel scans unless marked "by eye". Head and hair: 0 px changed
from w1. Rubric: the locked outfit in `brand/characters/lead/README.md` plus clean cel style.

Verdict: **overall 7, up from 6.5. Not ready for the hand-movement test: NO.** The gate is 8 and only cuffs and the back
collar reach it. This is a much better body: hands, sleeves, wrists, `across` and `wave` all jumped. But three new
problems sit on top, and two are the first things a viewer sees. All three are small jobs:
1. The two long chest folds read as slashes.
2. The crotch V reads as a black arrow.
3. The armup shoulder got worse.

## Corrections to my own w1 instructions

Two of the three regressions came from my notes, so the fault is mine and not the builder's.
- I asked for "one small soft-free V" at the crotch. Wrong: any mark there draws the eye. Delete it.
- I asked for "one long diagonal fold shape per side". Wrong size. Long and hard-edged is what makes the slash.
- I asked to lift the shoulder 2 to 3 cm. The armup step is now 42 px, about what a 2.4 cm lift gives at this scale. That
  link is my inference from the numbers, not traced in code.

## Scores

| Part | w1 | w3 | Note |
|---|---|---|---|
| Torso shape | 6.5 | 7.5 | Bell gone: about 4% wider at the hem, was 13%. Hem corners square |
| Tee fit and drape | 7 | 7.5 | Hangs straight, on brief |
| Tee folds | 6 | **5.5** | Regression: slashes, armpit window. Hem folds are good |
| Sleeves | 6 | 7.5 | Inner edge back, 1.47x the arm from the side, was 1.85x |
| Cuffs | 7.5 | 8 | Reads as a cuff in every view now |
| Collar, back | 8 | 8 | Band unchanged |
| Collar, side | 7 | 7.5 | Now curved; new dark wedge in q34 |
| Arms (shape) | 7 | 7 | Elbow tick helps; bent elbow is a round sausage |
| Wrists | 6 | 7.5 | Pinch and barbs gone, cutout joint gone; ink weight steps |
| Hand, his right | 6 | 7.5 | Rebuilt, clean, 7 poses; fist is a block from the thumb side |
| Hand, his left | 6 | 7.5 | Same; q34 cracks gone |
| Shorts top / waist | 7 | **6** | Regression: crotch arrow |
| Ink lines | 7 | 7.5 | Hand clumps gone; step at the wrist |
| Shading | 6 | 7 | Tones on target, back clean; slashes and window cost it |
| Overall appealing anime body | 6.5 | 7 | Good figure, marked by slashes and the arrow |
| **Body in pose** | 5 | 6.5 | armup **5** (was 6), wave 7.5, across 7.5 (was 3.5) |

## Regressions

**R1. Long diagonal folds read as slashes: YES.** Front and q34, and in `hand-phone.png`.
- Left runs about (284, 905) to (445, 1300), right about (830, 885) to (630, 1280), ends by eye.
- Near-constant width: left 29 to 35 px, right 30 to 38 px, for rows y 1000 to 1150. A cloth fold tapers fast; this does not.
- Nearly straight, with sharp ends, leaning in toward the belly as one big V.
- They start mid-chest from no tension point and are the strongest marks on the tee. At 360 px they stay 12 to 13 px wide.
- They read as two knife cuts, or a claw mark. They also do not respond to the arm: `wave` changes only 519 px of the
  chest, none of it the left fold.

**R2. Crotch arrow.** Black triangle 29 px wide at y 1802, apex at y 1838, x 526 to 554, dead centre, pointing down. Colour
(17, 17, 20) on (29, 29, 34). 8 px wide at phone size and visible in `hand-phone.png`. Delete it. This one is a public-facing
embarrassment if it ships.

**R3. armup shoulder is worse.** Top line, picture right:
- Tee rises to y 785 at x 812, then jumps to 743 at x 814: a **42 px vertical wall** (w1: 14 to 21 px).
- Hump to 729, down to a notch at 758 near x 928, up to the sleeve at 717. Notch depth 41 px from the sleeve, 29 from the hump.
- Mirrored on the left (786 to 740 between x 270 and 260; notch 756 at x 150).
- Reads as three lumps. Only `armup` shows it: `wave` is smooth.

**R4. Armpit "window".** Shadow ring with a lit hole inside, against the inner sleeve line. All three views:
- q34: 14 px run at y 1040, 3 px at y 1120, 32 px at y 1160.
- Side: 23, 4 and 29 px at y 1000, 1100, 1150.
- Front picture right: faint and ragged, x 821 to 872.
- Reads as a torn hole at q34 and is visible at phone size.

**R5. q34 collar wedge.** Dark gap beside the neck at the far side: 18 px at y 810, was 6 px in w1 (x 397 to 414). Probably
`collarWarpZ` opening the band. Front collar changed 673 px, so re-check against r6 numbers.

**Not a regression, small:** a thin waistband line shows under the hem on the shorts, and a soft mark on the back of the shorts
near (375, 1730, by eye). Both are minor.

## Confirmed fixed

- Tones: front lit 85.9, shadow 12.9, mid 1.2 (w1 96.6 / 0.8 / 2.6). On target.
- Back: 96.1% shadow, a clean rim of 6 to 14 px; the lit column is gone. Side stripe gone.
- Stray chest blob and spike: gone.
- Inner sleeve ink: back, 3 to 4 px, both sides.
- Sleeve width: side 187 against 127 px, 1.47x. Front about 154 against 122, 1.26x.
- Hem: torso 580 to 591 px, y 1280 to 1500. Left edge 248 at y 1400 to 236 at y 1642, then corner by y 1654.
- Side depth: 432, 401, 398, 408 px at y 1050, 1300, 1500, 1640 (w1 swung 397 to 434).
- `across`: hoop now 181 x 154 bbox (was 185 x 240); inside is dark (10, 15, 32); wing gone, edge peaks smoothly at 939;
  collar fully visible, 14416 px, same as rest.
- `wave`: V notch and dashed hairline gone, hand in frame.
- armup hem now lifts 35 px (1685 to 1650).
- Collar in profile: steps of 36, 32, 25, 17, 5 px per 30 px or less: a real curve.
- Wrist width 70, 68, 61, 60, 63, 62 px: no bulge. No crease in `across`.
- Hand ink: max run 7 px front, 9 back, 4 q34 (w1 13, 25, about 28).

## Hands

Five digits in all 7 poses on the sheets, palm and back, both hands (by eye at sheet scale). Left and right mirror correctly. Thumb
side accepted as correct: the rule applies fingers up, and hanging hands flip. `wave` (his left, fingers up, palm side) has the
thumb on picture left, correct. Relaxed curl is loose and natural. Palm crease and small knuckle marks add life without mud.

Weak:
1. Fist from the thumb side is a flat rounded slab with a straight lower edge, stacked like cards. hands.md admits it. This is the
   angle the front camera sees on a hanging arm, and `hand-phone.png` shows it as a block.
2. thumbsUp from the side: the thumb is a short stub (by eye).
3. Tiny ink ticks at bent joints show at 3x, not at 1x. Fine.
4. Waist frames still cut the fingers: 55 px of skin at y 1919 on each hand. Framing only, not marked down.

## Fix instructions, parts below 8

**Tee folds (5.5)**
1. Cut the slashes to about half length (200 px or less) and taper hard: thick near the armpit or shoulder, thin fast. Curve them.
   Start them at a tension point, end well apart, no V. Make the sides different: one strong, one small.
2. Remove the armpit window: one solid tapered shadow beside the inner sleeve line, no hole. Keep the hem folds.

**Shorts top / waist (6)**
1. Delete `shortsCrotchV`.
2. Soften the remaining crotch shape at (602 to 630, y 1840) and hide the waistband line under the hem.

**Body in pose (6.5)**
1. armup: make the tee top follow the shoulder lift with a gradient from about |x| 0.10 to 0.20, so there is no wall at x 814.
2. Fill the notch at x 928: overhang and sleeve must meet as one line. Check at 30, 60, 80 and 100 degrees, since the lift starts
   near 60; also check it does not pop in motion. Keep wave and across as they are.

**Shading (7)**
1. R1 and R4 fixes above are the whole job.
2. Keep the threshold and normals exactly as now; do not retune.

**Overall (7), torso (7.5), tee fit (7.5)**
1. Folds and crotch fixes lift these. 2. Give the torso one slight chest-to-waist line so it is less of a tube; do not bring back the bell.

**Sleeves (7.5)**
1. Add one small fold near the sleeve root so it is not a smooth tube. 2. Fix R4, which sits on the sleeve edge.

**Collar, side (7.5)**
1. Close the q34 wedge (18 px to 6 px or less). 2. Confirm the front band against r6 after that.

**Arms (7)**
1. Bent elbow: `wave` shows a round sausage end, lower contour 1289, 1304, 1309, 1308, 1300, 1278 from x 950 to 1050. Add a slight
   point to the elbow when bent; it is the rubber-limb risk once he moves.
2. Forearm in `wave` is 108 px at y 1100; check it does not swell when bent.

**Wrists (7.5)**
1. Ink weight steps at y 1685: forearm 8 to 9 px at y 1680, hand 4 px at y 1690, then 2 to 3. Fade forearm ink to hand ink over
   about 40 px, or lift hand ink a little.
2. Forearm twist goes through `forearmL/R` per hands.md; test one palm turn before the hand test.

**Hands (7.5, 7.5)** (hands agent)
1. Fist: round the lower edge so knuckles step, and break the straight slab line. Add a slight forearm turn in fist shots.
2. Thumb stub in thumbsUp side view, and the open pose's sharp V at the thumb web.

**Ink lines (7.5)**
1. Same wrist step. 2. Thin the side cuff's lower lip flaps, by eye near the cuff corners in `w3-waistside.png`.

## Ready for the hand-movement test?

**No.** Do one short round first: slashes, crotch V, armup step, armpit window, q34 wedge. Everything else below 8 is at 7 to 7.5 and
can go on with the test. Rig risk is low now: `wave` and `across` hold, so the test can start right after that round.
