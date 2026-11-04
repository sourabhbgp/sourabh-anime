# Judge, waist up, round w1 (independent)

Inputs: `shots/w1-waist.png`, `w1-waistq34.png`, `w1-waistside.png`, `w1-waistback.png`,
`w1-waist_pose_armup.png`, `w1-waist_pose_wave.png`, `w1-waist_pose_across.png`, `w1-sheet.png`, code at commit
`0a38a96`. Crops at 2x and 3x, phone size 360 px. All coordinates are in the 1080x1920 frame. Numbers are pixel scans
on the w1 files unless marked "by eye". Head and hair are out of scope. No waist-up master exists, so the rubric is the locked
outfit in `brand/characters/lead/README.md` plus clean cel style.

Verdict: **not at 8. Overall 6.5.** Do not start the hand-movement test yet: `across` (the pose hands most need) is
broken, at 3.5. The w0 work was real progress (streak, cuffs and seam loops are fixed), but removing the streak also
removed the only thing separating sleeve from torso, and the lower cel threshold created new lit patches on the back.

Note on w0: this round replaces `notes/judge-w0.md`, which was never written. `notes/body.md` step 2 says to read
judge-w0; read this file instead.

## Scores

| Part | Score | Main reason |
|---|---|---|
| Torso shape | 6.5 | Bell: 570 px at y 1300 to 644 px at y 1640; hem corners roll in like a balloon |
| Tee fit and drape | 7 | Oversized, drop shoulder, length all on brief; hangs stiff |
| Tee folds | 6 | Airbrushed smudges, one stray hard blob, straight hem ticks |
| Sleeves | 6 | No edge against the torso in front; 1.85x the arm from the side; closed lit cap |
| Cuffs | 7.5 | Edge now clean, ribs good; still a stiff oversized hoop |
| Collar, back | 8 | Clean even band, 29 px at centre, tapers to 9 px |
| Collar, side | 7 | One straight plank from the shoulder to the chest; reads as a V neck |
| Arms (shape) | 7 | Good taper and flat wrist, no elbow landmark |
| Wrists | 6 | Ink barbs and a 6 px pinch; a visible cutout joint in `across` |
| Hand, his right (picture left) | 6 | Curl and count fine, ink clumps, oversized thumb |
| Hand, his left (picture right) | 6 | Same, plus cracked hairlines on the near fingers in q34 |
| Shorts top / waist | 7 | Hem covers the waist correctly; hard dark block at the crotch |
| Ink lines | 7 | Contours even at 3 to 6 px; hands jump to 11 to 28 px |
| Shading | 6 | Front too flat, back has random lit patches (list below) |
| Overall appealing anime body | 6.5 | Clean at phone size, but a boxy navy slab with cuffs stuck on |
| **Body in pose** | **5** | armup 6, wave 6 (root only), across 3.5 |

## Fixed since w0 (measured)

- Dark streak gone: tee shadow pixels on the upper torso, picture left, 21303 to 1932.
- Cuff top edge: wobble 14.6 px peak to peak to 1.8 to 2.2 px. Ribs are 2 px lines, 14 to 17 px apart. Good.
- Seam loops gone: at y 900 the silhouette left edge was 120 (a 13 px jump), now 132 (a 3 px step).
- The diagonal seam line and the wedge beside it at (845, 1015) are gone.

## Shading defects, named

1. **Front is flat.** Lit 96.6%, shadow 0.8%, mid 2.6% of navy pixels (w0: 87.7 / 9.4 / 2.9). The tee has lost its form.
2. **Stray blob on the chest, picture left.** Hard shadow shape from (183, 960) to (266, 1035), up to 33 px wide, cut off
   flat at about y 1038. Picture right has 0 such pixels. It looks like a tear in the cloth.
3. **Spike beside the fold tick.** (244, 1110) to (258, 1145), a sliver next to the ink line.
4. **Back: lit column on the torso, picture left.** x 235 to 340, y 1041 to 1667, up to 104 px wide, with a flat top at
   y 1041, a bulge near y 1480 and a step by y 1500. It is a new shape with no form behind it. In w0 the back was clean
   and 95.5% shadow; now 82.9%.
5. **Back: wavy shoulder and sleeve shadow edge,** upper picture left (by eye). body.md lists this as still open.
6. **Side: flat-topped lit stripe behind the sleeve.** Column x 710 lit from y 1039 to 1692. Same cause as 4.
7. **Soft folds are a third tone.** The smudges are blurred alpha (the 2 to 3% mid), against "one shadow tone".
8. **Armpit shade strip starts with a cut edge.** In wave it starts as a vertical wall at x 897 (y 964 to about 1000).
   In armup it starts as a point at about (917, 947). It belongs to the sleeve mesh and stops dead at the sleeve root.
