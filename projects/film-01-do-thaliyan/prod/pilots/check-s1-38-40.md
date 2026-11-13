# Check: pilot S1-38 + S1-40 (hard morning face cut)

Checker run 2026-11-13, read-only, `continuity-check` questions 1 to 10. Written before opening the pilot's own
`CHECK-r1.md`. Facts used: `board/STAGE-SHEET.md` (FACE-FRONT, faces family, never-list), `board/LEDGER-S1.md` rows
S1-38 and S1-40, `director/PRODUCTION-S1.md` (rows S1-38, S1-40, CU-M), `prod/look/AMMA-colour-sheet.png`,
`prod/look/LOOK-A-face.png`. Render: `render/pilot-s1-38-40.mp4`, 266 frames. Frame numbers below are 0-based, as in
the pilot's NOTES.

Result: 3 fails (Q1, Q9, Q10). The head is locked: every drawn swap is clean. The one remaining crossfade is not.

## Failed items

| Id | Q | What I see | Fix |
|---|---|---|---|
| Render frames 205 to 212 (lips press, the 10 frame fade) | 9 | Double lines for about 7 frames: two chin creases stacked where each end state has one, the dashed chin outline doubled, two tips at the mouth corner, two fold lines beside the mouth. Checked at 2.5x and 4x on frames 205, 207, 208, 209, 210, 211, 213, 215: the end frames (205, 215) are single, the middle ones are not. | Same switch as the other changes: no fade. A drawn swap through one in-between held 3 to 5 frames (the in-between is one more sheet cell), LOWER mask only. |
| `FF-base.png` (so every frame of both cuts) | 1 | The saree lies over her picture-LEFT shoulder and the bare blouse is at picture right. The colour sheet has the pallu over her left shoulder, which is picture RIGHT from the front. Pilots S1-42 and S1-06 draw it the sheet's way, so this close-up is mirrored against them. Face, hair, bun, bindi, thread, blouse colour, saree print: match the sheet. | Space fail on the base: redraw `FF-base.png` with the pallu on the sheet's side; the face sheets are fitted to the base, so they are redone or re-fitted (the notes count about 7 images). Decide before the other morning close-ups are drawn. |
| Render, top of the saree shoulder at picture left (clear in frames 107 and 265, fainter in frame 0) | 10 | A soft grey band, about 6 px wide, runs just outside the shoulder outline and rides with the character while the wall behind slides. It is a strip of the old plate left in the matte. The hair edge and the bun are clean. | Code only: tighten the matte along the shoulder outline (cut at the ink line). No image. |

## Passed, with what was looked at

- Q2: in the doorway, wall at picture left, jamb, dim room at picture right. Irises to picture left in every state.
- Q3: no props in frame. Q4: plain open doorway behind her, no leaf.
- Q5: nothing forbidden. Dry eyes in all 12 sheet cells and the render (the pale dots on the cheeks are the sheet's
  freckles). The room shows a towel, a shelf with two vessels and a cot, out of focus: not in the stage sheet, not
  forbidden.
- Q6: one framing for both cuts, one background, only the push.
- Q7, Q8: head on a possible neck; no hands or feet in frame.
- Q9, every other change: blink (65 to 68), stiffen (69, 74), mouth sink (137, 143), cheek drop (183, 189), eyes lower
  (204, 207), swallow (230 to 239), hair gust (16 to 34). Each state is one drawing: one nose, one bindi, one pair of
  lids, one mouth line. Forehead, bindi, nose, ear, hair and bun do not move at any swap (forehead zone change stays
  2.2 to 3.6 through all of them, no spike). No double head on any frame.
- Q10, the rest: wall and saree zones have no spike at any swap or at the cut (frame 108). Hair and bun matte clean
  against the sliding wall in frames 0, 107, 108, 265. No two frames identical.

