# Card check, Scene 1 wave 2 (read-only, before any image)

Checked: 14 cards + INDEX against `board/STAGE-SHEET.md`, `board/LEDGER-S1.md`, `director/PRODUCTION-S1.md`,
`prod/pilots/s1-38-40/NOTES.md`, `media/sound/s1/_line_words-v3.json` and `MIX-NOTES-v3.md`, `video/s1-prod/assemble.py`
and `s1-01/data.json`. Images: each master once, with the card's boxes drawn on a copy (nothing in the project edited),
plus the milkman sheet. Pixels are master pixels.

Grade: **A** = a wrong drawing or a redo if built as written, fix the card before drawing. **B** = text or timing fix,
no image at risk.

**Checked and right on every card:** start frames and lengths (floor rule, same as `assemble.py` line 65; the pilots'
108 f and 158 f fit between 2570, 2678, 2750, 2908), push values at every joint, budget 34 = the plan's rows for these
cuts, lota and ring places per camera (stage sheet line 15) as painted, brass lota, milkman side facts against the
sheet (gamchha on his left shoulder, he is on the camera side of the bicycle, small can on the handlebar, large can on
the carrier), no flutter, no tears, hard swaps.

## Fails

| # | Card | Field | What is wrong | Fix in one line | Source |
|---|---|---|---|---|---|
| 1 | S1-29 | 2 Frame | **A.** The crop (480, 80, 1192, 670) ends at y 750: it cuts the front edge of both mats (y 755) and leaves 5 px under the lota; the push to 1.06 then slices his plate and lota at the bottom left corner. The board asks for the opening cut's frame, and S1-01 was built on the whole master | Whole master, S1-01's camera: zoom 1.012 to 1.073, centre x 0.50 to 0.522, linear. All of the card's positions stay as written | EKONTE-S1 line 439 ("the same frame as the opening cut"); `video/s1-prod/s1-01/data.json` cam; DOOR-M |
| 2 | S1-30 | 5 Moves, 8 Budget | **A.** "One in-between frame at f23" for the eyes dropping has no drawing: the 12 cells listed do not include it | Plain swap at f23, no in-between (eye move = 1 to 2 f swap); or name the spare cell as "eyes half way down" | PRODUCTION-S1 line 29; card field 8 |
| 3 | S1-30 (base shared with S1-33) | 3 Who, 6 Base | **A.** The tilt of the one base head is not written. S1-29 ends with the head tipped down toward picture left (f80) and the stage sheet has her "looking down toward picture LEFT", but the card only gives the eyes (level, on the lane). 11 cells hang on this drawing | Add: "base head tipped a little down and toward picture left = the S1-29 f80 pose; at rest only the EYES are up on the lane" | STAGE-SHEET line 52; S1-29 card field 5 and 7 |
| 4 | S1-34 | 5 Moves | **A.** 4 steps do not cover the slide. By the card's own ground rule (camera 1.2 m, field line y 400) the start point is 2.2 m right of centre and the end 0.4 m left, plus the walk toward us: about 3 to 3.5 m, so 0.8 to 0.9 m per step at 16 to 22 f. That is a slow lunge, the skate the fallback is written for | 5 steps (13, 13, 14, 15, 17 f), or bring the start in to feet x about 1180 and keep 4 | S1-34 card field 3; PRODUCTION-S1 line 135 ("stride length set from the slide speed") |
| 5 | S1-34 | 6 Base | **A.** The 8 cycle drawings are made at about 500 px but shown up to 620 px (then 1.15x more to 1080p). The near pose, where his eyes turn to the verandah, is the softest frame of the cut | Draw the 8 at the NEAR size (about 620 px) and only ever scale down | S1-34 card field 3 and 6 |
| 6 | S1-34 | 5 Moves, 8 Budget | **A.** "Whole wheel layers turn (own drawings)" but no wheel drawing is in the 10 images, and in this three quarter view a wheel is an ellipse | Name the source: S1-35's round wheel layer, turned, then the whole layer squashed to the view, for both wheels; or write "spokes as drawn in the cycle, no turn" | PRODUCTION-S1 line 136; card field 8 |
| 7 | S1-34, S1-35 | 7 Links (light) | **B.** S1-34 lights him from behind (rim on his back, sun painted at 1212, 132); S1-35 puts the rim on the picture-left = his FRONT (sun at picture left), and its feet sheet is drawn from the S1-34 drawings. The light on his legs flips at the cut | Legs and dhoti in soft shade with no rim in both cuts; rim only on head, gamchha and the large can in S1-34 | S1-34 and S1-35 cards field 7; ARRIVE and WHEEL masters |
| 8 | S1-35 | 3 Who and where | **A.** With a 420 px wheel and the tyre at y 925, the frame top (y 86) is 2 wheel diameters = about 1.35 m above the lane at the bicycle. His thighs, kurta hem, both hands, the handlebar, the small can, the saddle and the large can are all inside the picture and pass in front of the plate and the bulb. The card says none are seen and budgets only wheel, feet and lower frame | Wheel about 850 px or more across (tyre top at or above the frame top, so the frame cuts him at mid thigh). Recompute hub path, px per frame, turn per frame (360 x speed / (3.14 x diameter)) and step length from that size. The plate is still read through the spokes | S1-35 card field 3, 5, 10; ledger S1-35 (wheel, feet only) |
| 9 | S1-35 | 5 Moves, 7 Links | **B.** One step every 16 f, but S1-34 ends on a 22 f step ("his step slows") and this card's own link says "the S1-34 end speed". He speeds up at the cut | 20 to 22 f per step, step length = px per frame x that | S1-34 card field 5; S1-35 field 7 |
| 10 | S1-35 | 9 Fallback | **B.** Fallback 1 ("no feet, the man is out of frame above") cannot be true: he walks on the camera side, so his legs are between the lens and the bicycle | Fallback = 2 held leg drawings (planted, passing) on the same ground lock | INDEX item 10; milkman sheet |
| 11 | S1-35 | 4 Props | **B.** "The door end of HER mat from x 1188": that is her mat's PLATE end (next to his mat). Her door end is off the right edge | Rename; nothing to draw | STAGE-SHEET lines 11, 12; WHEEL |
| 12 | S1-36 | 2 Frame | **B.** Crop bottom y 741: the mats end at about y 720 and the lota foot at 710. At push 1.06 toward the doorway only 4 to 9 px of floor stay under them and the verandah edge is never seen | Box (300, 45, 1286, 724): still inside the master, doorway at 24 to 86% of the height | OTS master |
| 13 | S1-36 | 3 Who | **B.** Amma is 0.92 of the opening "in the middle of the doorway" = the S1-29 pose BEFORE her step. S1-29 ends at the threshold edge, 3% larger, feet lower | About 0.95 of the opening (423 px), feet about 9 px below the sill line, as S1-29's stopped key | S1-29 card field 3 |
| 14 | S1-36 | 3 Who | **B.** "Keep the gamchha shoulder in picture" at the left edge, but the push toward the doorway plus the 1.5x left drift takes about 90 px off the left by f59 | Gamchha shoulder right of master x 400 at f0 | S1-36 card field 2 |
| 15 | S1-36 | 7 Links | **B.** No light line for either figure | Add: sun low at picture left (OTS disc at 143, 320): his picture-left edge lit, his back in shade; Amma lit from picture left as in S1-29 | brief field 7; OTS master |
| 16 | S1-37 | 3 Who, 6 Base | **A.** "Turned toward picture RIGHT, as the sheet's second head": the sheet's second and third heads are turned to picture LEFT. No head on the sheet turns right. A drawer will copy the sheet or mirror it (a mirror moves the gamchha and the grey in the hair) | Write: "the OPPOSITE turn of the sheet's second head, a new angle, NOT a mirror; body front on; gamchha on his left shoulder = picture right, the side he turns to" | MILKMAN-colour-sheet top row; STAGE-SHEET line 51 |
| 17 | S1-37 | 5 Moves, 8 Budget | **A.** The eyes-lift "in-between frame" at f19 has no drawing: the sheet's 4 cells are eyes up, half, open, wide | Plain swap at f19, no in-between | PRODUCTION-S1 lines 29, 138 |
| 18 | S1-37 | 3 Who | **A.** "He speaks, chin tipped a little toward her" is a head move inside a FACE cut (head locked, features only) | Put the tip in the base drawing from f0, or drop it | PRODUCTION-S1 line 31; pilot NOTES "Head, hair, body: never swapped" |
| 19 | S1-37 | 5 Moves | **B.** The mouth closes at f82 (106.92 s), 4 f before the cut. 106.92 is only Whisper's word boundary; the mix measured the last word ending at 107.09, and the plan cuts ON the last word | "Amma": wide f65 to f69, closed f70 to f72, open f73 to f81, half f82 to f85; cut on the half open mouth | MIX-NOTES-v3 line 41; PRODUCTION-S1 line 83 |
| 20 | S1-41 | 2 Frame vs 7 Links | **B.** "The f0 frame is exactly the S1-26 f0 frame" against "S1-26 END grade, mist thinner". S1-26 f0 is also black (under the fade up) | "Same plate and framing as S1-26; grade = S1-26 f83" | S1-41 card field 2, 5, 7 |
| 21 | S1-32 | 7 Links | **B.** "Lota below the plate in the top view = in front of it here: same place" is not true. In TOP-M the lota is in FRONT of the plate; in HAND-M it stands LEFT of it (post side). This is the stage sheet's allowed cheat, but it sits on a hard cut S1-31 to S1-32 | Write it as the allowed cheat; nothing to draw. The main session should know the lota changes side on this cut | STAGE-SHEET line 15; TOP-M, HAND-M |
| 22 | S1-27 | 7 Links | **B.** Stale and left open: "near rooster at 77.0 s ... the mix moves the crow to 77.3 OR the neck goes up in 6 f". Mix v3 already has the crow at 77.385 = f9, the frame the beak opens | Delete the "or": sound and picture agree as the card's Moves stand | MIX-NOTES-v3 line 64 |
| 23 | S1-26 | 9 Fallback | **B.** Second fallback: "the bird hops in from the right mat edge". The ledger has it enter from the left and the plan has it fly off left | Fallback: hop in from the picture-left mat edge past the lota, fly off left with 2 drawings | LEDGER S1-26; PRODUCTION-S1 line 72 |
| 24 | INDEX | Facts that hold | **B.** "No parallax except the milkman's own layer in S1-36 and S1-37": S1-30 and S1-33 also run the background at 55% of the character's push (the approved face pilot method), and S1-37 is that same method, not a layer drift | "Background at 55% of the push behind a close figure (S1-30, S1-33, S1-37); foreground drift only for the milkman in S1-36" | pilot NOTES "Background" row; cards S1-30, S1-33, S1-37 field 2 |

