# Judge, waist up, round w5 (independent)

Inputs: `shots/w5-waist.png`, `w5-waistq34.png`, `w5-waistside.png`, `w5-waistback.png`, `w5-waist_pose_armup.png`,
`w5-waist_pose_wave.png`, `w5-waist_pose_across.png`, `hand-sheet.png`, `hand-sheet-sides.png`, `hand-phone.png`, with w3
files for comparison, and commit `bba1692`. Crops at 3x, phone size 360 px. Coordinates are in the 1080x1920 frame. Numbers
are pixel scans unless marked "by eye". Head: 0 px changed from w3.

Verdict: **overall 7.5, up from 7. Blockers for a hand-movement test: NO.** Nothing here breaks the rig or a pose. The
worst w3 problems are gone. Four small static defects are new or left over, and all four are fixed by removing or reverting
something, not by adding anything. They would show in every frame, so do them first if it costs under an hour. They do not
have to hold the test.

This is still below the 8 Sourabh set for the whole waist-up body. The call to test at 7.5 is his.

## Corrections to my own notes

Three more of this round's defects came from my w3 instructions. The builder did what I asked.
- **Elbow "slight point":** it added a lump at rest and did nothing in the bent pose (see N3). Bad instruction.
- **q34 collar gap:** I treated the dark gap as a defect. On the far side of a crew neck, a dark inside edge is what a real
  collar shows. Closing it cut the band (see N2). Bad instruction.
- **Sleeve strip "12 to 18 px" (w1):** the strip is the source of the armpit window. It should not have been asked for.

Scan note: my first shorts diff used a 12-level threshold and reported 0 px changed. The two shorts tones differ by only 12,
so it could not see them. At a threshold of 4 the shorts changed 17337 px in front and 24847 px at the back. Numbers below use
the lower threshold.

## Scores

| Part | w1 | w3 | w5 | Note |
|---|---|---|---|---|
| Torso shape | 6.5 | 7.5 | 8 | Slight waist: 579 px at y 1400, 603 at y 1600 |
| Tee fit and drape | 7 | 7.5 | 8 | On brief |
| Tee folds | 6 | 5.5 | 7.5 | Slashes gone, real folds now |
| Sleeves | 6 | 7.5 | **7** | Regression: edge ink broken. Width still good, 1.46x |
| Cuffs | 7.5 | 8 | 8 | Unchanged |
| Collar, back | 8 | 8 | 8 | Neck and band unchanged at the back |
| Collar, side and q34 | 7 | 7.5 | **6.5** | Regression: band cut, stray neck line |
| Arms (shape) | 7 | 7 | **6.5** | Regression: elbow lump at rest |
| Wrists | 6 | 7.5 | 8 | Ink 8 to 5 to 4 px, softer step |
| Hand, his right | 6 | 7.5 | 8 | Fist, thumbsUp, thumb web improved |
| Hand, his left | 6 | 7.5 | 8 | Same |
| Shorts top / waist | 7 | 6 | 7.5 | Arrow gone; back now two-tone |
| Ink lines | 7 | 7.5 | **7** | Regression: broken sleeve line |
| Shading | 6 | 7 | 7.5 | Tones good; window left in q34 and side |
| Overall appealing anime body | 6.5 | 7 | 7.5 | Reads as a clean anime figure at phone size |
| Body in pose | 5 | 6.5 | 7.5 | armup 8 (was 5), wave 7.5, across 7.5 |

## The five w3 regressions

| # | w3 problem | w5 status | Evidence |
|---|---|---|---|
| R1 | Slashes | **Fixed** | Main fold widths 32, 23, 18, 12 px at y 1050 to 1140: tapers fast. No V. Reads as cloth at phone size |
| R2 | Crotch arrow | **Fixed** | 0 dark pixels in the old triangle box |
| R3 | armup wall | **Fixed** | Largest step between columns 1 px on both sides (was 42). Notch 5 to 6 px (was 41). Hem still lifts 35 px |
| R4 | Armpit window | **Half fixed** | Gone in front. q34 still has a 14 to 16 px lit gap between strip and ink (y 1100 to 1120); side still 14 px (y 1100) |
| R5 | q34 wedge | **Gap gone, worse result** | 0 dark px at y 810 (was 18), but see N2 |