9. Out of scope but seen: a square lit patch on the nape with hard corners, back view (by eye, not scanned).

## Fix instructions, ranked inside each part below 8

**Sleeves (6)**
1. Restore the edge between sleeve and torso, on both sides. Ink scans at rows 1000, 1050, 1150 and 1190 find no line
   at the inner sleeve edge, and picture right has only the fold tick at y 1100. The cuff corner at x 256 hangs in the
   middle of plain navy. Add a tapered ink line from the armpit to the inner cuff corner, plus one symmetric hard shadow
   strip on the torso beside it, 12 to 18 px wide. Paint it; do not bring back the ridge.
2. Narrow the sleeve. Side view: cuff 233 px against arm 126 px, 1.85x. Front: about 181 against 121, 1.5x. The rule is
   arm plus small ease. Target at most 1.5x in both views: `sleeveGeo` and `cuffGeo` near rx 0.055, rz 0.05 at the cuff.
3. Open the sleeve mouth. `sleeveGeo` ends in a pole, so the "opening" is a closed disc. In `across` the sample inside
   the ring is (31, 44, 82), exactly the lit tee colour, so it reads as a hole through to the chest. Make the inside
   a flat dark colour.

**Cuffs (7.5)**
1. Follows sleeve fix 2: same narrowing, and let the band sit on the sleeve, not flare past it.
2. Thin the band from the side, mean 56.7 px against 46 px in front, and soften the outer corners.

**Collar, side (7)**
1. Bend the band: from (420, 856) to (540, 744) it is a straight rigid edge, then a sharp corner (by eye) near (560, 730). Give it
   a curve around the neck in profile.
2. Reduce the front dip seen from the side (`NECK_DIP`) only if the front match holds; the front view is locked to the
   master, so check r6 numbers first.

**Torso shape (6.5)**
1. Cut the bell. Keep the tee nearly straight from armpit to hem: target at most 5% wider at the hem, now 13%.
2. Square the hem corners. Left edge goes 217 to 244 in 24 rows (y 1654 to 1678). Drop the last stations' pull-in
   (rx 0.186 to 0.16) so the hem ends crisp, not elasticated.
3. Side view: depth is 432 px at y 1050, 397 at y 1300, 434 at y 1640. Soften the hem swing, and give the chest and back
   a slight curve.

**Tee fit and drape (7)**
1. Same hem fix. 2. Let cloth hang from the shoulder: one long diagonal fold shape per side, not mirrored.

**Tee folds (6)**
1. Delete the blob and spike (defects 2 and 3).
2. Replace the airbrushed smudges with 2 or 3 hard-edged, tapered shadow shapes in the single shadow tone.
3. Turn the three straight hem ticks into slightly curved lines that start from the hem wave.

**Shading (6)**
1. Compute the tee's cel from a smooth normal (the loft before `bumpGeo`), so ridges stop cutting the shadow edge. This
   clears defects 2, 3 and 5 and the ragged edges of 4 and 6, and lets a shadow side return without the old streak.
2. Normals will NOT remove the lit column and stripe (4, 6). They exist because the tee threshold moved from 0.18 to
   -0.25 while the key light keeps a +x part, so the +x flank lights up from behind: back shadow fell 95.5% to 82.9% with
   the threshold as the shading change. Move the threshold back up once normals are smooth, or add a rule that keeps
   back-facing cloth in shadow. Target front shadow 8 to 15%, back one clean shape.

**Arms (7)**
1. Add a small elbow landmark: one short skin ink tick or a slight outer bump just under the cuff. The outer line runs
   110 to 117 px for 340 rows with nothing to read.
2. Keep the taper (121 px at y 1300 to about 68 at y 1640). It is good.

**Wrists (6)**
1. Blend forearm into hand. Width goes 72 at y 1682, 66 at y 1694, 74 at y 1724, with barbs of ink at the step. The
   forearm end and `wristCap` are separate shells; match their sections or merge them.
2. In `across` the wrist shows a crease and the cel shadow steps at x about 175: a cutout joint, against the rules.

**Hands (6, 6)** (`hand.js` belongs to another agent)
1. Ink: contours are about 6 px but merged lines reach 11 to 13 px in front, 25 px in the back view at y 1900, and about
   28 px in q34 before they join the shorts line. Reduce hand ink where shells overlap, and drop `underBoost` on hands.
2. Thumb: too large and too sausage-like, a separate tube in the back view and in `across`. Slim it 15% and shorten it.
3. q34 near hand: cracked hairlines between the fingers at 3x; the outline shells are fighting.
4. Framing: the waist frames cut the fingers (skin touches y 1919 at both hands in front). Lower the camera target for
   hand checks.