## Per card

- S1-26: FAIL (B only, row 23). Safe to draw. Sparrow chirp cue is at 75.05 s = f37, on the landing.
- S1-27: FAIL (B only, row 22). Safe to draw.
- S1-28: PASS. Note: the painted handle rises on the SPOUT side; the card places her correctly for that.
- S1-29: FAIL (A, row 1). Fix the frame first: this is the pipeline pilot cut.
- S1-30: FAIL (A, rows 2 and 3).
- S1-31: PASS.
- S1-32: FAIL (B only, row 21). Safe to draw.
- S1-33: PASS (its base is fixed by row 3 on the S1-30 card).
- S1-34: FAIL (A, rows 4, 5, 6; B row 7).
- S1-35: FAIL (A, row 8; B rows 7, 9, 10, 11).
- S1-36: FAIL (B only, rows 12 to 15). Fix the text before the Amma key is drawn (row 13 sets her size).
- S1-37: FAIL (A, rows 16, 17, 18; B row 19).
- S1-39: PASS. Sizes check against the padlocked door and the straw stack (about 190 px at feet y 647, 135 px at 578).
  Note: 12 f per step is nearly twice the pace of S1-35. Fine if he is meant to hurry on; otherwise 16 f per step.
- S1-41: FAIL (B only, row 20). Nothing to draw.

