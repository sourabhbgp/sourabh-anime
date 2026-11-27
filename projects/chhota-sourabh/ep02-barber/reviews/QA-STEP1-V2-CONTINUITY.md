# QA step 1 continuity v2: `step1/out/step1-v2.mp4` (independent, read-only)

Method: middle frame of each of the 20 shots, plus the frame just after every dissolve starts, read at 540 px wide;
hands, cuffs, kada and scissors zoomed at full size (1080x1920). Timecodes from `step1/timing.json`.

## v1 fails: fixed?

| v1 fail | Status |
|---|---|
| 03Wr2 brush/camera jump | FIXED. Same plate as 03Wr1 (hard cut): brush centre-front, same set, head up, eyes on the barber. |
| 06r1 pale carrying hand | FIXED. The brush hand is now in 06r2 (06r1 has no hand), tan like his arm. New small issue below (cuff). |
| 07r1 brush landing spot | FIXED. Brush set down centre-front of the boy, as in 03Wr1 / 04Wr1. |
| 01e eyes toward brush, 04Wr2 mouth sealed, 03r1 brush out of caption zone | Not continuity items; look right (01e eyes lower-left, 04Wr2 mouth flat). |

## Per shot

| Shot | Time | Result | Note |
|---|---|---|---|
| 01a | 0.0 to 0.8 | PASS | KC-6, gold eye picture-left, tuft, kada hand on head, no lip hair |
| 01b | 0.8 to 1.6 | PASS | Cross-eyed at nose tuft |
| 01c | 1.6 to 2.3 | PASS | Lips sealed, hair on lip (story beat 3 to 4) |
| 01d | 2.3 to 3.1 | PASS | Eyes sliding |
| 01e | 3.1 to 3.9 | PASS | Eyes lower-left toward the brush |
| 02 | 3.9 to 5.3 | PASS (see set note A) | One brush, red handle, clean bristles; eyes on it |
| 03r1 | 5.3 to 6.8 | PASS (see set note A) | Head down to brush, mouth closed, cut hair on face |
| 03Wr1 | 6.8 to 8.0 | **FAIL (minor)** | Bristles have black hair flecks; in 02, 03r1, 04Wr2, 06r2 and 07r1 the bristles are clean white |
| 03Wr2 | 8.0 to 9.5 | **FAIL (minor)** | Same bristle flecks as 03Wr1. Otherwise correct: same plate, head up at the barber, mouth closed |
| 03g1 | 9.5 to 11.1 | PASS | Barber from below, eyes on scissors, comb, napkin, kada + thread on wrist |
| 04Wr1 | 11.1 to 12.3 | PASS | Brush centre-front, clean; head to brush; barber eyes on hair |
| 04Wr2 | 12.3 to 13.9 | PASS | Brush held by red handle in front of the boy, no contact with him; scissors on counter; kada on his hanging hand |
| 05r1 | 13.9 to 16.7 | PASS | Dusting own forearm, kada on the dusted wrist, boy looks at him, nothing near the boy |
| 06r1 | 16.7 to 18.5 | PASS | Stunned boy, eyes up-right to the barber's sliver, hair state unchanged |
| 06r2 | 18.5 to 19.9 | **FAIL (minor)** | The brush hand has a checked long cuff at the wrist; everywhere else (03Wr1, 04Wr2, 05r1, 07r1) his sleeves are short and the forearms bare. Skin tone now correct, no kada on this hand (correct, kada is on the other wrist) |
| 07r1 | 19.9 to 21.5 | PASS | Brush centre-front, round base; kada hand picks up the scissors; scissors sit further right than in 04Wr2 (about 0.17 of the width), acceptable as he is moving them |
| 08r1 | 21.5 to 24.1 | PASS | Hair on face, kada hand on hair, scissors, barber looks at hair |
| 08r2 | 24.1 to 26.3 | PASS | Barber bent in, eyes on hair; boy's side look; kada on the hair hand |
| 08r3 | 26.3 to 28.1 | PASS | Head down, wet eyes, dry cheeks |
| 08d | 28.1 to 28.7 | PASS | Matches 01a (tuft, kada hand on head, scissors right) |

## Across-cut checks

- **Boy:** same face and design, gold eye picture-left, hands under the cape, cut hair on face and cape in every shot,
  no lip hair after the opening, haircut state unchanged. PASS.
- **Barber:** same man throughout; kada + red thread on his one (picture-right-hand) wrist only; never looks at the boy.
  PASS except the cuff in 06r2.
- **Brush:** one brush, same size; never touches the boy; spot centre-front in 03Wr1, 03Wr2, 04Wr1 and 07r1. FAIL only on
  the bristle flecks in the two 03W shots.
- **Set:** chair, cape, walls, calendar, bench, fan, light consistent across the wides. Note A below.
- **Eye-lines:** match the story beats everywhere.
- **Dissolves (not a v2 brief item):** the dissolve into 08r1 (21.5 s) still shows a faint ghost of the small boy inside
  the big head for a few frames. The others (02, 03r1, 03Wr1, 03g1, 04Wr1) read clean.

Note A (set, minor): in 02 and 03r1 the counter is pale grey stone with a spray bottle and tin; in every wide it is
dark red-brown wood. A different camera, so it does not read as a jump, but the material differs.

## Fixes

1. **03Wr1 and 03Wr2 (6.8 to 9.5):** remove the black flecks from the brush bristles (local recolour to clean white, as
   in 04Wr1). Same plate, so one edit, then re-render both.
2. **06r2 (18.5 to 19.9):** make the cuff a short-sleeve forearm (bare skin to the wrist), or hide the cuff under the
   frame edge, so it matches the other shots.
3. Optional: recolour the counter strip in 02 and 03r1 to the wood of the wides.

## Summary
- All 3 v1 fails are fixed; 17 of 20 shots PASS, 3 minor FAIL (03Wr1, 03Wr2 brush flecks; 06r2 cuff).
- Boy, barber, kada side, cape, hair-on-face, brush spot and eye-lines are consistent across the video.
- Open, not a fail: faint boy ghost in the 08r1 dissolve and the stone-vs-wood counter in the close shots.