Finger and thumb check: hand pixels are unchanged from w0 and `hand.js` is unchanged. The w1 frames show thumb plus 3
fingers before the cut. I counted 4 fingers plus thumb on a full-body scratch render made before this commit, so that
count is not from a w1 file. Curl is loose and reads relaxed. Thumb side passes where it can be judged: q34 near hand
(his left, back of hand to camera, fingers DOWN) has the thumb on picture left, correct. **No w1 frame shows the back of
his right hand.** The rule "thumb on picture-LEFT" is true with fingers UP; hanging down it flips, so do not "fix" that.
The wave hand is the real test and it is out of frame.

**Shorts top / waist (7)**
1. Crotch block: dark shape x 458 to 629 from y 1824, with a spike up to y 1808, asymmetric. Replace it with one small
   soft-free V.
2. Add a real waistband to the model (see pose list): none exists under the hem.

**Ink lines (7)**
1. Hands as above. 2. Remove the barbs at wrist and elbow. 3. In wave, a dashed hairline crosses the shoulder at about
   (875 to 905, 780 to 820, read from the 3x crop); probably outline shell poking through.

## Body in pose (5)

Arms leaving the frame is framing and was not marked down. Good news first: the flank from armpit to waist in armup is
smooth (904 at y 980 to 839 at y 1200), the torso holds, and the far side stays pixel still in wave and across.

**armup (6).** Top line steps twice: tee falls to y 791 at x 802, jumps to 777 by x 808, runs at 763 to 766, jumps again
to 753 at x 886, ending at 742. Three stacked pieces, a paper-cutout shoulder, mirrored on the left. The armpit is
one hard corner near (904, 978) with no folds. Sleeve height 236 px against arm about 121. The hem does not rise at all
(y 1685 in both), and the shoulder does not lift.

**wave (6, root only).** V notch at the shoulder: 787 at x 800, down to 812 at x 824, back to 795 at x 848. Dashed
hairline, armpit corner near (895, 1003) and the cut shade strip, as above. Only 76 px of the raised hand are in frame,
near (1078, 390), so forearm, cuff and hand are unjudged. Reframe before scoring it again.

**across (3.5).** Blocker.
- Cuff reads as a hoop on the chest: ring bbox 185 x 240 px, x 522 to 707, y 758 to 998. Inner hole at x 610 is about 190
  px tall against an arm of about 123 px.
- Inside is lit tee colour (sleeve fix 3), so the arm seems to come out of a hole in his chest.
- Shoulder overhang stays behind as an empty pointed wing: right edge peaks at 917 at y 815, then falls to 879 at y 900.
  No arm is inside it.
- Hollow below it: right edge 842 at y 970.
- Forearm crosses at collar height. Visible collar drops to 2591 px on the left half (14334 px for the whole band at
  rest), hiding the neck. Lower this pose: a hand-to-chest gesture should sit below the collar.
- Ink splinters at the elbow, and the wrist joint shows.
- Forearm end looks like a stump in the ring, because the upper arm is hidden by the capped mouth.

Pose fixes, ranked:
1. Add a helper bone at the shoulder that takes half the arm's rotation (slerp 0.5), and weight the overhang to it. Now
   the overhang follows the arm at full weight (`teeWeights`), which causes the wing and both steps.
2. Merge sleeve root and overhang into one surface, or extend the sleeve blend from 3.5 cm to about 9 cm. Now the
   sleeve is "almost rigid", so it slides out from under the overhang.
3. Sleeve fixes 2 and 3 above; these cure the hoop.
4. Lift the shoulder group 2 to 3 cm for arms above 60 degrees, and lift the hem 2 to 3 cm with it.
5. Add one or two armpit fold shapes that appear with the raise (a corrective shape).

## What else will break as the arm moves (from notes/body.md and the code)

- Sleeve and tee joins, armpit, shoulder: as above. body.md already reports the armup step.
- Forearm twist: the wrist is rigid and there is no twist joint. A palm-forward wave needs it. `wave` gets its twist at
  the shoulder, so sleeve drape and any fold rotate with it.
- When the hem lifts, the seat has no waistband under it: plain black will show.
- Fold strokes and soft folds are skinned to the tee but do not change with the pose, so they will slide on stretched
  cloth. Hide or swap them in big poses.
- Outline shells: the shell pushes in bind space, so ink thickness can vary where the tee stretches. The dashed hairline
  in wave may be this.
- `src/anim/rig.js` still says the tee is rigid (body.md).
- Shoulder Groups are identity at rest and elbow rotations are applied on top; any anim code must use the same order.

## Order of work

1. Smooth cel normals and threshold. 2. Sleeve narrowing, open dark mouth, inner sleeve line. 3. Shoulder helper bone and sleeve
blend. 4. Hem and bell. 5. Wrist blend. 6. Hands (their agent). Then re-render, with a lower `across` pose and a wave
framed to show the hand and the back of his right hand.