## The 24 disagreements

| # | Verdict | Note |
|---|---|---|
| 1 | Agree | Brass in every master seen |
| 2 | Agree | In P2-M the post stands at the far end of the mat, behind the plate. S1-04 was built flat for the same reason |
| 3 | **Disagree** | Whole master with S1-01's camera, not the crop (row 1). The plate and lota are in the picture either way, as they were in S1-01, so the ledger row S1-29 ("his plate not in frame") should be corrected |
| 4 | Agree | Her hand stays on the leaf edge only while the door moves |
| 5 | Agree | |
| 6 | Agree | HAND-M has no ring as painted. The plan's master table ("HAND-M ... wet ring") is stale too |
| 7 | Agree | Ledger row S1-36 should lose the far walker |
| 8 | Agree, confirmed | Looked at 3x: no ring in DOOR-M or OTS; the lota and plate stand over the spot. Add nothing |
| 9 | Agree for the cards | The open point is Sourabh's: the approved S1-38 and S1-40 pilot has 5 hair gusts, his own rule is no wind this morning. Cheapest way to make them match is to empty the gust list in that comp (no redraw). Ask him in one line; do not add gusts to S1-30 and S1-33 |
| 10 | Agree | The sheet shows it: legs in front of the frame, bicycle on his right. It is what breaks S1-35 as written (row 8) |
| 11 | Agree | True only with the body front on; see row 16 for the head reference |
| 12 | Agree | |
| 13 | Agree | |
| 14 | Resolved | MIX-NOTES-v3: first sentence 105.105 to 107.09 s, second from 107.40 s, so nothing of it is heard before frame 2570. "gaya" and "Ama" are how Whisper hears the take (also the clean one); the words are for the builder's ear. Use 107.09 as the end of "Amma" (row 19) |
| 15 | Agree | |
| 16 | Already solved | The crow is at 77.385 s in mix v3 (row 22). Only the plan's section 6 line is stale |
| 17 | Agree | |
| 18 | Agree | |
| 19 | Agree | The FACE-LOW crop (420, 20, 836, 470) is inside CU-M; wall 0 to 22%, jamb to 32%; the towel sits behind her head, the left pot shows a little at her picture right and needs the blur |
| 20 | Agree | Checked against `assemble.py` |
| 21 | Agree | Her step ends on the bare sill inside the doorway, not on her mat |
| 22 | Agree on the physics | It changes the approved board P1 (he was large in the foreground). Tell Sourabh, do not change it silently |
| 23 | Agree | |
| 24 | Agree | |