## New or remaining defects

**N1. Sleeve-edge ink is broken (the one the body agent flagged). Confirmed.** Continuous in w3 (y 1020 to 1189). Now:
- Front picture left: segments y 1022 to 1030, 1051 to 1105, 1130 to 1176. Gaps of 20 and 24 px.
- Front picture right: 1022 to 1030, 1051 to 1107, 1122 to 1178. Gaps of 20 and 14 px.
- q34: 1030 to 1039, 1061 to 1119, 1135 to 1195. Gaps of 21 and 15 px.
- Side stays continuous (y 1026 to 1214).

Likely cause, inferred and not traced: the w4 change moved the ink and strip onto a straight fit of `crossX`, so where the real
edge curves, the line dips under the tee.

**N2. Collar band cut by neck skin.** From the `neckWorldGeo` warp. Regression in the part locked to the master.
- Front, picture left: band inner edge pulled in by 4 px at y 780 and 6 px at y 790 (x 396 to 392, 402 to 396). The inner ink is gone
  from y 770 to 800; w3 had it. Picture right is fine, so it is now lopsided.
- q34: the band is missing at y 780 and 790 on the far side, where w3 had 20 px.
- Side: a new stray arc on the neck, 3 px wide, from (479, 760) to about (461, 800).

**N3. Elbow lump at rest.** Side view back edge moves out 7 to 8 px (641 to 648 at y 1300, band y 1290 to 1340), and back view shows
small lit flecks near (150, 1260, by eye). `wave` elbow contour is 1289, 1304, 1309, 1308, 1300: identical to w3, so the change did
nothing in the bent arm. Pure cost.

**N4. across shoulder flap.** A second ink line 16 to 22 px below the shoulder line (x 850 and 900) ends in a flap with a 4 px notch at
y 855. Small. No wing, no hoop.

**N5. Shorts back panels.** Lighter tone on the left leg, 93 px wide at y 1720, hard edge near x 344, and on the right leg below the
crotch. w3 had none. Contrast is tiny (29 against 17). Leave it.

## Motion warning (from the code, not visible in stills)

`pelvis.updateMatrixWorld` sets `armDown` shapes visible below 0.6 rad and `armRaised` above 1.0 rad, with a hard on or off
(`body.js` lines 701 and 702). So the sleeve ink and strip will pop off at about 34 degrees, and armpit folds pop on at about 57.
Between those, neither shows. Sourabh has said instant swaps hurt. Not a blocker for a test, but it is the first thing to watch for.

Not checked: only three pose stills exist. The lift ramp (0.9 to 1.6 rad) has no frames in this set, and nothing here is in motion.

## Hands

Five digits in all poses on the sheets (by eye). Mirror correct. Thumb side accepted. Ink max 7 px front, 9 back (scan). Fist now has stepped
fingers and a curved edge, thumbsUp has a real thumb from the side, open has a soft web. Fist from the thumb side is still a compact block,
which hands.md admits. Fine for a test.

## Fixes, parts below 8 (remove or revert first; no new shapes, no new numbers)

1. **Sleeves, ink lines:** put the edge ink back on the raw `crossX` curve, as in w3. It was continuous there.
2. **Shading, tee folds:** delete the sleeve-edge shadow strip (`sleeveEdgeShade`). Ink alone separates the sleeve; that removes the
   window and the tooth where the fold meets it. Keep the folds as they are.
3. **Collar, side and q34:** revert the `neckWorldGeo` warp to w3. Accept the dark gap. Keep the 0.8 neckline softening only if the band
   stays whole.
4. **Arms:** revert the `elbowCapL` translate and size to w3. Accept a round bent elbow for now.
5. **Body in pose:** leave armup alone. If the fold line at the `across` shoulder can be hidden in that pose, hide it; if not, leave it.
6. **Shorts:** no change.
7. **Overall:** items 1 to 4.

After 1 to 4, re-check front and q34 only. Do not retune anything else: torso, folds, hem, tones, armup and hands are good, and
each extra round on them has cost something elsewhere.

## Blockers for a hand-movement test

**None.** For the test: use a wider camera, since the `wave` hand touches the frame edge (x 1079), and watch the shape swap at 34 and 57 degrees.
