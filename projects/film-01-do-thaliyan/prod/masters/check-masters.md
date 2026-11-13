# Check: Scene 1 set masters, wave A+B (stills, Q1 to Q8)

Checker, read-only, 2026-11-13. 23 masters checked against STAGE-SHEET, LEDGER-S1, PRODUCTION-S1 3A, WIDE-N,
SIDE-N, END-M, AMMA colour sheet and each prompt STATE. **19 fail, 4 pass** (P2-N, P2-M, POV-N, V-FACE).

## Failed items

| Id | Q | What I see | Fix |
|---|---|---|---|
| DOOR-N | 3, 6 | His plate FULL on his mat (S1-01: both plates are in her hands, only the lota is out). The post is missing: the lane-end corner of the verandah is bare floor under the roof edge | single-region edit x2 (remove plate, add post); if the post edit fails, redraw cut |
| DOOR-M | 3, 6 | Same drawing as DOOR-N kept (good), so it carries both errors: full plate in the morning, lota still wall side, no wet ring, no post | redo the morning edit from the fixed DOOR-N |
| LOW-N | 3, 6 | TWO empty steel plates with bowls on his mat (state has no plate there at S1-02, one full cold plate at S1-18). The post stands ON his mat. Camera is a high three quarter view, not knee height looking up as the board panel | redraw cut |
| TOP-N | 3, 6 | Lota is at the far LEFT (his seat end) of his mat; stage sheet and WIDE-N put it at the plate place (right end), wall side. The door jamb at top right is drawn in side perspective inside a straight-down view | single-region edit (move lota to the right end, wall side; flatten the jamb) |
| TOP-M | 3 | Same drawing as TOP-N kept (good). Plate sits centre-left of his mat, not at the end nearest her mat; wet ring is at the seat end (follows the TOP-N lota) | redo the morning edit from the fixed TOP-N |
| LAP-N | 3, 1 | A brass lota stands on HER mat, top right (the only lota is on his mat). Her saree is plain cream with a border band only; the colour sheet has maroon flowers all over the cloth | single-region edit x2 (remove lota, add the flower print) |
| FACE-N | 6, 5 | Not a backdrop: a sharp wide shot of the whole house with open door, both mats, full plate and lota. A long boundary wall runs through the gap (not in the set) | redraw cut (dark night, soft leaves, faint warm glow at right only) |
| POV-M | 3 | Same drawing as POV-N kept (good). Plate empty (good) but the lota still stands on the wall side as at night, no wet ring | single-region edit (move lota to the lane side or remove it, add ring) |
| HIGH-N | 3, 6 | Lota stands on the seat side (left) of the plate, not the wall side. Door is a ledged plank door with a sliding bolt; DOOR-N has a mid-rail door with a ring | single-region edit x2 (lota, door leaf) |
| HAND-N | 3 | Lota base straddles the back edge of the mat, half on bare cement (ledger: on his mat) | single-region edit (pull the lota onto the mat) |
| HAND-M | 3 | Same drawing as HAND-N kept (good). Wet ring is on the bare cement BEHIND the mat, not on the mat. Lota shows water to the brim (ledger: empty) | single-region edit (ring onto the mat, lota empty inside) |
| BULB-N | 5, 6 | A grey cone shadow on the wall right of the bulb with nothing casting it (the board panel's moth shadow was kept). No door frame right of the bulb, and the wall ends about half as far from the bulb as in WIDE-N | single-region edit (remove shadow, add the door frame top at the right edge) |
| DOG-N | 6 | Her whole house sits in the centre (prompt and camera: no house in the picture). Straw stack and bamboo are on the door side of the house | redraw cut |
| LATCH-N | 3 | The iron chain IS drawn on the frame (state: no chain, it is a separate layer) | single-region edit (remove chain, keep the plate hasp or remove both) |
| ROOSTER | 3, 4, 6 | Her house is in the right third with the door OPEN (S1-27: closed) and his plate FULL (morning: empty). The two mats are staggered, not in one row | crop to the left 60% (stack, neem, bamboo are clean there) or redraw cut |
| PUMP | 6, 3 | A second padlocked house with its own straw stack, bamboo, neem and street light stands far in the middle (the real one is the soft wall at the left). Water runs from the spout into the bucket with nobody pumping | single-region edit x2 (paint out the far cluster, remove the water stream) |
| ARRIVE | 6 | A 2 px black line along the whole top edge | crop 3 px off the top |
| WHEEL | 3 | Wet ring is on the seat side of the lota, in the front row of the mat; at night the lota stood behind the plate on the wall side | single-region edit (move ring) |
| OTS | 5, 3 | The milkman's shoulder and red check gamchha are painted in the bottom left (master must be empty; state says no milkman). No wet ring on his mat | single-region edit (remove shoulder; add ring) |

## Counts per question (failed items)

| Q | Fails | Items |
|---|---|---|
| 1 | 1 | LAP-N |
| 2 | 0 | |
| 3 | 15 | DOOR-N, DOOR-M, LOW-N, TOP-N, TOP-M, LAP-N, POV-M, HIGH-N, HAND-N, HAND-M, LATCH-N, ROOSTER, PUMP, WHEEL, OTS |
| 4 | 1 | ROOSTER |
| 5 | 3 | FACE-N, BULB-N, OTS |
| 6 | 11 | DOOR-N, DOOR-M, LOW-N, TOP-N, FACE-N, HIGH-N, BULB-N, DOG-N, ROOSTER, PUMP, ARRIVE |
| 7 | 0 | |
| 8 | 0 | |

Fix type: redraw cut 3 (LOW-N, FACE-N, DOG-N); redo morning edit 2 (DOOR-M, TOP-M); crop 2 (ARRIVE, ROOSTER);
single-region edit 12. No item is on a second fail yet.

## Not counted as fails (for the orchestrator)

- All five morning edits keep their night drawing. P2-M and POV-M are 1671 px wide (night 1672), and P2-M, POV-M and
  HAND-M sit about 2 px to the right of their night master: resize and nudge before any layer is shared.
- Morning plates carry painted depth haze and a sun disc (the morning prompts asked for mist; brief says none). P2-M's
  3A row asks for mist beyond the post, so I did not fail it. Decide once whether haze stays in the plate.
- Morning lota place is not one rule yet: TOP-M has it in front of the plate; WHEEL, OTS, HAND-M and approved END-M
  have it left of the plate (seat side). The wet ring is in four different places (TOP-M, P2-M, HAND-M, WHEEL).
  Only P2-M matches the night lota spot. Write the ring and lota spot into the stage sheet in screen terms per camera.
- TOP-N lota at the seat end copies its board panel (S1-03-P1), which itself disagrees with the stage sheet.
- DOOR-N keeps the wide framing of its board panel (S1-01-P1), not the close DOOR camera text; passed on the panel.

## Files opened at full size

Masters (23): ARRIVE, BULB-N, DOG-N, DOOR-M, DOOR-N, FACE-N, HAND-M, HAND-N, HIGH-N, LAP-N, LATCH-N, LOW-N, OTS,
P2-M, P2-N, POV-M, POV-N, PUMP, ROOSTER, TOP-M, TOP-N, V-FACE, WHEEL.
References: WIDE-N, prod/pilots/s1-06/SIDE-N, prod/pilots/s1-42/END-M-mw2-raw, prod/look/AMMA-colour-sheet.
Crops at 2 to 4x: TOP-N door corner, HAND-N and HAND-M mat, LAP-N hands, LOW-N mat, BULB-N wall, PUMP far cluster
and spout, OTS corner, WHEEL mat, HIGH-N house, DOOR-N left corner. Board panels (17) seen as a reduced sheet for
the camera only. Edge rows measured on all 23; night to morning alignment measured on the five pairs.

# Re-check

Checker, read-only, 2026-11-13, after fix round 1 (`FIX-r1.md`). All 8 questions on the 19 failed items, plus P2-M,
P2-N and POV-N, against the new lota and ring lines in STAGE-SHEET (lines 14 and 15).
**15 of 19 now pass. 4 still fail (all second fails = RED), and POV-N is a new fail I missed in round 1.**

## Failed items

| Id | Q | What I see | Fix |
|---|---|---|---|
| DOOR-N | 6 | RED, second fail. Plate gone, lota at the plate end on the wall side, post on bare cement: all good. But his mat is now about 340 px long against her 520 px (two thirds); WIDE-N has two equal mats. The post also hides half the straw stack | switch method: redraw the DOOR pair with room for the post left of a full-length mat (no third edit) |
| DOOR-M | 6, 3 | RED, second fail. Carries the short mat. Plate empty at the right end, door shut, lota in front: good. The lota's base sits on the mat's front binding, half over the edge. No ring is visible (the plate covers the spot; not counted) | redo from the redrawn DOOR-N |
| HAND-M | 3 | RED, second fail. Lota is empty inside now (good) but stands front LEFT of the plate; new line 15 says IN FRONT for HAND. The ring is a half arc sitting on the mat's back binding, its top over the edge onto cement | creator decision on the lota (fixer note 3: straight in front hides the empty plate). If front left stays, write it into line 15. Ring: remove the arc with a local patch (it is hidden behind the plate in every other low camera), not another generated edit |
| WHEEL | 3 | RED, second fail. Old ring and the stray ring are gone, lota is in front of the plate (good). The lota's base hangs over the mat's front binding onto the cement | switch method: nudge the lota up about 10 px in code (cut and paste the same pixels), not a generated edit |
| POV-N | 3 | NEW (my miss in round 1). The night lota stands on bare cement just past the far edge of his mat; lines 12 and 14 say on his mat. POV-M has it on the mat, so the lota jumps between S1-11 and S1-39 | single-region edit (pull the lota onto the mat corner, wall side of the plate), then check POV-M still lines up |

## Passed on re-check (15)

LOW-N, TOP-N, TOP-M, LAP-N, FACE-N, POV-M, HIGH-N, HAND-N, BULB-N, DOG-N, LATCH-N, ROOSTER, PUMP, ARRIVE, OTS.
Also pass: P2-M and P2-N (unchanged, lota left and ring right on the mat as line 15 says).

## Alignment (outline match, full resolution)

| Pair | Size | Residual shift |
|---|---|---|
| P2-N / P2-M | both 1672x941 | 0 px |
| POV-N / POV-M | both 1672x941 | 0 px |
| HAND-N / HAND-M | both 1672x941 | 0 px |
| TOP-N / TOP-M | both 1672x941 | 0 px |
| DOOR-N / DOOR-M | both 1672x941 | 1 px in x (moot: the pair is to be redrawn) |

Pasted-box edits left the rest of the master untouched where claimed: HIGH-N, HAND-N, LATCH-N, WHEEL, DOOR-N (changed
area stays inside the edited box). ARRIVE has no dark line at top or bottom any more.

## Counts per question (this round)

| Q | Fails | Items |
|---|---|---|
| 1 | 0 | |
| 2 | 0 | |
| 3 | 4 | DOOR-M, HAND-M, WHEEL, POV-N |
| 4 | 0 | |
| 5 | 0 | |
| 6 | 2 | DOOR-N, DOOR-M |
| 7 | 0 | |
| 8 | 0 | |

## Not counted as fails

- Ring not visible in DOOR-M, WHEEL, OTS, POV-M: the plate covers the spot where the night lota stood, so a hidden
  ring is physically right. Line 15 could say "visible only in TOP, P2 and END".
- BULB-N: the added door frame top sits about one bulb length lower against the bulb than in WIDE-N and DOOR-N, and
  the wall still ends closer to the bulb than the floor plan. Small for a cutaway; fix only if S1-08 cuts hard
  against DOOR or WIDE.
- LOW-N: her mat corner is about two steps from the door, and the camera is low but level (fixer note 5). Reads fine.
- TOP-N: the right edge no longer shows the threshold (the jamb was removed); the stage text for TOP still lists it.
- V-FACE is still 1673x940 (not in this round).
- STAGE-SHEET line 12 still says "small steel lota"; the look is brass.

## Files opened at full size (re-check)

DOOR-N, DOOR-M, LOW-N, TOP-N, TOP-M, LAP-N, FACE-N, POV-M, HIGH-N, HAND-N, HAND-M, BULB-N, DOG-N, LATCH-N, ROOSTER,
PUMP, ARRIVE, WHEEL, OTS, P2-M (20). Crops at 1.4 to 2.5x: lota and mat edge in DOOR-N, DOOR-M, WHEEL, OTS, POV-M,
POV-N, HAND-N; ring arc in HAND-M. Edge rows measured on ARRIVE; outline shift measured on the five night and
morning pairs; changed area measured against `old-r1/` for the pasted edits.

# Re-check 2

Checker, read-only, 2026-11-13, after "Round 2" in `FIX-r1.md`. All 8 questions on DOOR-N, DOOR-M, HAND-M, WHEEL,
POV-N, plus the new POV-M in full. **4 of 5 pass, POV-M passes. WHEEL fails again (third fail, RED).**

## Failed items

| Id | Q | What I see | Fix |
|---|---|---|---|
| WHEEL | 6 | RED, third fail. The lota's base is on the mat now and it stands in front of the plate (state is right). But the code lift damaged the drawing: a jagged bite in the lota's right side where the plate rim meets it, a ragged dark smear above its rim over the wall foot, and a rough cut edge at its lower left. Clear at 3x; the masters are upscaled 2x, so it will show | no more edits or pixel lifts on this file. Draw the lota and empty plate once as a clean prop layer on a flat key colour and composite it over the bare mat (take the mat from `old-r1`/`old-r2` rows beside it), or redraw the cut |

## Passed (5)

| Id | What I see |
|---|---|
| DOOR-N | Fresh drawing. Two mats of matching size in one row, post on bare cement left of his mat, lota on his mat at the plate end on the wall side, no plate, her mat bare, door closed with the mid-rail and ring, bulb left of the door top |
| DOOR-M | Same drawing as the new DOOR-N. Empty plate at the right end of his mat, lota straight in front with its base inside the front binding, door shut, post, bulb weak. No ring visible (plate covers the spot) |
| HAND-M | Ring arc gone, the back binding runs clean with no seam. Lota empty, front left of the plate, as line 15 now says for HAND |
| POV-N | Lota stands on the mat at its far binding, behind the plate on the wall side; post on bare cement, clear of the mat. No seam at the pasted corner. Marginal: the lota's base is right on the binding, not inside it |
| POV-M | New morning drawing of the new POV-N: same post, wall, mat corner and far edge. Plate empty, lota picture left of the plate on the mat, no ring in view. No sun disc any more, soft haze only |

## Alignment (outline match, full resolution)

| Pair | Size | Residual shift |
|---|---|---|
| POV-N / POV-M | both 1672x941 | 0 px |
| DOOR-N / DOOR-M | both 1672x941 | 0 px |
| HAND-N / HAND-M | both 1672x941 | 0 px |
| P2-N / P2-M, TOP-N / TOP-M | both 1672x941 | 0 px (unchanged) |

Changed area against `old-r2/` matches the fixer's claim: HAND-M 1258,583 to 1421,616; WHEEL 878,602 to 956,698;
POV-N 1098,697 to 1672,809. Nothing else moved in those three files.

## Counts per question (this round)

| Q | Fails | Items |
|---|---|---|
| 1 to 5 | 0 | |
| 6 | 1 | WHEEL |
| 7, 8 | 0 | |

Set status: 22 of 23 masters pass. Open: WHEEL (RED). Still not done, not counted: V-FACE is 1673x940; stage sheet
line 12 says "small steel lota".

## Files opened at full size (re-check 2)

DOOR-N, DOOR-M, HAND-M, WHEEL, POV-N, POV-M (6). Crops at 1.3 to 2.85x: lota and mat edge in DOOR-M, WHEEL, POV-N,
POV-M; back binding in HAND-M; mat row in DOOR-N. Outline shift measured on the five pairs; changed area measured
against `old-r2/`.