## For the main session (not card fails)

- ARRIVE is the only morning master with the sun on the fields side (disc at 1212, 132). P2-M, WHEEL, OTS, V-FACE,
  PUMP and ROOSTER all have it over the gap. In the film only ARRIVE shows the disc (the others are cropped or covered),
  so it reads as light direction only; row 7 keeps the milkman out of trouble.
- 9.0 s of S1-42 from frame 2956 ends at 3172; the plan says 3173 frames (132.2 s = 3172.8). One held frame for the assembler.
- S1-29 latch cue is at 81.05 s = f13, two frames before the door moves at f15: as S1-01.

CARDCHECK DONE 24 fails

## Fixed

Card fix pass, text only (no image made, no master opened: every number came from the check, the cards or
`s1-01/data.json`). Fields the check passed were not reopened; a neighbouring line was touched only where a fix
made it untrue (named below).

| # | Card | The card line now |
|---|---|---|
| 1 | S1-29 field 2 | Whole DOOR-M, box (0, 0, 1672, 941), no crop. S1-01's camera: zoom 1.012 at f0 to 1.073 at f83, centre x 0.50 to 0.522, centre y 0.50, linear, flat. Positions unchanged. Followed through: field 4 says "low in the frame" and "left of her mat" instead of "of the crop"; field 7 "Zoom ends 1.073"; INDEX table row and disagreement 3 |
| 2 | S1-30 field 5 | "Eyes drop: plain hard swap at f23, NO in-between, dropped eyes from f23, hold to f38." The 12 cells of field 8 already had no such drawing, so the budget text is unchanged |
| 3 | S1-30 fields 3 and 6 | "The base head is tipped a little DOWN and toward picture LEFT = the S1-29 f80 pose, and stays so for both cuts; at rest only the EYES are up on the lane." Same words in the base drawing line |
| 4 | S1-34 field 5 | 5 steps (13, 13, 14, 15, 17 f): step 1 f0 to f12, step 2 f13 to f25, step 3 f26 to f39, step 4 f40 to f54, step 5 f55 to f71. Start point kept. Eyes to the verandah still at f34 |
| 5 | S1-34 field 6 | The 8 cycle drawings are made at the NEAR size (about 620 px), at the near position on the plate, and only ever scaled down |
| 6 | S1-34 field 5 | Wheels, both: source = S1-35's round side-on wheel layer, the whole layer turned, then the whole layer squashed to this view. No wheel drawing in this cut's 10 |
| 7 | S1-34 field 7, S1-35 field 7 | S1-34: rim only on head, gamchha and large can; legs and dhoti in soft shade, no rim. S1-35: rim on the picture-left side of the tyre only; legs and dhoti in soft shade, no rim |
| 8 | S1-35 fields 3, 4, 5, 10 | Wheel about 850 px across, hub y 500, tyre on the lane y 925, tyre top y 75 (above the frame top 86): the frame cuts him at mid thigh. Hub x 1930 at f0 to x -138 at f47, 44 px per frame (the old real speed at the new size: 22 x 850 / 420). Turn 5.9 degrees per frame. Legs from mid thigh down are in picture; torso, hands, handlebar, saddle and cans are above the frame. Plate clear f0 to f7, through the spokes f8 to f31, then past his legs |
| 9 | S1-35 fields 5 and 7 | One step every 20 f, step length 880 px (44 x 20), planted foot locked for its 20 f, one footfall per 20 f |
| 10 | S1-35 field 9 | Fallback = 2 held leg drawings (planted, passing) on the same ground lock, same speed |
| 11 | S1-35 field 4 | "The PLATE end of HER mat (the end next to his mat) from x 1188 to the right edge, bare; her door end is off the right edge" |
| 12 | S1-36 field 2 | Crop box (300, 45, 1286, 724), doorway at 24 to 86% of the height. INDEX table row too |
| 13 | S1-36 field 3 | Amma at the threshold edge, as S1-29's stopped key: about 423 px (0.95 of the opening), feet at y about 674 = 9 px below the sill line (665) |
| 14 | S1-36 field 3 | Gamchha shoulder RIGHT of master x 400 at f0 |
| 15 | S1-36 field 7 | "Light: sun low at picture left (OTS disc at 143, 320): his picture-left edge lit, his back in shade; Amma lit from picture left as in S1-29" |
| 16 | S1-37 fields 3 and 6 | "The OPPOSITE turn of the sheet's second head, a new angle, NOT a mirror; body front on; gamchha on his LEFT shoulder = picture RIGHT, the side he turns to" |
| 17 | S1-37 field 5 | "Eyes lift: plain hard swap at f19, NO in-between, eyes up from f19" |
| 18 | S1-37 fields 3, 6, 10 | The chin tip is in the BASE drawing from f0; the head never moves. "A head or chin move" added to Not in picture |
| 19 | S1-37 fields 5 and 10 | "Amma" f65 to f85: wide f65 to f69, closed f70 to f72, open f73 to f81, half f82 to f85, cut on the half open mouth. The old "mouth moving after f82" ban is now "a closed mouth before the cut" |
| 20 | S1-41 fields 2 and 7 | "Same plate and framing as S1-26; grade = S1-26 f83" |
| 21 | S1-32 field 7 | The lota CHANGES SIDE on the cut from S1-31 (front of the plate in TOP-M, left of it in HAND-M): written as the stage sheet's allowed cheat, nothing to draw |
| 22 | S1-27 field 7 | "The near rooster crow is at 77.385 s in mix v3 = f9, the frame the beak opens: sound and picture agree." INDEX disagreement 16 marked solved |
| 23 | S1-26 field 9 | Second fallback: hop in from the picture-LEFT mat edge past the lota, fly off LEFT with 2 drawings |
| 24 | INDEX facts | "Background at 55% of the push behind a close figure (S1-30, S1-33, S1-37); foreground drift only for the milkman in S1-36" |