Not counted (small, for the creator): the mole cluster on the picture-left cheek is a little fainter from the stiff
state on (it sits on the lower mask edge); a 3 px white fleck on the jaw at picture right, on every frame; the door
frame here is weathered grey, in pilot S1-42 it is clean tan wood and in S1-06 teal and orange.

## Counts

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |

Items checked: 5 source images in use (`CU-M`, `FF-base`, `sheet1`, `sheet2`, `sheet3`) and the render. The hair and
throat sheets were checked only as they appear in the render.

## Files opened at full size

`CU-M.png`, `FF-base.png`, `sheet1.png`, `sheet2.png`, `sheet3.png`.
Render: all 266 frames extracted; frames 0 and 219 at full size; face strips at 1.2x to 1.4x of frames 64, 65, 66,
68, 69, 74, 136, 137, 143, 182, 183, 189, 203, 204, 207, 208, 211, 215; mouth at 2.5x and chin at 4x through the
fade; throat at 2.2x (228 to 245); hair at picture right (15 to 33); bun and shoulder edge (0, 106, 107, 265, shoulder
at 2x); per-zone change measured for every frame (eyes, mouth, forehead, wall, saree, throat, hair).

# Re-check

Re-check run 2026-11-13 after the fix round (base redrawn, lips press redrawn, matte tightened), read-only. All 10
questions on the images now used that changed (`FF-base.png`, `sheet4.png`, `sheet-throat.png`) and on the new
`render/pilot-s1-38-40.mp4` (266 frames). The unchanged images (`CU-M`, `sheet1` to `sheet3`, hair sheet) were
re-checked as they now sit on the new base in the render. Frame numbers 0-based.

Result: all 3 items pass. No new fail.

| Item | Q | Now | Verdict |
|---|---|---|---|
| Lips press | 9 | A drawn swap: frames 206 to 214 at 2.5x each show one mouth line, one chin crease, one set of folds. No fade, no doubled line. | PASS |
| Pallu side | 1 | Pallu over her left shoulder (picture right), bare blouse at picture left: the colour sheet's side, same as pilots S1-42 and S1-06. Head, face, hair, bindi, thread, blouse, saree print match the sheet. | PASS |
| Shoulder matte | 10 | Both shoulders at 1.8x in frames 0, 107, 265: the edge ends on the ink line, no band of old plate, on the blouse side or the saree side. | PASS |

Other questions:
- Q2: in the doorway, irises to picture left in every state. Q4: plain open doorway behind her. Q5: nothing
  forbidden, dry eyes in the 4 new cells and the render. Q6: one framing and one background for both cuts.
- Q7: neck and shoulders possible, thread sits on the neck. Q8: no feet in frame.
- Q9, everything else on the new base: blink (64, 66), stiffen (69, 74), mouth sink (137, 143), cheek drop (183,
  189), eyes lower (204, 207), swallow (228 to 245, one throat line that rises and returns). One drawing per frame.
  Forehead zone has no spike at any swap; nose, bindi, ear and hair do not move.
- Q10: saree and throat zones have no spike at any face swap. Hair and bun edge clean. No two frames identical.

Remarks, not counted (small, for the creator): the hard chin-shadow edge is a little soft inside the throat patch,
static; the 3 px white fleck on the jaw at picture right is still there on every frame; the new base shows more neck
and lower shoulders than the board panel.

Counts after re-check: Q1 0, Q2 0, Q3 0, Q4 0, Q5 0, Q6 0, Q7 0, Q8 0, Q9 0, Q10 0.

Files opened at full size: `FF-base.png`, `sheet4.png`, `sheet-throat.png`. Render: frames 0 and 224 at full size;
mouth at 2.5x (206 to 214); face strips at 1.2x to 1.4x (64, 66, 69, 74, 137, 143, 183, 189, 207); both shoulders at
1.8x (0, 107, 265); throat at 2.2x (228 to 245); per-zone change measured for every frame. `FF-headonly.png` (an
input, not in the film) not opened.
