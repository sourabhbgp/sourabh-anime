# Judge, waist up, round w6 (quick check of the reverts)

Inputs: `shots/w6-waist.png`, `w6-waistq34.png`, `w6-waist_pose_armup.png`, `w6-waist_pose_wave.png`,
`w6-waist_pose_across.png`, commit `c39831e`. Extra, not on the list: `w6-waist_pose_a35.png` and `w6-waist_pose_a57.png`, looked at
by eye only. Numbers are pixel scans unless marked. Only the seven parts below were rescored. No new shapes are proposed.

Verdict: **all four reverts worked, with no new damage. Not every part is at 8.** Four are below: arms 7, body in pose 7.5, and
(carried from w5, not rescored) tee folds 7.5 and shorts 7.5.

## Scores

| Part | w5 | w6 | Evidence |
|---|---|---|---|
| Sleeves | 7 | 8 | Edge ink whole, width unchanged |
| Ink lines | 7 | 8 | One unbroken tapered line per side |
| Collar, side and q34 | 6.5 | 8 | Band whole again (q34 and front; side not rendered) |
| Arms (shape) | 6.5 | 7 | Front unchanged; bent elbow still a round end |
| Shading | 7.5 | 8 | Window gone, tones on target |
| Overall appealing anime body | 7.5 | 8 | Clean at full size; nothing distracting left in these views |
| Body in pose | 7.5 | 7.5 | armup 8, wave 7.5, across 7.5 |

## Revert checks

- **Sleeve ink:** front picture left y 1020 to 1185, picture right y 1017 to 1188, q34 y 1022 to 1201. Each is one segment, no gaps
  (w5 had two gaps per side of 14 to 24 px).
- **Strip:** gone. q34 rows y 1100 to 1180 have ink only, no shadow run, so the window is closed. Front lit 88.9, shadow 9.9, mid 1.1; q34
  96.5 / 2.7 / 0.9. Lower tee: 0 px changed from w5.
- **Collar front:** inner edge and ink match w3 within 1 px on rows y 770 to 810; the inner ink is back. 526 px differ from w3 inside
  the neck and collar box at a threshold of 4. Head: 0 px. `w6-match.png` exists; I did not check it against r6.
- **Collar q34:** band whole on all rows, y 780 to 830. Far side dark gap 13 px at y 810 (w3 18, w5 0). It reads as the inside of the collar.
  I accept it.
- **armup:** largest step between columns still 1 px. Notch about 6 px. No regression.

## Why two rescored parts stay below 8

- **Arms 7:** `wave` elbow contour is 1289, 1304, 1309, 1308, 1300, unchanged. A round bent elbow was accepted in w5 as the price of the
  revert. Front forearm changed 25 px, which is nothing.
- **Body in pose 7.5:** the `wave` elbow as above. The `across` shoulder flap is unchanged: second line at the same rows, silhouette 925, 921,
  925 at y 850 to 860.

Neither blocks the hand-movement test. I propose no fix for either here.

## Not verified

- **No side render:** the stray neck arc and the elbow lump at rest are gone by code only, not by pixels. The commit reverts both, and the
  front and q34 agree. One `waistside` render would settle it.
- **Swap fades:** the commit says the arm-lift swaps now fade. a35 and a57 show mid-angle states with no missing pieces (by eye), and a
  small kink at the top of each sleeve root (by eye, not scanned). Motion itself is unverified.