Also done:
- Disagreement 3: `board/LEDGER-S1.md` row S1-29: his plate, lota and steam columns are no longer italic, and
  "In frame" = whole verandah front (door, pale bulb, Amma, both mats, his empty plate, lota, post).
- Disagreement 7: ledger row S1-36 has no far walker.
- Disagreements 6 and 16: `director/PRODUCTION-S1.md`, two lines only: HAND-M master row says "NO wet ring"; the
  sound row is "77.385, near rooster on S1-27 (mix v3), on the frame the beak opens (f9)".
- Disagreements 9 and 22: not touched (Sourabh's call).
- S1-39: the card does not say he hurries, so 16 f per step: 8 f per drawing, 4.5 steps in the cut; the fallback
  bob is every 16 f.

For the main session, two things the fixes leave open:
- Rows 4 and 9 pull against each other. Row 9 asked for 20 to 22 f per step in S1-35 because S1-34 ended on a 22 f
  step; with row 4's 5 steps S1-34 now ends on a 17 f step. The cards use 20 f in S1-35 and say he keeps slowing
  (17 f, then 20 f). If that reads as a drop in speed at the cut, the other choice is row 4's second option (start
  at feet x about 1180, keep 4 steps ending on 22 f).
- Row 8: at 850 px and the same real speed the wheel no longer stops over the plate; it crosses the whole picture and
  is gone by about f40, and his legs follow. The plate is seen through the spokes for f8 to f31 only (it was f21 to
  f47). PRODUCTION-S1's S1-29 row still says "Push 1.00 to 1.06" (not one of the lines this pass was allowed to change).
